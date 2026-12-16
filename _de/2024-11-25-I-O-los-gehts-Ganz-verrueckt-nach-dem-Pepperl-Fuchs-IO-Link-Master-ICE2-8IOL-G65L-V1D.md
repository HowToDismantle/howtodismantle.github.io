---
title: "Pepperl+Fuchs IO-Link-Master ICE2 mit Peakboard verbinden"
description: "Ein IO-Link-Master bindet intelligente Sensoren über IO-Link-Stecker an. Wir verbinden den Pepperl+Fuchs ICE2 und einen Ultraschallsensor mit Peakboard."
date: 2024-11-25 12:00:00 +0200
en_url: /hardware/io-modules/pepperl-fuchs-io-link-master/
tags: hardware mqtt api opcua
image: /assets/2024-11-25/title.png
image_header: /assets/2024-11-25/title_landscape.png
read_more_links:
  - name: I/O, los geht's - Per Anhalter durch die I/O-Geräte
    url: /de/hardware/io-module/io-module-ueberblick/
  - name: Website von Pepperl+Fuchs
    url: https://www.pepperl-fuchs.com/germany/de/classid_4996.htm?view=productdetails&prodid=96749
downloads:
  - name: PFIOLinkMaster.pbmx
    url: /assets/2024-11-25/PFIOLinkMaster.pbmx
redirect_from:
  - /de/I-O-los-gehts-Ganz-verrueckt-nach-dem-Pepperl-Fuchs-IO-Link-Master-ICE2-8IOL-G65L-V1D.html
permalink: /de/hardware/io-module/pepperl-fuchs-io-link-master/
---
Ein IO-Link-Master ist ein I/O-Modul, das Sensoren über genormte IO-Link-Stecker statt über blanke Adern anbindet und ihre Messwerte und Parameter weitergibt. In diesem Artikel verbinden wir den IO-Link-Master ICE2-8IOL-G65L-V1D von Pepperl+Fuchs mit einem Ultraschall-Abstandssensor mit Peakboard und lesen den Abstand zum nächsten Objekt.

In diesem Blog haben wir bereits einige verschiedene Wege besprochen, Sensoren in eine Peakboard-Anwendung einzubinden. Einen Überblick über diese Artikel gibt [Per Anhalter durch die I/O-Geräte](/de/hardware/io-module/io-module-ueberblick/).

Im heutigen Artikel sehen wir uns eine anspruchsvollere und etwas teurere Art von I/O-Modul an: einen IO-Link-Master.

Der wesentliche Unterschied zwischen einem IO-Link-Master und anderen I/O-Modulen ist, dass beim IO-Link die Sensoren nicht über blanke Drähte angeschlossen werden. Stattdessen kommt der IO-Link-Stecker zum Einsatz. Ein Sensor muss also einen solchen IO-Link-Stecker mitbringen, damit er an einem IO-Link-Master betrieben werden kann.

Der IO-Link-Master, den wir in diesem Artikel verwenden, ist der Pepperl+Fuchs IO-Link-Master ICE2-8IOL-G65L-V1D.

![Pepperl+Fuchs IO-Link-Master ICE2-8IOL-G65L-V1D im schwarzen Gehäuse mit acht M12-Sensorports, angebunden an Peakboard](/assets/2024-11-25/010.png)

Als Sensor verwenden wir den Pepperl+Fuchs UC250-F77-EP-IO-V31. Das ist ein Ultraschall-Abstandssensor, der mithilfe von Ultraschallwellen den Abstand zum nächsten Objekt im Erfassungsbereich des Sensors misst.

Er kann prüfen, ob ein Bereich belegt ist (z. B. ob eine Person in der Nähe steht). Außerdem erkennt er, ob ein Objekt vorbeikommt und wie weit es entfernt ist.

![Pepperl+Fuchs Ultraschall-Distanzsensor der Serie F77 im grün-schwarzen Gehäuse mit M8-Stecker, per IO-Link für Peakboard](/assets/2024-11-25/020.png)

## Konfiguration des IO-Link-Masters

Wie andere I/O-Module bringt auch der IO-Link-Master eine Weboberfläche mit. Wie ein IO-Link-Gerät funktioniert, ist in einer IODD-Datei (IO Device Description) beschrieben.

