---
title: "Bodenfeuchte messen mit der Peakboard Edge 2"
description: "Die Peakboard Edge 2 liest analoge Sensoren an vier I/O-Ports. Wir schließen einen Sensor für Bodenfeuchte und Temperatur an und zeigen die Werte."
date: 2023-08-21 02:00:00 +0200
en_url: /hardware/peakboard-edge-soil-humidity/
tags: hardware
image: /assets/2023-08-21/title.png
read_more_links:
  - name: Der in diesem Artikel verwendete Sensor bei Amazon (Deutschland)
    url: https://www.amazon.de/Feuchtesensor-0-10V-2-Bodentemperatur-Bodenfeuchtesensor-Sender/dp/B082DJ6F9J/ref=sr_1_30?__mk_de_DE=%C3%85M%C3%85%C5%BD%C3%95%C3%91&crid=B8RQX4B0GNT7&keywords=feuchtesensor+24v&qid=1683540626&sprefix=feuchtesensor+24v,aps,92&sr=8-30
downloads:
  - name: EdgePlantMonitoring.pbmx
    url: /assets/2023-08-21/EdgePlantMonitoring.pbmx
redirect_from:
  - /de/Bauer-sucht-Feuchte-Bodenfeuchte-mit-der-neuen-Peakboard-Edge-2-Box-ueberwachen.html
permalink: /de/hardware/peakboard-edge-bodenfeuchte/
---
Die Peakboard Edge 2, erschienen im Herbst 2023, ist eine I/O-Box mit vier Ports, die analoge Sensoren mit Messbereich liest und nicht nur Ein/Aus-Signale wie ihr Vorgänger. In diesem Artikel schließen wir Schritt für Schritt einen Sensor für Bodenfeuchte und Temperatur an die Edge 2 an und zeigen beide Werte in einer Peakboard-Anwendung.

Im Herbst 2023 ist eine neue Version der Peakboard Edge Box erschienen. Version 1 kam 2019 auf den Markt und unterstützt nur sehr einfache Sensoren mit einem Ein/Aus-Zustand (z. B. Lichtsensoren). Edge 2 unterstützt dagegen vollständig analoge Sensoren, die in einem bestimmten Wertebereich arbeiten.

Dieser Artikel zeigt Schritt für Schritt, wie wir eine Edge 2 Box einrichten und mit einem Feuchte- und Temperatursensor die Bodenfeuchte und Temperatur in einer Peakboard-Anwendung anzeigen.

