---
layout: post
title: Easy as Pi - Turning a Raspberry Pi into a Thin Client for Peakboard LINK
date: 2023-03-01 00:00:00 +0000
tags: link hardware
image: /assets/2027-01-04/title.jpg
image_header: /assets/2027-01-04/title.jpg
bg_alternative: true
read_more_links:
  - name: Sneak Peek - Meet Peakboard LINK
    url: /peakboard-hub/peakboard-link/
  - name: Peakboard LINK-related articles
    url: /category/link
  - name: Hardware-related articles
    url: /hardware/
  - name: Official Peakboard LINK documentation
    url: https://help.peakboard.com/hub/en-hub_peakboard-link.html
downloads:
  - name: peakboard-thinclient-20261211.img.xz (ready-to-use SD card image, about 1 GB)
    url: https://github.com/HowToDismantle/howtodismantle.github.io/releases/download/rpi-thinclient-20261211/peakboard-thinclient-20261211.img.xz
  - name: RPIThinClient.zip (build scripts to create the image ourselves)
    url: /assets/2027-01-04/RPIThinClient.zip
---
In the [sneak peek of Peakboard LINK](/peakboard-hub/peakboard-link/) we saw that a LINK application runs on the Peakboard Hub server, and the screen in front of the operator only needs a browser. That opens the door for very cheap display devices. A Raspberry Pi costs a fraction of a regular industrial PC, it is small enough to be glued to the back of any monitor, and it runs a modern Chromium without problems.

But a Raspberry Pi out of the box is not a display device. It boots into a desktop, it asks for a user name on the first start, and someone has to open the browser, type the URL and press F11. In this article we build an SD card image that skips all of that: the Pi boots straight into a full-screen browser that shows exactly one Peakboard LINK application. No desktop, no login, no browser bar. Every setting, from the LINK URL to the Wi-Fi password, lives in one text file on the SD card that we can edit on any Windows PC.

