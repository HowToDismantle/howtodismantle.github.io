---
title: Kinderleicht - Ein Raspberry Pi als Thin Client für Peakboard LINK
date: 2023-03-01 00:00:00 +0000
en_url: /Easy-as-Pi-Turning-a-Raspberry-Pi-into-a-Thin-Client-for-Peakboard-LINK.html
tags: link hardware
image: /assets/2027-01-04/title.jpg
image_header: /assets/2027-01-04/title.jpg
bg_alternative: true
read_more_links:
  - name: Blick durchs Schlüsselloch - Peakboard LINK kennenlernen
    url: /de/peakboard-hub/peakboard-link/
  - name: Artikel rund um Peakboard LINK
    url: /de/category/link
  - name: Artikel rund um Hardware
    url: /de/hardware/
  - name: Offizielle Dokumentation zu Peakboard LINK (Englisch)
    url: https://help.peakboard.com/hub/en-hub_peakboard-link.html
downloads:
  - name: peakboard-thinclient-20261211.img.xz (fertiges SD-Karten-Image, etwa 1 GB)
    url: https://github.com/HowToDismantle/howtodismantle.github.io/releases/download/rpi-thinclient-20261211/peakboard-thinclient-20261211.img.xz
  - name: RPIThinClient.zip (Build-Skripte, um das Image selbst zu bauen)
    url: /assets/2027-01-04/RPIThinClient.zip
---
Im [ersten Blick auf Peakboard LINK](/de/peakboard-hub/peakboard-link/) haben wir gesehen, dass eine LINK-Anwendung auf dem Peakboard-Hub-Server läuft und der Bildschirm vor dem Werker nur noch einen Browser braucht. Damit kommen sehr günstige Anzeigegeräte ins Spiel. Ein Raspberry Pi kostet einen Bruchteil eines normalen Industrie-PCs, er ist klein genug, um ihn hinten an jeden Monitor zu kleben, und er lässt ein aktuelles Chromium problemlos laufen.

Ein Raspberry Pi frisch aus der Packung ist aber noch kein Anzeigegerät. Er startet in einen Desktop, fragt beim ersten Start nach einem Benutzernamen, und irgendjemand muss den Browser öffnen, die URL eintippen und F11 drücken. In diesem Artikel bauen wir ein SD-Karten-Image, das all das überspringt: Der Pi startet direkt in einen Vollbild-Browser, der genau eine Peakboard-LINK-Anwendung zeigt. Kein Desktop, keine Anmeldung, keine Adressleiste. Alle Einstellungen, von der LINK-URL bis zum WLAN-Passwort, stehen in einer einzigen Textdatei auf der SD-Karte, die wir an jedem Windows-PC bearbeiten können.

