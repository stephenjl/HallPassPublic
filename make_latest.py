#!/usr/bin/env python3
"""Write latest.json from the newest .bin in mini/ and touch/.

Run it from the repository folder after adding a new firmware file:
    python3 make_latest.py

File names must look like the ones Arduino IDE exports when the sketch folder
is named HallPass_Mini_<date>_r<n> (or HallPass_Touch_...):
    HallPass_Mini_2026-12-15_r3.ino.bin
"""
import hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PATTERN = re.compile(r"^HallPass_(Mini|Touch)_(\d{4}-\d{2}-\d{2})_r(\d+)\.ino\.bin$")

def newest(device):
    best = None
    folder = os.path.join(HERE, device.lower())
    for name in sorted(os.listdir(folder)):
        m = PATTERN.match(name)
        if not m or m.group(1) != device:
            continue
        key = (m.group(2), int(m.group(3)))
        if best is None or key > best[0]:
            best = (key, name)
    return best

def describe(device):
    found = newest(device)
    if found is None:
        return None
    (date, rev), name = found
    path = os.path.join(HERE, device.lower(), name)
    with open(path, "rb") as f:
        data = f.read()
    if not data or data[0] != 0xE9:
        sys.exit(f"{name} does not look like an ESP32 firmware file (first byte should be 0xE9). "
                 "Use the app-only .ino.bin from Sketch > Export Compiled Binary, not the merged or bootloader file.")
    return {
        "label": f"{device} v{date} r{rev}",   # matches FW_VERSION in the sketch
        "date": date,
        "revision": rev,
        "file": f"{device.lower()}/{name}",
        "size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
    }

out = {"schema": 1}
for device in ("Mini", "Touch"):
    info = describe(device)
    if info:
        out[device.lower()] = info
if len(out) == 1:
    sys.exit("No firmware files found. Put the .ino.bin files in mini/ and touch/ first.")
with open(os.path.join(HERE, "latest.json"), "w") as f:
    json.dump(out, f, indent=2)
    f.write("\n")
print(json.dumps(out, indent=2))