The finished image is available for download at the end of this article. If we just want a working thin client, we can skip the build part and go directly to [Writing the SD card](#writing-the-sd-card).

## What's inside the image

The image is based on the official **Raspberry Pi OS Lite 64-bit**, the version without a desktop. On top of that, it only adds a few pieces:

- **cage**, a tiny Wayland compositor built for kiosk systems. It runs exactly one application in full screen and nothing else; there is no desktop, no task bar and no way to switch to another window.
- **Chromium** in kiosk mode, running as a user called `kiosk` without any rights.
- A handful of small scripts and systemd services that read the configuration file at boot and apply it.

It works on the Raspberry Pi 3B/3B+, 4, 400, 5, the Compute Modules CM4 and CM5 and the Zero 2 W. We tested it on a Raspberry Pi 3 Model B. It works, but Chromium is noticeably slow on this old model, and applications with a lot of animation may stutter. For production use, a Raspberry Pi 4 or 5 is the better choice, and it runs the same SD card without any change.

## Building the image

We build the image on a Windows PC. The build runs in **WSL2** (Windows Subsystem for Linux) with Ubuntu, because it needs Linux tools to open and modify the partitions of the image. If WSL is not installed yet, one command in an elevated PowerShell does it, followed by a reboot:

{% highlight powershell %}
wsl --install -d Ubuntu
{% endhighlight %}

Then we download `RPIThinClient.zip` from the download section and extract it, for example to `C:\RPIThinClient`. The folder contains:

| Path | Purpose |
|---|---|
| `boot/kiosk.txt` | Template of the configuration file that ends up on the SD card |
| `overlay/` | Scripts, systemd services and the start page that are copied into the image |
| `build/build-image.sh` | The build script |
| `flash-sdcard.ps1` | Optional PowerShell script to write the image to an SD card |

The build itself is one command in a regular PowerShell. It installs the three tools the script needs inside Ubuntu, then runs the script as root. The `sed` part removes Windows line endings from the script, in case the zip file was extracted with them.

{% highlight powershell %}
wsl -d Ubuntu -u root -- bash -c "apt-get install -y qemu-user-static parted xz-utils && SRC_DIR=/mnt/c/RPIThinClient bash <(sed 's/\r$//' /mnt/c/RPIThinClient/build/build-image.sh)"
{% endhighlight %}

The build takes a while, so it's a good moment for a coffee. Here is what happens behind the scenes:

1. **Download the base image.** The script downloads the latest Raspberry Pi OS Lite (64-bit) from raspberrypi.com and checks its SHA-256 checksum.
2. **Make room.** It enlarges the image by 1.8 GB, so there is space for Chromium, and mounts both partitions: the small boot partition and the Linux root file system.
3. **Copy our files.** Everything from `overlay/` is copied into the file system, and the configuration template is copied to the boot partition as `kiosk.txt`.
4. **Install the software.** This is the clever part. The Pi has an ARM processor, but our PC has an Intel or AMD one. With `qemu-user-static`, Linux can run ARM programs in emulation, so the script simply does a `chroot` into the Pi's file system and calls `apt-get install cage chromium ...` as if it were running on a real Pi. That is also why this step is slow.
5. **Set up users and services.** The default user `pi` and the first-boot wizard that asks for a user name are removed. Two new users are created: `kiosk`, which runs the browser, and `admin`, which is only used for SSH. Both are locked until we set a password.
6. **Quiet boot.** The rainbow splash and the boot messages are turned off, so the screen stays black until the browser appears.
7. **Pack.** The image is compressed with `xz`, which brings it from about 5 GB down to about 1 GB.

The result is a file like `out\peakboard-thinclient-20261211.img.xz` with a `.sha256` file next to it. This is exactly the file we offer for download below.

## Writing the SD card

To write the image to an SD card, we use the [Raspberry Pi Imager](https://www.raspberrypi.com/software/). We choose our Pi model, then under **Choose OS** we scroll down to **Use custom** and pick the `.img.xz` file. The Imager unpacks it on the fly. Under **Choose Storage** we select the SD card and start writing. An SD card with 8 GB is enough.

One important detail: the Imager offers to apply **OS customisation** (user name, Wi-Fi, SSH) before writing. We say **No** here. Our image has its own configuration file, and the Imager's settings would only get in the way.

As an alternative, `flash-sdcard.ps1` from the zip writes the uncompressed `.img` to a card from an elevated PowerShell, and it can set the LINK URL in the same step.

## The configuration file

After writing, Windows shows a new drive called **bootfs**. This is the boot partition of the SD card, and it is formatted with FAT32, so every PC can read and write it. In it we find the file `kiosk.txt`. We open it with Notepad, and this is all the configuration there is:

![kiosk.txt of the Peakboard Thin Client open in Notepad with the LINK URL, zoom, rotation, host name and Wi-Fi settings](/assets/2027-01-04/kiosk-txt-in-notepad.png)

The format is simple: one `KEY=value` per line, and lines that start with `#` are comments. These are the settings that matter for a first start:

**URL** is the address of our LINK application. We find it in the **Peakboard LINK** section of the Hub, next to the instance, as described in the [LINK sneak peek](/peakboard-hub/peakboard-link/). Every Pi should get its own LINK instance, because all clients of one instance share the same screen and state.

![Peakboard LINK page in the Hub with the AGV Monitoring app, running instance AGV Monitoring #1, its QR code and URL](/assets/2026-10-19/peakboard-link-instance-url-qr-code.png)

**HOSTNAME** is the network name of the Pi. When we run several thin clients, a name like `pb-assembly-01` makes it much easier to find the right device in the router or on the network.

**WIFI_SSID** and **WIFI_PASSWORD** are the name and password of the wireless network. If the Pi is connected with a network cable, we leave `WIFI_SSID` empty. **WIFI_COUNTRY** is not optional: Raspberry Pi OS keeps the Wi-Fi radio switched off until a country is set, because the allowed channels differ from country to country.

The other settings are **ZOOM** for the browser zoom, **ROTATION** for monitors mounted in portrait mode (90 or 270), **TIMEZONE**, and **DAILY_REBOOT**, a time at which the Pi restarts every night. A daily restart is a good habit for a device that runs 24/7 and that nobody looks after.

After saving the file, we eject the card, put it into the Pi, connect the monitor and power it on. The very first boot takes a little longer, because the Pi expands the file system to the full size of the card.

## Booting up

The first thing we see on the screen is a small start page. It shows the URL it is trying to reach, together with the host name and the IP address of the Pi. As long as there is no network or the Hub doesn't answer, it stays on this page and tries again every three seconds. As soon as the Hub answers, it switches to the LINK application.

![Peakboard Thin Client start page with a spinner and Connecting text, plus the LINK target URL, device name and IP address](/assets/2027-01-04/thin-client-connecting-splash.png)

This start page is more than a cosmetic detail. Without it, Chromium would show its own error page if the Pi boots faster than the Wi-Fi connects, and it would stay on that error page forever. This happens more often than we would think, for example after a power failure, when all devices start at the same time and the Hub server is not ready yet.

When the LINK application loads for the first time, it shows the **not licensed** screen with a screen code. Just like in the [LINK sneak peek](/peakboard-hub/peakboard-link/), we go to the Peakboard LINK section of the Hub, open the device licenses, find the device by its screen code and switch its license on. The Pi switches to the application by itself.

![Peakboard LINK devices dialog in the Hub with 9 of 10 device licenses available and the License checkbox ticked for Device 1](/assets/2026-10-19/peakboard-link-device-license-assignment.png)

If the browser crashes for whatever reason, systemd restarts it after three seconds. And when we change `kiosk.txt` while the Pi is running (more on that below), the browser restarts with the new settings within a few seconds.

## One lesson learned: use the IP address

In our test, the Pi connected to the Wi-Fi right away, but the LINK application didn't load. The URL contained the host name of the PC running the Hub, the way we would type it in the office. The Pi couldn't resolve that name: many Windows host names only work inside a Windows domain or through mechanisms the Pi doesn't use, and the local router's DNS didn't know the name either.

There are two ways around this: use the IP address of the Hub server in the URL, or make sure the host name is registered in the DNS server of the network. If we go with the IP address, the server should have a fixed address or a DHCP reservation in the router. Otherwise the thin clients end up on the start page again as soon as the server gets a new address.

## Troubleshooting without a keyboard

A thin client usually has no keyboard, and the screen only shows the browser. So how do we find out what's wrong when the application doesn't show up? The image writes a short status report to the SD card, 1.5 minutes and again 5 minutes after every boot. We just take the card out, put it into a PC, and open **kiosk-status.txt** on the bootfs drive, right next to `kiosk.txt`. Here is the interesting part of the report from our test device:

```
Peakboard Thin Client - status report
Hostname:  pb-thinclient
Model:     Raspberry Pi 3 Model B Rev 1.2
IP:        192.168.0.172

== Network
DEVICE         TYPE      STATE                   CONNECTION
wlan0          wifi      connected               kiosk-wifi
eth0           ethernet  unavailable             --

== Kiosk
URL:          http://192.168.0.220:20588/view/c26984f5246c4bbeb2b62033413b0e1d
HTTP check:   200
Browser:      active
```

The report tells us whether the Pi has an IP address, whether the Wi-Fi is connected, which wireless networks the Pi can see, whether the host name in the URL can be resolved, and whether the server answers. At the end come the last lines of the log. With this, most problems are found within a minute: a typo in the Wi-Fi password, a wrong country code, or a host name the Pi can't resolve.

## Remote access with SSH

For devices that are mounted somewhere hard to reach, taking out the SD card gets old fast. That's why the image has an SSH server, which is switched off by default. To use it, we set two lines in `kiosk.txt`:

```
SSH=on
ADMIN_PASSWORD=SomethingSecret
```

On the next boot, the Pi sets the password of the user `admin`, turns on SSH, and then **removes the password from `kiosk.txt`**, so it doesn't stay readable on the card. From then on, we can log in from any PC:

{% highlight powershell %}
ssh admin@pb-assembly-01.local
{% endhighlight %}

To change the URL or any other setting, we edit the same file directly on the Pi:

{% highlight bash %}
sudo nano /boot/firmware/kiosk.txt
{% endhighlight %}

The Pi watches this file. As soon as we save it, the new settings are applied and the browser restarts with the new URL. No reboot needed.

## Conclusion

With Peakboard LINK, the application runs on the Hub, and the device in front of the screen only has to show a browser. A Raspberry Pi with this image does exactly that and nothing else: it boots straight into the LINK application, recovers from network problems and browser crashes by itself, and can be set up by anyone who can edit a text file in Notepad.

The fastest way to get started is the ready-made image from the download section. We write it to an SD card, set the URL and the Wi-Fi in `kiosk.txt`, and plug it in. For those who want to change something, for example add a printer driver or a different start page, the build scripts are in the zip file, and the whole image can be rebuilt with one command.
