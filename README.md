# HallPass Public

Downloads and tools for **HallPass**, the classroom sign-out device. HallPass comes in two versions: **HallPass Mini** and **HallPass Touch**.

## USB Connect

**[Open HallPass USB Connect](https://stephenjl.github.io/HallPassPublic/)**

Connect your HallPass to a computer with a USB cable, then open the page above in **Chrome or Edge**. You do not need school Wi-Fi. The page runs in your browser and does not send anything over the internet. You can also install it as an app from the browser's address bar.

## Update your HallPass

1. **Download the newest firmware** for your device:
   - HallPass Mini: [open the Mini folder](https://github.com/stephenjl/HallPassPublic/tree/main/mini)
   - HallPass Touch: [open the Touch folder](https://github.com/stephenjl/HallPassPublic/tree/main/touch)

   Click the file with the newest date and revision, then click the download button.
2. **Open your HallPass web page.** Its address is shown on the HallPass screen.
3. Go to **Settings**, then **Maintenance**, then **Firmware Update**.
4. **Choose the file** you downloaded and press **Install Update**.
5. **Keep the HallPass plugged in** until it restarts by itself. This takes about a minute.

Your students, card links, attendance logs and settings are kept. To be safe, first download a copy of your student list: open **Students** and press **Download Student List (CSV)**.

If the Firmware Update page says that updates over Wi-Fi are not available on your HallPass, it needs a one-time update with a USB cable. Ask the person who set it up.

## Good to know

- **File names** show the device, the date and the revision. For example, `HallPass_Mini_2026-12-16_r2.bin` is the Mini version from 16 December 2026, revision 2.
- **Check a download (optional):** `latest.json` lists the newest file for each device with a checksum (SHA-256). Compare it with your file's checksum to make sure the download is not damaged.

## Licence

MIT licence, see `LICENSE`. The firmware includes other open-source software that keeps its own licences. Everything here is provided as it is, without warranty.
