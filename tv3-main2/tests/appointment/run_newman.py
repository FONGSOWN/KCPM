"""Chạy folder Appointment trên server tạm với database riêng."""
import os, secrets, subprocess, sys, tempfile, threading
from pathlib import Path
from werkzeug.serving import make_server

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from app import create_app

app = create_app({"DATABASE": os.path.join(tempfile.mkdtemp(), "apt.db")})
server = make_server("127.0.0.1", 5056, app)
threading.Thread(target=server.serve_forever, daemon=True).start()
try:
    cmd = ("npx --yes -p newman@6.2.1 newman run postman/PetCare_Collection.json --folder Appointment "
           f"--env-var testPassword={secrets.token_hex(8)} -r cli,junit "
           "--reporter-junit-export docs/testing/evidence/appointment/newman-junit.xml")
    sys.exit(subprocess.run(cmd, cwd=ROOT, shell=True).returncode)
finally:
    server.shutdown()
