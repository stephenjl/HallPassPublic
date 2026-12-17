# HallPass Public

Ready-to-install firmware for **HallPass Mini** and **HallPass Touch**, the classroom sign-out devices.
The source code lives in the main HallPass repository: https://github.com/stephenjl/hallpass

| Folder | What it holds |
|---|---|
| `mini/` | HallPass Mini firmware (`HallPass_Mini_<date>_r<n>.ino.bin`) |
| `touch/` | HallPass Touch firmware (`HallPass_Touch_<date>_r<n>.ino.bin`) |
| `index.html` | The USB Connect web page (with `sw.js`, `manifest.webmanifest` and `icons/` so it can be installed as an app) |
| `latest.json` | The newest version of each, with file size and SHA-256 checksum |

These files are untested on hardware unless a release note says otherwise. Use them at your own risk.

## USB Connect

**HallPass USB Connect** is a web page that talks to a HallPass over its USB cable. It needs no school Wi-Fi. Use Chrome or Edge on a computer.

Open it here once GitHub Pages is switched on for this repository: https://stephenjl.github.io/HallPassPublic/

It runs entirely in your browser and sends nothing anywhere. You can also install it as an app from the browser's address bar.

## Install an update over Wi-Fi

This works only on a unit that was first uploaded over USB with the OTA partition layout (`partitions.csv`, see the main repository).

1. Download the newest `.ino.bin` for your device from the folder above.
2. Open the HallPass web interface and go to **Settings > Maintenance > Firmware Update**.
3. Choose the file and press **Install Update**. Keep the unit powered until it restarts by itself.

Students, card links, logs and settings are kept. Download the student list and logs first as a precaution.

## Check a download

Compare the file's SHA-256 checksum with the one in `latest.json`:

    sha256sum mini/HallPass_Mini_<date>_r<n>.ino.bin

## Publishing a new version (maintainer)

1. In the Arduino IDE, with the sketch folder named `HallPass_Mini_<date>_r<n>`, choose Sketch > Export Compiled Binary.
2. Copy the `.ino.bin` file (not the merged or bootloader ones) into `mini/` or `touch/`.
3. Run `python3 make_latest.py` to refresh `latest.json`.
4. Commit and push.

## Licence

MIT. See `LICENSE`. The firmware includes third-party libraries under their own licences.
