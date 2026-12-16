---
title: "Kamerabilder und Streams in Peakboard-Anwendungen einbinden"
description: "Zwei Wege, ein Kamerabild in Peakboard zu zeigen: ein Webbild, das regelmäßig neu lädt, oder ein RTSP-Livestream. Wir vergleichen beide mit einer Bosch-Kamera."
date: 2024-12-11 12:00:00 +0200
en_url: /hardware/cameras/camera-image-rtsp-stream/
tags: hardware
image: /assets/2024-12-11/title.png
image_header: /assets/2024-12-11/title_landscape.jpg
read_more_links:
  - name: Der Bosch hat alles im Blick - Teil I - KI-Funktionen der Bosch-Sicherheitskamera in Peakboard integrieren
    url: /de/hardware/kameras/bosch-kamera-ki/
  - name: Peakboard Hardware Guide
    url: /de/hardwareguide.html
  - name: Produktseite der Bosch-Kamera (Englisch)
    url: https://www.boschsecurity.com/us/en/news/product-news/flexidome-5100i/
  - name: YouTube - Ein Bosch-IP-Kamerasystem ins Dashboard integrieren (Englisch)
    url: https://www.youtube.com/watch?v=ztthsCF4USw&ab_channel=PeakboardEN
  - name: Bosch-Leitfaden zur Nutzung von RTSP (Englisch)
    url: https://community.boschsecurity.com/varuj77995/attachments/varuj77995/bt_community-tkb-video/241/1/RTSP%20usage%20with%20Bosch%20Video%20IP%20Devices.pdf
  - name: Einen RTSP-Multicast-Stream von einer Bosch-IP-Kamera anfordern (Englisch)
    url: https://community.boschsecurity.com/t5/Security-Video/How-to-request-a-RTSP-multicast-stream-from-a-BOSCH-IP-camera/ta-p/16494
downloads:
  - name: BoschCamParkingLot.pbmx
    url: /assets/2024-11-09/BoschCamParkingLot.pbmx
redirect_from:
  - /de/Der-Bosch-hat-alles-im-Blick-Teil-II-Kamerabilder-und-Streams-in-Peakboard-Anwendungen-einbinden.html
permalink: /de/hardware/kameras/kamerabild-rtsp-stream/
---
Ein Kamerabild kommt auf zwei Wegen in eine Peakboard-Anwendung: als Standbild aus dem Web, das in festen Abständen neu geladen wird und Bandbreite spart, oder als RTSP-Livestream für Szenen, die sich innerhalb von Sekunden ändern. Im zweiten Teil unserer Bosch-[Kamera](/de/hardware/kameras/)-Reihe binden wir beides ein und zeigen, was zu welchem Einsatz passt.

Vor ein paar Wochen haben wir gezeigt, wie sich mit der Bosch-Sicherheitskamera [die Belegung eines Parkplatzes überwachen](/de/hardware/kameras/bosch-kamera-ki/) lässt. Im heutigen Artikel geht es darum, das Kamerabild in eine Peakboard-Anwendung einzubinden.

Dafür gibt es zwei Methoden:
* Ein Webbild regelmäßig herunterladen und aktualisieren.
* Den RTSP-Stream der Kamera verwenden.

Wenn wir ein Webbild statt eines Streams einbetten, verringern wir die technische Komplexität und die benötigte Netzwerkbandbreite. Welche Wahl die beste ist, hängt aber vom Anwendungsfall ab.

Für die Überwachung eines Parkplatzes und seiner Belegung ist das Webbild die beste Wahl, weil sich die Situation nicht innerhalb von Sekunden ändert. Das Bild einmal pro Minute zu aktualisieren, reicht für den Betrachter völlig aus.

Anders sieht es aus, wenn wir fließenden Verkehr oder gar eine Maschine mit beweglichen Teilen überwachen. Hier ist ein Stream deutlich sinnvoller, weil wir dem Betrachter neue Informationen sofort liefern wollen.

## Das Kamerabild einbetten

Um das Bild der Bosch-Kamera einzubetten, verwenden wir ein Web-Browser-Control. Im URL-Feld tragen wir die URL des Bildes ein.

