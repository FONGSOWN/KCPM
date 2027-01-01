"""
jenkins/run_newman_ci.py
Khởi chạy Flask server tạm trong thread nền và thực thi Newman cho Jenkins CI.
"""
import os
import subprocess
import sys
import threading
import time
import urllib.request
from pathlib import Path

from werkzeug.serving import make_server

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

os.environ.setdefault("PETCARE_DEMO_PASSWORD", "CiDemoPass@123")
os.environ.setdefault("PETCARE_SECRET_KEY", "ci-test-secret-key-not-for-prod")

db_path = ROOT / "instance" / "petcare_ci.db"
db_path.parent.mkdir(parents=True, exist_ok=True)
if db_path.exists():
    db_path.unlink()

import seed_demo
from app import create_app

app = create_app({"DATABASE": str(db_path)})
seed_demo.create_app = lambda: app
seed_demo.main()

server = make_server("127.0.0.1", 5055, app)
thread = threading.Thread(target=server.serve_forever, daemon=True)
thread.start()

ready = False
for _ in range(30):
    try:
        with urllib.request.urlopen("http://127.0.0.1:5055/login", timeout=2) as resp:
            if resp.status == 200:
                ready = True
                break
    except Exception:
        time.sleep(0.3)

if not ready:
    server.shutdown()
    raise SystemExit("Flask server failed to start on port 5055")

evidence_dir = ROOT / "docs" / "testing" / "evidence" / "jenkins"
evidence_dir.mkdir(parents=True, exist_ok=True)

try:
    cmd = (
        'npx --yes -p newman -p newman-reporter-htmlextra newman run '
        '"postman/collections/PetCare-Pet-Management.postman_collection.json" '
        '-e "postman/environments/PetCare-Local.postman_environment.json" '
        '--env-var "baseUrl=http://127.0.0.1:5055" '
        '--env-var "username=demo_customer" '
        f'--env-var "password={os.environ["PETCARE_DEMO_PASSWORD"]}" '
        '-r cli,htmlextra,junit '
        '--reporter-htmlextra-export "docs/testing/evidence/jenkins/newman-ci-report.html" '
        '--reporter-junit-export "docs/testing/evidence/jenkins/junit-newman.xml"'
    )
    proc = subprocess.run(cmd, cwd=str(ROOT), shell=True)
    sys.exit(proc.returncode)
finally:
    server.shutdown()
    if db_path.exists():
        try:
            db_path.unlink()
        except OSError:
            pass