Am einfachsten kommen wir an die IODD-Datei für unseren Sensor, indem wir die [Website des IODD Finder](https://ioddfinder.io-link.com/) aufrufen und dort die exakte Bezeichnung unseres Sensors eingeben.

Danach öffnen wir die Weboberfläche des IO-Link-Masters und navigieren zu **Attached Devices > IODD FILES**. Dort laden wir die IODD-Datei auf den IO-Link-Master hoch.

![Pepperl+Fuchs-Weboberfläche, Reiter IODD FILES mit hochgeladenen IODD-Dateien und Button Upload File, bereit für Peakboard](/assets/2024-11-25/030.png)

Unseren Sensor haben wir am physischen Port 3 eingesteckt. Wechseln wir also auf den Tab **Port 3**, sehen wir die Details des Sensors, die der Hersteller in der IODD-Datei hinterlegt hat. Über die eindeutige Produkt-ID werden der physische Sensor und die IODD-Datei einander zugeordnet.

![Pepperl+Fuchs-Seite IO-Link Device Port 3 mit Angaben zum Ultraschallsensor UC250-F77-EP-IO-V31, später von Peakboard gelesen](/assets/2024-11-25/040.png)

## Zugriff auf die Daten aus Peakboard

Auf Seiten des Datenkonsumenten gibt es mehrere Wege, auf den IO-Link-Master zuzugreifen. Natürlich bringt er eine eingebaute MQTT-Anbindung mit, und die ist immer eine gute Wahl. Für den nächsten Schritt nutzen wir aber den eingebauten OPC-UA-Server-Endpunkt. OPC UA statt MQTT zu verwenden, hat in diesem Zusammenhang zwei Vorteile:

- Bei OPC UA ist der Server gleich dabei, wir können Peakboard also direkt mit dem IO-Link-Master verbinden, während MQTT einen Broker dazwischen braucht.
- Dank der IODD-Datei weiß der IO-Link-Master genau, welche Art von Daten vom Sensor kommt und wie sie zu interpretieren ist. Wir müssen uns also kaum um Schleifen durch JSON oder andere Datenkonvertierungen kümmern, sondern ziehen den fertig nutzbaren Wert einfach per Drag-and-drop aus der OPC-UA-Quelle.

Wir legen also eine neue OPC-UA-Datenquelle an und fügen zwei Subscriptions hinzu. Durch die OPC-UA-Knoten können wir uns durchklicken, und hier zeigt sich die volle Stärke des Zusammenspiels von IO-Link und IODD-Datei.

Unter dem jeweiligen Port und dem angeschlossenen Gerät werden die passenden Metadaten angezeigt. Der OPC-UA-Server "weiß" bereits, dass der Sensor zwei relevante Datenwerte liefert:
* Ob sich ein Objekt im Erfassungsbereich des Sensors befindet
* Den Abstand des Objekts

Auch die richtigen Datentypen sind hier hinterlegt. Auf der rechten Seite sehen wir sogar eine kurze Beschreibung des jeweiligen Werts.

![Peakboard-Dialog Select OPC UA nodes mit ausgewählten Knoten Distance in mm und State of switching output 1 unter Port 3](/assets/2024-11-25/050.png)

So sieht die fertig eingerichtete Datenquelle aus:

![Peakboard-OPC-UA-Datenquelle auf opc.tcp://192.168.20.110 mit Abos für Distanz und Schaltausgang, Vorschau zeigt 16383](/assets/2024-11-25/060.png)

Das Board selbst ist schnell gebaut. Wir binden die OPC-UA-Quelle an ein Textfeld und an ein Icon, das sein Aussehen über eine Regel für bedingte Formatierung ändert.

![Peakboard Designer mit Ultrasonic Distance Sensor Test, Distanztext und Icon Object found mit bedingter Formatierungsregel](/assets/2024-11-25/070.png)

## Ergebnis

Die folgenden GIFs zeigen das Endergebnis. Bewegt sich eine Hand auf den Sensor zu und wieder von ihm weg, ändern sich die Werte für "Abstand" und "Objekt erkannt" entsprechend.

![Pepperl+Fuchs-Ultraschallsensor an einem Holzbrett, eine Hand bewegt sich davor und ändert den Distanzwert in Peakboard](/assets/2024-11-25/result0.gif)

![Peakboard-Bildschirm Ultrasonic Distance Sensor Test mit Distanz in mm und Icon Object found, die sich mit der Hand ändern](/assets/2024-11-25/result1.gif)
