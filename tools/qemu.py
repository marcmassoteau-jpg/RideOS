"""Run the IDF serial demo in QEMU only, with a bounded startup time."""
import os
from pathlib import Path
import signal
import subprocess
import time

root = Path(__file__).resolve().parents[1]
build = root / "build/idf"
marker = b"RideOS | 120 s | 900 m | 27.0 km/h"
log = build / "qemu.log"
with log.open("wb") as output:
    process = subprocess.Popen(
        ["idf.py", "-B", str(build), "qemu"],
        cwd=root / "firmware", stdout=output, stderr=subprocess.STDOUT,
        start_new_session=True,
    )
    try:
        deadline = time.monotonic() + 300
        while time.monotonic() < deadline:
            if marker in log.read_bytes():
                trace = log.read_text(errors="replace").splitlines()
                frames = [line for line in trace if line.startswith("RIDE_SIM ")]
                expected = [
                    f"RIDE_SIM {i} {speed} {rpm} {metres}"
                    for i, (speed, rpm, metres) in enumerate([
                        (18,75,0), (18,75,5), (-1,75,10), (-1,75,10),
                        (18,-1,10), (18,75,15), (18,75,20)])
                ]
                if frames != expected:
                    raise SystemExit(f"Unexpected S3 frames: {frames}")
                print(*frames, sep="\n")
                print(marker.decode())
                break
            if process.poll() is not None:
                raise SystemExit(f"Emulator stopped early. Inspect {log}")
            time.sleep(0.25)
        else:
            raise SystemExit(f"Serial marker timeout. Inspect {log}")
    finally:
        if process.poll() is None:
            os.killpg(process.pid, signal.SIGTERM)
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                os.killpg(process.pid, signal.SIGKILL)
                process.wait()
