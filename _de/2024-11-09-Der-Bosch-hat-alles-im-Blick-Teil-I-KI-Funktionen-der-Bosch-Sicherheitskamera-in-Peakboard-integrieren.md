---
title: "KI-Funktionen einer Bosch-Kamera in Peakboard nutzen"
description: "Die Bosch FLEXIDOME indoor 5100i erkennt Personen und Fahrzeuge direkt auf der Kamera. Wir zeigen mit ihrer KI-Objektzählung die Belegung eines Parkplatzes."
date: 2024-11-09 12:00:00 +0200
en_url: /hardware/cameras/bosch-camera-ai/
tags: hardware image
image: /assets/2024-11-09/title.png
image_header: /assets/2024-11-09/title_landscape.png
read_more_links:
  - name: Peakboard Hardware Guide
    url: /de/hardwareguide.html
  - name: Produktseite der Bosch-Kamera (Englisch)
    url: https://www.boschsecurity.com/us/en/news/product-news/flexidome-5100i/
  - name: YouTube - Ein Bosch-IP-Kamerasystem ins Dashboard integrieren (Englisch)
    url: https://www.youtube.com/watch?v=ztthsCF4USw&ab_channel=PeakboardEN
  - name: Der Bosch hat alles im Blick - Teil II - Kamerabilder und Streams in Peakboard-Anwendungen einbinden
    url: /de/hardware/kameras/kamerabild-rtsp-stream/
downloads:
  - name: BoschCamParkingLot.pbmx
    url: /assets/2024-11-09/BoschCamParkingLot.pbmx
redirect_from:
  - /de/Der-Bosch-hat-alles-im-Blick-Teil-I-KI-Funktionen-der-Bosch-Sicherheitskamera-in-Peakboard-integrieren.html
permalink: /de/hardware/kameras/bosch-kamera-ki/
---
Die Bosch FLEXIDOME indoor 5100i IR ist eine Sicherheitskamera mit eingebauter KI, die Objekte wie Personen und Fahrzeuge direkt auf der Kamera erkennt und zählt. Im ersten Teil unserer Bosch-[Kamera](/de/hardware/kameras/)-Reihe richten wir diese KI-Funktionen ein und zeigen die aktuelle Belegung von zwei Parkreihen in einem Peakboard-Dashboard.

Das deutsche Unternehmen Bosch bietet mit der FLEXIDOME indoor 5100i IR - 8MP eine innovative Kamera an. Sie ist nicht nur eine gewöhnliche Sicherheitskamera, sondern bringt auch einige interessante KI-Funktionen für die Überwachung öffentlicher Bereiche mit.

Die Kamera kann Objekte in ihrem Sichtfeld erkennen. Zum Beispiel erkennt sie Personen oder Fahrzeuge und kann mit diesen Informationen allerhand magische Dinge anstellen.

In diesem Artikel geben wir einen kurzen Überblick darüber, wie die Bosch-Kamera konfiguriert und mit einer Peakboard-Anwendung verbunden wird. Im [zweiten Teil dieser Serie zur Bosch-Kamera](/de/hardware/kameras/kamerabild-rtsp-stream/) sehen wir uns an, welche Möglichkeiten es gibt, das Kamerabild in ein Peakboard-Dashboard einzubinden.