Für die Authentifizierung an der Quelle schreiben wir unsere Zugangsdaten direkt in die URL, unmittelbar vor die IP-Adresse oder den Servernamen: `UserName:Password@ServerName/...`. Hier ein Beispiel aus unserer aktuellen Demo-Umgebung:

{% highlight url %}
http://service:Peakboard_2023@192.168.20.152/snap.jpg?JpegCam=1
{% endhighlight %}

Die Aktualisierungszeit in Sekunden lässt sich als Eigenschaft des Controls festlegen. Für die automatische Aktualisierung ist also keinerlei Programmierung nötig.

![Peakboard-Webseitenelement zeigt ein Standbild der Bosch-Kamera vom Parkplatz mit snap.jpg-URL und Aktualisierungszeit](/assets/2024-12-11/010.png)

## Den Stream konfigurieren

Bevor wir den Kamerastream in unserer Anwendung verwenden, müssen wir ihn sorgfältig konfigurieren. Wichtig ist, Auflösung und Bildrate des Streams auf vernünftige Werte zu setzen. In unserem Fall reichen 512x288 Pixel bei 6 FPS (Bilder pro Sekunde) völlig aus.

Die Standardwerte sind oft absurd hoch (Full HD oder sogar 4K-Auflösung mit einer Bildrate von 30 FPS). Das verschwendet unnötig Bandbreite und kann sogar dazu führen, dass der Stream abbricht, wenn das Netzwerk die Bandbreite nicht bewältigt.

Die Bosch-Kamera bietet 4 Streaming-Endpunkte für 4 unterschiedliche Stream-Einstellungen. Dieser Screenshot zeigt unsere Konfiguration als zweiten Stream:

![Bosch FLEXIDOME indoor 5100i IR, Seite Encoder Streams mit Stream 2 auf 512x288 bei 6 fps für das Peakboard-RTSP-Video](/assets/2024-12-11/020.png)

## Den Stream in Peakboard einbetten

Um den Stream in das Video-Control unserer Peakboard-Anwendung einzubetten, verwenden wir eine ähnliche URL wie beim Webbild, aber mit einem anderen Protokoll. Für das Streaming nutzen wir [RTSP](https://en.wikipedia.org/wiki/Real-Time_Streaming_Protocol). Praktisch alle professionellen Kameras unterstützen dieses Protokoll.

Der Parameter `inst` legt den Stream-Endpunkt fest, so wie er im Backend konfiguriert ist (in unserem Fall Stream-Endpunkt 2); dazu kommen Benutzername und Passwort:

{% highlight url %}
rtsp://service:Peakboard_2023@192.168.20.152/?inst=2.
{% endhighlight %}

Sollen zusätzliche Metadaten direkt im Stream angezeigt werden (z. B. die erkannten Fahrzeugtypen), können wir die Parameter `meta` und `vcd` verwenden. Die URL sieht dann so aus:

{% highlight url %}
rtsp://service:Peakboard_2023@192.168.20.152/?inst=2&meta=1&vcd=1
{% endhighlight %}

Mehr über die Parameter und ihre Verwendung steht in der [PDF-Dokumentation](https://community.boschsecurity.com/varuj77995/attachments/varuj77995/bt_community-tkb-video/241/1/RTSP%20usage%20with%20Bosch%20Video%20IP%20Devices.pdf).

![Bosch FLEXIDOME indoor 5100i IR, Seite Encoder Streams mit Stream 2 auf 512x288 bei 6 fps für das Peakboard-RTSP-Video](/assets/2024-12-11/020.png)

## Ergebnis

Hier ist das Ergebnis unseres Demo-Boards für den Parkplatz. Die Qualität des statischen Bildes ist tatsächlich besser als die des Streams, weil wir den Stream mit einer sehr niedrigen Auflösung konfiguriert haben.

![Peakboard-Dashboard Parking Lot Monitoring mit Lot A bei 10 und Lot B bei 6 sowie Standbild und RTSP-Stream der Bosch-Kamera](/assets/2024-12-11/result.png)