Das fertige Image steht am Ende dieses Artikels zum Download bereit. Wer einfach nur einen funktionierenden Thin Client möchte, kann den Teil zum Bauen überspringen und direkt bei [Die SD-Karte beschreiben](#die-sd-karte-beschreiben) weiterlesen.

## Was im Image steckt

Das Image basiert auf dem offiziellen **Raspberry Pi OS Lite 64-bit**, der Variante ohne Desktop. Darauf kommen nur wenige Bausteine:

- **cage**, ein winziger Wayland-Compositor, der für Kiosk-Systeme gebaut ist. Er zeigt genau eine Anwendung im Vollbild und sonst nichts; es gibt keinen Desktop, keine Taskleiste und keine Möglichkeit, in ein anderes Fenster zu wechseln.
- **Chromium** im Kiosk-Modus, ausgeführt von einem Benutzer namens `kiosk` ohne besondere Rechte.
- Eine Handvoll kleiner Skripte und systemd-Dienste, die beim Start die Konfigurationsdatei lesen und anwenden.

Das Image läuft auf dem Raspberry Pi 3B/3B+, 4, 400, 5, den Compute-Modulen CM4 und CM5 und dem Zero 2 W. Getestet haben wir es auf einem Raspberry Pi 3 Model B. Das funktioniert, aber Chromium ist auf diesem alten Modell spürbar langsam, und Anwendungen mit vielen Animationen können ruckeln. Für den produktiven Einsatz ist ein Raspberry Pi 4 oder 5 die bessere Wahl, und er startet dieselbe SD-Karte ohne jede Änderung.

## Das Image bauen

Wir bauen das Image auf einem Windows-PC. Der Build läuft in **WSL2** (Windows-Subsystem für Linux) mit Ubuntu, denn er braucht Linux-Werkzeuge, um die Partitionen des Images zu öffnen und zu verändern. Falls WSL noch nicht installiert ist, erledigt das ein einziger Befehl in einer PowerShell mit Administratorrechten, gefolgt von einem Neustart:

{% highlight powershell %}
wsl --install -d Ubuntu
{% endhighlight %}

Dann laden wir `RPIThinClient.zip` aus dem Download-Bereich herunter und entpacken es, zum Beispiel nach `C:\RPIThinClient`. Der Ordner enthält:

| Pfad | Zweck |
|---|---|
| `boot/kiosk.txt` | Vorlage der Konfigurationsdatei, die auf der SD-Karte landet |
| `overlay/` | Skripte, systemd-Dienste und die Startseite, die ins Image kopiert werden |
| `build/build-image.sh` | Das Build-Skript |
| `flash-sdcard.ps1` | Optionales PowerShell-Skript, um das Image auf eine SD-Karte zu schreiben |

Der Build selbst ist ein einziger Befehl in einer normalen PowerShell. Er installiert in Ubuntu die drei Werkzeuge, die das Skript braucht, und startet dann das Skript als root. Der `sed`-Teil entfernt Windows-Zeilenenden aus dem Skript, falls das Zip mit solchen entpackt wurde.

{% highlight powershell %}
wsl -d Ubuntu -u root -- bash -c "apt-get install -y qemu-user-static parted xz-utils && SRC_DIR=/mnt/c/RPIThinClient bash <(sed 's/\r$//' /mnt/c/RPIThinClient/build/build-image.sh)"
{% endhighlight %}

Der Build dauert eine Weile, ein guter Moment für einen Kaffee. Im Hintergrund passiert Folgendes:

1. **Basis-Image herunterladen.** Das Skript lädt das aktuelle Raspberry Pi OS Lite (64-bit) von raspberrypi.com und prüft seine SHA-256-Prüfsumme.
2. **Platz schaffen.** Es vergrößert das Image um 1,8 GB, damit Chromium Platz hat, und hängt beide Partitionen ein: die kleine Boot-Partition und das Linux-Dateisystem.
3. **Unsere Dateien kopieren.** Alles aus `overlay/` wird ins Dateisystem kopiert, und die Konfigurationsvorlage landet als `kiosk.txt` auf der Boot-Partition.
4. **Software installieren.** Das ist der raffinierte Teil. Der Pi hat einen ARM-Prozessor, unser PC aber einen von Intel oder AMD. Mit `qemu-user-static` kann Linux ARM-Programme emuliert ausführen. Das Skript wechselt also einfach per `chroot` in das Dateisystem des Pi und ruft `apt-get install cage chromium ...` auf, als liefe es auf einem echten Pi. Deshalb ist dieser Schritt auch der langsamste.
5. **Benutzer und Dienste einrichten.** Der Standardbenutzer `pi` und der Assistent, der beim ersten Start nach einem Benutzernamen fragt, werden entfernt. Zwei neue Benutzer werden angelegt: `kiosk`, der den Browser ausführt, und `admin`, der nur für SSH gedacht ist. Beide bleiben gesperrt, bis wir ein Passwort setzen.
6. **Leiser Start.** Der Regenbogen-Startbildschirm und die Boot-Meldungen werden abgeschaltet, sodass der Bildschirm schwarz bleibt, bis der Browser erscheint.
7. **Packen.** Das Image wird mit `xz` komprimiert, damit schrumpft es von etwa 5 GB auf etwa 1 GB.

Das Ergebnis ist eine Datei wie `out\peakboard-thinclient-20261211.img.xz` mit einer `.sha256`-Datei daneben. Genau diese Datei bieten wir unten zum Download an.

## Die SD-Karte beschreiben

Um das Image auf eine SD-Karte zu schreiben, verwenden wir den [Raspberry Pi Imager](https://www.raspberrypi.com/software/). Wir wählen unser Pi-Modell, scrollen unter **Choose OS** nach unten zu **Use custom** und wählen die `.img.xz`-Datei aus. Der Imager entpackt sie beim Schreiben. Unter **Choose Storage** wählen wir die SD-Karte und starten den Schreibvorgang. Eine SD-Karte mit 8 GB reicht aus.

Ein wichtiges Detail: Vor dem Schreiben bietet der Imager eine **OS customisation** an (Benutzername, WLAN, SSH). Hier sagen wir **No**. Unser Image hat seine eigene Konfigurationsdatei, und die Einstellungen des Imagers würden nur dazwischenfunken.

Alternativ schreibt `flash-sdcard.ps1` aus dem Zip das entpackte `.img` aus einer PowerShell mit Administratorrechten auf eine Karte und kann im selben Schritt die LINK-URL setzen.

## Die Konfigurationsdatei

Nach dem Schreiben zeigt Windows ein neues Laufwerk namens **bootfs**. Das ist die Boot-Partition der SD-Karte, und sie ist mit FAT32 formatiert, sodass jeder PC sie lesen und beschreiben kann. Darin finden wir die Datei `kiosk.txt`. Wir öffnen sie mit dem Editor, und das ist schon die gesamte Konfiguration:

![kiosk.txt des Peakboard Thin Client im Editor geöffnet, mit LINK-URL, Zoom, Drehung, Hostname und WLAN-Einstellungen](/assets/2027-01-04/kiosk-txt-in-notepad.png)

Das Format ist einfach: ein `SCHLÜSSEL=Wert` pro Zeile, und Zeilen, die mit `#` beginnen, sind Kommentare. Für den ersten Start zählen diese Einstellungen:

**URL** ist die Adresse unserer LINK-Anwendung. Wir finden sie im Bereich **Peakboard LINK** des Hubs neben der Instanz, wie im [ersten Blick auf LINK](/de/peakboard-hub/peakboard-link/) beschrieben. Jeder Pi sollte seine eigene LINK-Instanz bekommen, denn alle Clients einer Instanz teilen sich denselben Bildschirm und Zustand.

![Seite Peakboard LINK im Hub mit der App AGV Monitoring, laufender Instanz AGV Monitoring #1, QR-Code und Instanz-URL](/assets/2026-10-19/peakboard-link-instance-url-qr-code.png)

**HOSTNAME** ist der Netzwerkname des Pi. Wenn wir mehrere Thin Clients betreiben, macht ein Name wie `pb-assembly-01` es deutlich leichter, das richtige Gerät im Router oder im Netzwerk zu finden.

**WIFI_SSID** und **WIFI_PASSWORD** sind Name und Passwort des WLANs. Hängt der Pi an einem Netzwerkkabel, lassen wir `WIFI_SSID` leer. **WIFI_COUNTRY** ist keine Kür: Raspberry Pi OS lässt das WLAN-Funkmodul ausgeschaltet, bis ein Land gesetzt ist, weil die erlaubten Kanäle von Land zu Land verschieden sind.

Die übrigen Einstellungen sind **ZOOM** für den Zoomfaktor des Browsers, **ROTATION** für hochkant montierte Monitore (90 oder 270), **TIMEZONE** und **DAILY_REBOOT**, eine Uhrzeit, zu der der Pi jede Nacht neu startet. Ein täglicher Neustart ist eine gute Angewohnheit für ein Gerät, das rund um die Uhr läuft und um das sich niemand kümmert.

Nach dem Speichern werfen wir die Karte aus, stecken sie in den Pi, schließen den Monitor an und schalten ein. Der allererste Start dauert etwas länger, weil der Pi das Dateisystem auf die volle Größe der Karte erweitert.

## Der erste Start

Als Erstes sehen wir auf dem Bildschirm eine kleine Startseite. Sie zeigt die URL, die sie zu erreichen versucht, zusammen mit dem Hostnamen und der IP-Adresse des Pi. Solange es kein Netzwerk gibt oder der Hub nicht antwortet, bleibt sie auf dieser Seite und versucht es alle drei Sekunden erneut. Sobald der Hub antwortet, wechselt sie zur LINK-Anwendung.

![Startseite des Peakboard Thin Client mit Ladekreis und Connecting, dazu die LINK-Ziel-URL, der Gerätename und die IP-Adresse](/assets/2027-01-04/thin-client-connecting-splash.png)

Diese Startseite ist mehr als Kosmetik. Ohne sie würde Chromium seine eigene Fehlerseite zeigen, wenn der Pi schneller startet, als sich das WLAN verbindet, und er bliebe für immer auf dieser Fehlerseite stehen. Das passiert öfter, als man denkt, zum Beispiel nach einem Stromausfall, wenn alle Geräte gleichzeitig starten und der Hub-Server noch nicht bereit ist.

Wenn die LINK-Anwendung zum ersten Mal lädt, zeigt sie den Bildschirm **nicht lizenziert** mit einem Screen Code. Wie im [ersten Blick auf LINK](/de/peakboard-hub/peakboard-link/) gehen wir in den Bereich Peakboard LINK des Hubs, öffnen die Gerätelizenzen, finden das Gerät anhand seines Screen Codes und schalten seine Lizenz ein. Der Pi wechselt von selbst zur Anwendung.

![Dialog Peakboard LINK devices im Hub mit 9 von 10 verfügbaren Gerätelizenzen und aktivierter License-Checkbox für Device 1](/assets/2026-10-19/peakboard-link-device-license-assignment.png)

Stürzt der Browser aus irgendeinem Grund ab, startet systemd ihn nach drei Sekunden neu. Und wenn wir `kiosk.txt` ändern, während der Pi läuft (dazu unten mehr), startet der Browser innerhalb weniger Sekunden mit den neuen Einstellungen.

## Eine Lektion aus dem Test: die IP-Adresse verwenden

In unserem Test hat sich der Pi sofort mit dem WLAN verbunden, aber die LINK-Anwendung kam nicht. Die URL enthielt den Hostnamen des PCs, auf dem der Hub läuft, so wie wir ihn im Büro eintippen würden. Der Pi konnte diesen Namen nicht auflösen: Viele Windows-Hostnamen funktionieren nur innerhalb einer Windows-Domäne oder über Mechanismen, die der Pi nicht nutzt, und der DNS des Routers kannte den Namen auch nicht.

Dafür gibt es zwei Lösungen: Wir verwenden die IP-Adresse des Hub-Servers in der URL, oder wir sorgen dafür, dass der Hostname im DNS-Server des Netzwerks eingetragen ist. Wenn wir die IP-Adresse nehmen, sollte der Server eine feste Adresse oder eine DHCP-Reservierung im Router haben. Sonst landen die Thin Clients wieder auf der Startseite, sobald der Server eine neue Adresse bekommt.

## Fehlersuche ohne Tastatur

Ein Thin Client hat meist keine Tastatur, und der Bildschirm zeigt nur den Browser. Wie finden wir also heraus, was nicht stimmt, wenn die Anwendung nicht erscheint? Das Image schreibt einen kurzen Statusbericht auf die SD-Karte, 1,5 Minuten und noch einmal 5 Minuten nach jedem Start. Wir nehmen einfach die Karte heraus, stecken sie in einen PC und öffnen **kiosk-status.txt** auf dem Laufwerk bootfs, direkt neben `kiosk.txt`. Hier der interessante Teil des Berichts unseres Testgeräts:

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

Der Bericht zeigt, ob der Pi eine IP-Adresse hat, ob das WLAN verbunden ist, welche Funknetze der Pi sieht, ob sich der Hostname aus der URL auflösen lässt und ob der Server antwortet. Am Ende folgen die letzten Zeilen des Logs. Damit sind die meisten Probleme in einer Minute gefunden: ein Tippfehler im WLAN-Passwort, ein falscher Ländercode oder ein Hostname, den der Pi nicht auflösen kann.

## Fernzugriff mit SSH

Bei Geräten, die irgendwo schwer erreichbar montiert sind, nervt das Herausnehmen der SD-Karte schnell. Deshalb hat das Image einen SSH-Server, der standardmäßig ausgeschaltet ist. Um ihn zu nutzen, setzen wir zwei Zeilen in `kiosk.txt`:

```
SSH=on
ADMIN_PASSWORD=SomethingSecret
```

Beim nächsten Start setzt der Pi das Passwort des Benutzers `admin`, schaltet SSH ein und **löscht das Passwort anschließend aus `kiosk.txt`**, damit es nicht lesbar auf der Karte stehen bleibt. Ab dann können wir uns von jedem PC aus anmelden:

{% highlight powershell %}
ssh admin@pb-assembly-01.local
{% endhighlight %}

Um die URL oder eine andere Einstellung zu ändern, bearbeiten wir dieselbe Datei direkt auf dem Pi:

{% highlight bash %}
sudo nano /boot/firmware/kiosk.txt
{% endhighlight %}

Der Pi beobachtet diese Datei. Sobald wir sie speichern, werden die neuen Einstellungen angewendet, und der Browser startet mit der neuen URL. Ein Neustart ist nicht nötig.

## Fazit

Mit Peakboard LINK läuft die Anwendung auf dem Hub, und das Gerät vor dem Bildschirm muss nur noch einen Browser zeigen. Ein Raspberry Pi mit diesem Image macht genau das und sonst nichts: Er startet direkt in die LINK-Anwendung, erholt sich selbst von Netzwerkproblemen und Browserabstürzen und lässt sich von jedem einrichten, der eine Textdatei im Editor bearbeiten kann.

Am schnellsten geht es mit dem fertigen Image aus dem Download-Bereich. Wir schreiben es auf eine SD-Karte, setzen URL und WLAN in `kiosk.txt` und stecken es ein. Wer etwas ändern möchte, etwa einen Druckertreiber oder eine andere Startseite ergänzen, findet die Build-Skripte im Zip, und das ganze Image lässt sich mit einem einzigen Befehl neu bauen.
