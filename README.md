# HallPass Public

Firmware downloads and the USB Connect page for **HallPass**, the classroom sign-out device. HallPass comes in two versions: **HallPass Mini** and **HallPass Touch**.

**[Open HallPass USB Connect](https://stephenjl.github.io/HallPassPublic/)** to connect to your HallPass with a USB cable. Use Chrome or Edge on a computer.

## What is here

| Item | What it is |
|---|---|
| `mini/` | Firmware files for HallPass Mini |
| `touch/` | Firmware files for HallPass Touch (none published yet) |
| USB Connect | A web page that connects to your HallPass with a USB cable (see below) |
| `latest.json` | A list of the newest version of each, used by update tools |

## Which file do I need?

Open the folder for your device. Each file name shows the date and revision, for example `HallPass_Mini_2026-12-16_r2.bin` is the Mini version from 16 December 2026, revision 2. Take the file with the newest date and the highest revision. `latest.json` also names it.

## Update your HallPass over Wi-Fi

1. Download the newest file for your device. On GitHub, open the file and choose **Download raw file**.
2. Open your HallPass web page. Its address is shown on the HallPass screen.
3. Go to **Settings**, then **Maintenance**, then **Firmware Update**.
4. Choose the file you downloaded and press **Install Update**.
5. Keep the HallPass plugged in until it restarts by itself. This takes about a minute.

Your students, card links, attendance logs and settings are kept. To be safe, download a copy of your student list first: open **Students** and press **Back Up Student List**.

If the Firmware Update page says that updates over Wi-Fi are not available on your unit, it needs a one-time update with a USB cable. Ask the person who set it up.

## USB Connect

USB Connect is a web page for your HallPass. Plug the HallPass into a computer with a USB cable and open the page in **Chrome or Edge**. You do not need school Wi-Fi.

Open it here: https://stephenjl.github.io/HallPassPublic/

The page runs in your browser and does not send anything over the internet. You can also install it as an app from the browser's address bar.

## Check your download (optional)

`latest.json` lists a checksum (SHA-256) for each file. To check that your download is not damaged, compare it with your file's checksum.

## Licence and warranty

MIT licence, see `LICENSE`. The firmware includes other open-source software that keeps its own licences. Everything here is provided as it is, without warranty.