Zu diesem Thema gibt es außerdem ein schönes [YouTube-Video](https://www.youtube.com/watch?v=ztthsCF4USw&ab_channel=PeakboardEN).

Das folgende Bild zeigt das Problem, das wir lösen wollen. Es zeigt einen Parkplatz aus der Vogelperspektive. Wie zu sehen ist, gibt es zwei Reihen von Stellplätzen.

Die obere Reihe nennen wir Lot A, die untere Reihe Lot B. Ziel ist ein Dashboard, das die aktuelle Belegung dieser beiden Bereiche anzeigt.

![Blick der Bosch-FLEXIDOME-Kamera auf einen Parkplatz, obere Reihe Lot A und untere Reihe Lot B für Peakboard markiert](/assets/2024-11-09/010.png)

## Die Kamera konfigurieren

Jede Bosch-Kamera bringt eine Weboberfläche mit. Erweiterte Einstellungen lassen sich allerdings nur über eine Desktopanwendung namens "Configuration Manager" ändern.

Als Erstes fügen wir die Kamera im Configuration Manager hinzu. Dann verbinden wir die Kamera mit einem MQTT-Broker. In unserem Fall wählen wir für die Vorlagen den Peakboard-MQTT-Broker, aber jeder andere Broker funktioniert genauso.

![Bosch Configuration Manager, Reiter MQTT mit Peakboard-Broker templates.peakboard.rocks und Topic-Präfix TrafficControl](/assets/2024-11-09/020.png)

Die eigentliche Magie passiert im Reiter **VCA > Tasks**. Hier können wir "Tasks" anlegen. Ein Task sendet eine MQTT-Nachricht, sobald ein festgelegter Auslöser eintritt. Für unser Projekt brauchen wir zwei Tasks: einen für Lot A und einen für Lot B.

![Bosch Configuration Manager, Reiter VCA Tasks mit den Aufgaben Lot A und Lot B und Zähler-Overlay, Zählwerte für Peakboard](/assets/2024-11-09/030.png)

Für unsere Tasks wählen wir einen Auslöser. In unserem Fall ist das "Object in field".

![Bosch-Dialog Create a Task mit Auslösern wie Object in field, Crossing line und Loitering für die Peakboard-Parkplatzzählung](/assets/2024-11-09/040.png)

Anschließend wenden wir den Task auf ein Feld im Sichtbereich der Kamera an. Der folgende Screenshot zeigt Task und Feld für Lot A. Das Feld ist im Kamerabild hervorgehoben.

![Bosch-Aufgabenkonfiguration mit Field 2 als grün gestrichelte Fläche über der oberen Parkreihe mit Autos für Peakboard](/assets/2024-11-09/050.png)

Außerdem stellen wir den Überschneidungsauslöser auf "edge of box". So wird das Ereignis auch dann ausgelöst, wenn sich nur ein Teil eines Autos im Feld befindet. Natürlich könnten wir es auch so einstellen, dass das ganze Auto im Feld sein muss, aber in unserem Fall ergibt das keinen Sinn.

![Bosch-Kameraeinstellung Intersection trigger auf Edge of box, damit auch teilweise sichtbare Autos für Peakboard zählen](/assets/2024-11-09/060.png)

## Die Datenquelle konfigurieren

Sehen wir uns an, wie unsere Task-Konfiguration auf der MQTT-Seite aussieht.
Die Kamera erzeugt jedes Mal eine MQTT-Nachricht, wenn ein Task ausgelöst wird oder sich auf irgendeine Weise ändert.

Der folgende Screenshot zeigt den Topic-Baum der MQTT-Nachricht, bis hinunter zum Payload:

![MQTT-Topicbaum TrafficControl RuleEngine OccupancyCounter mit Payloads für Lot A und Lot B mit Data Count für Peakboard](/assets/2024-11-09/070.png)

Werfen wir einen Blick auf die Peakboard-Seite. In der Datenquelle legen wir zwei Subscriptions mit den komplexen Topics an.

Wir verwenden den einfachen Datenpfad `Data.Count`, sodass kein Skript nötig ist, um den eigentlichen Wert aus der JSON-Nachricht zu holen. Das übernimmt die Peakboard-Engine für uns und übersetzt das JSON in einen Payload, der sich direkt verwenden lässt.

![Peakboard-MQTT-Datenquelle mit Abos LotA und LotB über den Datenpfad Data.Count, der MQTT Tester zeigt die Werte 6 und 5](/assets/2024-11-09/080.png)

Dann binden wir eine schöne Kachel an die beiden Werte der Datenquelle.

![Peakboard Designer mit Parking Lot Monitoring, Kacheln Lot A und Lot B an Datenquelle BoschCam gebunden, Werte 6 und 5](/assets/2024-11-09/090.png)

## Ergebnis

Ein Blick auf das fertige Ergebnis zeigt, wie gut die Belegungserkennung funktioniert. Sobald ein Auto in eines der beiden Felder hineinfährt oder es verlässt, werden die Daten angepasst und auf dem Peakboard-Bildschirm angezeigt. Autos außerhalb der Stellplatzbereiche werden nicht mitgezählt.

![Peakboard-Dashboard Parking Lot Monitoring mit Lot A bei 5 und Lot B bei 3 neben dem Livebild der Bosch-Kamera vom Parkplatz](/assets/2024-11-09/100.png)