Den Sensor aus diesem Artikel gibt es bei [Amazon](https://www.amazon.de/Feuchtesensor-0-10V-2-Bodentemperatur-Bodenfeuchtesensor-Sender/dp/B082DJ6F9J/ref=sr_1_30?__mk_de_DE=%C3%85M%C3%85%C5%BD%C3%95%C3%91&crid=B8RQX4B0GNT7&keywords=feuchtesensor+24v&qid=1683540626&sprefix=feuchtesensor+24v,aps,92&sr=8-30). Jeder andere Sensor derselben Art tut es aber genauso. Sie funktionieren alle auf dieselbe Weise und folgen demselben Muster.

So sieht der Sensor nach dem Auspacken aus:

![Analoger Bodentemperatur- und Feuchtesensor 3001-TH mit Anleitung und grünen Klemmsteckern für die Peakboard Edge 2](/assets/2023-08-21/010.jpg)

## Sensor an die Edge 2 anschließen

Die Edge 2 bietet vier I/O-Ports. Jeder davon hat drei Anschlüsse:

* Stromversorgung plus
* Stromversorgung minus
* Ausgangsstrom des Sensors

Das Bild zeigt, wie das braune Kabel (plus) und das schwarze Kabel (minus) am ersten I/O-Port angeschlossen werden.

Da der Sensor zwei Ausgänge hat (Temperatur und Feuchte), schließen wir den ersten an den Stromeingang von I/O 1 und den zweiten an den Stromeingang von I/O 2 an. Der zweite Sensor (und damit I/O 2) braucht keine zusätzliche Stromversorgung. Beide Sensoren werden über das braune und das schwarze Kabel versorgt.

Achtung: Die Dokumentation ist an dieser Stelle falsch. Laut ihr steht ein graues Kabel für die Temperatur. Tatsächlich ist das Kabel grün.

![Sensorverkabelung an den Peakboard-Edge-2-Ports I/O 1 und I/O 2: braun plus, grün Temperatur, schwarz minus, weiß Feuchte](/assets/2023-08-21/020.jpg)

Danach sind wir im Grunde fertig und können die Box hochfahren und mit einem Netzwerk verbinden.

## Edge 2 im Designer einrichten

### Die Edge Box hinzufügen

Im Peakboard Designer gibt es einen eigenen Dialog zur Verwaltung aller Edge Boxen. Dort fügen wir die Box einfach mit ihrer IP-Adresse und den Zugangsdaten zur Box-Sammlung hinzu. Über den Tab *Connections* lässt sie sich bei Bedarf auch mit einem WLAN verbinden.

![Peakboard-Edge-Settings-Dialog im Designer mit der Box PeakboardEdge unter 192.168.0.185, Edge-Version 2.0.0.0 und Aktionen](/assets/2023-08-21/030.png)

Jetzt kommt der wichtigste Teil: die Konfiguration der Ports. Laut Sensordokumentation deckt der Temperatursensor einen Bereich von -45 bis 115 Grad Celsius ab, der durch eine Spannung von 0-10 V abgebildet wird. Genau das tragen wir in die Umrechnungstabelle ein.

![Peakboard-Edge-Porteinstellungen für Port 1 mit Spannungszuordnung 0 V zu -45 und 10 V zu 115 Grad für die Temperatur](/assets/2023-08-21/040.png)

Dasselbe machen wir für die Feuchte. Hier besagt die Dokumentation, dass die maximale Feuchte 10 V entspricht. Als wir den ganzen Sensor jedoch tatsächlich in ein Glas Wasser stellen, steigt der Wert nur bis 4,92 V. Deshalb lassen wir 5 V einer Feuchte von 100 % entsprechen. Vielleicht berechnet der chinesische Hersteller des Sensors die Feuchte auf eine andere Art. Wer weiß?

![Peakboard-Edge-Porteinstellungen für Port 2 mit 0,81909 V und Spannungszuordnung 0 V zu 0 und 5 V zu 100 Prozent Feuchte](/assets/2023-08-21/050.png)

### Das Dashboard erstellen

Zum Schluss müssen wir noch eine Edge-Datenquelle hinzufügen.

Der vorherige Schritt diente nur dazu, die Edge Box selbst einzurichten. Das müssen wir nur ein einziges Mal tun. Jedes Mal, wenn wir die Edge Box dann tatsächlich verwenden, fügen wir einfach eine Datenquelle für die Box hinzu. Das war's. Die gesamte Konfiguration ist bereits erledigt.

![Peakboard-Edge-Datenquelle MyEdge vom Typ Peakboard Edge 2.0, zugeordnet zur Box PeakboardEdge, Vorschau mit 192.168.0.185](/assets/2023-08-21/055.png)

Die Peakboard-Oberfläche selbst besteht aus ein paar Icon-Controls und Textfeldern, die an die Edge-Datenquelle gebunden sind. Erwähnenswert ist hier nur, dass Einheit und Format der Werte sorgfältig geprüft werden sollten:

![Peakboard-Designer-Canvas mit Pflanzen-, Tropfen- und Thermometer-Icons, Dialog Custom format mit 1 Nachkommastelle und °C](/assets/2023-08-21/060.png)

Und schon sind wir fertig. So sieht das Board im echten Einsatz aus:

![Topfpflanze mit Bodensensor an einer Peakboard Edge, dazu Peakboard Box und Fujitsu-Monitor mit 34 % Feuchte und 21,0 °C](/assets/2023-08-21/070.jpg)
