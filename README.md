# HallPass Public

Downloads and tools for **HallPass**, the classroom sign-out device. HallPass comes in two versions: **HallPass Mini** and **HallPass Touch**.

## USB Connect

**[Open HallPass USB Connect](https://stephenjl.github.io/HallPassPublic/)**

Connect your HallPass to a computer with a USB cable, then open the page above in **Chrome or Edge**. You do not need school Wi-Fi. The page runs in your browser and does not send anything over the internet. You can also install it as an app from the browser's address bar.

## Update your HallPass

1. **Open your HallPass web page**, either from the address shown on the HallPass screen or through USB Connect above.
2. Go to **Settings**, then **Maintenance**, then **Firmware Update**.
3. The page shows your **current version** and the **newest version**. If a newer one is available, press **Download Now**. This needs the computer or phone to be online.
4. **Choose the file** you downloaded and press **Install Update**.
5. **Keep the HallPass plugged in** until it restarts by itself. This takes about a minute.

Your students, card links, attendance logs and settings are kept. To be safe, first download a copy of your student list: open **Students** and press **Download Student List (CSV)**.

If the Firmware Update page says that updates over Wi-Fi are not available on your HallPass, it needs a one-time update with a USB cable. Ask the person who set it up.

## Good to know

- **File names** show the device, the date and the revision. For example, `HallPass_Mini_2026-12-22_r5.bin` is the Mini version from 22 December 2026, revision 5.
- **Older versions:** each device folder holds the newest file. Earlier versions are kept in its `archive` folder, in case you ever need to go back to one.
- **Check a download (optional):** `latest.json` lists the newest file for each device with a checksum (SHA-256). Compare it with your file's checksum to make sure the download is not damaged.

## Licence

MIT licence, see `LICENSE`. The firmware includes other open-source software that keeps its own licences. Everything here is provided as it is, without warranty.
