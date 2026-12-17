---
title: "Axis Q3556 mit Peakboard verbinden"
description: "Die AXIS Q3556-LVE ist eine 4K-Dome-Kamera mit KI-Objekterkennung auf dem Gerät. Wir bringen ihren Stream und die erkannten Objekte in eine Peakboard-Anwendung."
date: 2026-05-18 00:00:00 +0200
en_url: /hardware/cameras/axis-q3556/
tags: hardware image
image: /assets/2026-05-18/title.png
image_header: /assets/2026-05-18/title.png
bg_alternative: true
read_more_links:
  - name: Produktseite der Axis Q3556-LVE (Englisch)
    url: https://www.axis.com/products/axis-q3556-lve
  - name: Technische Dokumentation der Axis Q3556-LVE (Englisch)
    url: https://www.axis.com/products/axis-q3556-lve/support
  - name: Dokumentation der Axis VAPIX API (Englisch)
    url: https://developer.axis.com/vapix/
downloads:
  - name: AxisCamIntegrationDemo.pbmx
    url: /assets/2026-05-18/AxisCamIntegrationDemo.pbmx
redirect_from:
  - /de/Scharfer-Blick-schnelle-Daten-Axis-Q3556-und-Peakboard.html
permalink: /de/hardware/kameras/axis-q3556/
---
Die AXIS Q3556-LVE ist eine Dome-Kamera für den Außenbereich mit 4K-Sensor, Infrarotbeleuchtung und einer Deep-Learning-Einheit, die Personen, Fahrzeuge und Objekte direkt auf der Kamera erkennt und einordnet. In diesem Artikel gehen wir die Grundeinstellungen durch und bringen sowohl den Videostream als auch die Ergebnisse der Objekterkennung in eine Peakboard-Anwendung.

Das schwedische Unternehmen Axis Communications ist einer der weltweit führenden Hersteller von Netzwerkkameras und Überwachungslösungen. Die AXIS Q3556-LVE ist eine kompakte, außentaugliche Dome-Kamera mit 4K-Sensor, integrierter IR-Beleuchtung und fortschrittlicher Bildanalyse auf Basis von ARTPEL, der Deep-Learning-Prozessoreinheit von Axis. Die Q3556 nimmt aber nicht nur Video auf, sondern kann auch KI direkt auf dem Gerät (Edge) ausführen, um Objekte, Personen und Fahrzeuge zu erkennen und zu klassifizieren, ganz ohne separaten Server.

In diesem Artikel werfen wir einen Blick auf die grundlegenden Konfigurationseinstellungen der Kamera und darauf, wie wir die erweiterte Objekterkennung zusammen mit dem Kamerastream in eine Peakboard-Anwendung integrieren.

## Die Kamera einrichten

Die Kamera bringt ein typisches Webportal für jede Art von Konfiguration mit. Wir rufen im Browser einfach die IP-Adresse der Kamera auf und melden uns mit den Admin-Zugangsdaten an. Hier können wir Bildeinstellungen wie Belichtung, Weißabgleich und Wide Dynamic Range anpassen, um für die jeweilige Umgebung das beste Bild zu bekommen. In der Stream-Konfiguration legen wir Auflösung, Bildrate und Kompression für bis zu mehrere parallele Streams fest. Das ist praktisch, wenn wir einen hochauflösenden Stream für die Aufzeichnung und einen schlankeren für Peakboard brauchen. Außerdem finden wir dort den Analytics-Bereich, in dem wir Zonen für die Objekterkennung einrichten, Zähllinien konfigurieren und Regeln definieren, die Events auslösen, wenn bestimmte Objekte auftauchen oder eine Grenze überschreiten. Netzwerkeinstellungen, Benutzerverwaltung und der Zugriff auf die VAPIX API werden ebenfalls hier verwaltet. Damit ist das Webportal die zentrale Stelle, um die Kamera startklar zu machen, bevor wir sie mit Peakboard verbinden.

In unserem Beispiel verbinden wir die Kamera mit einem MQTT-Server. Die Einstellungen erklären sich größtenteils von selbst.

![MQTT-Client der Axis Q3556 mit aktivem Connect, Host test.mosquitto.org, Port 1883 und Device topic prefix für Peakboard](/assets/2026-05-18/axis-q3556-mqtt-broker-configuration.png)

Außerdem verwenden wir in unserem Beispiel eine App für die Objekterkennung, die als Plugin für die integrierte KI-Engine der Kamera läuft. Im Menü `Apps` können wir prüfen, ob die App korrekt installiert und einsatzbereit ist.

![Apps-Seite der Axis Q3556 mit installierter und aktiver AXIS Object Analytics 1.24.67, rot markiert, als Quelle für Peakboard](/assets/2026-05-18/axis-q3556-object-analytics-app-installed.png)

Die App selbst lässt sich dann im Portal im Bereich `Analytics` öffnen.

![Menü Analytics der Axis Q3556 mit AXIS Object Analytics, Status Running, Version 1.24.67 und Button Open, Basis für Peakboard](/assets/2026-05-18/axis-q3556-analytics-menu-object-analytics.png)

In der Analytics-App legen wir ein sogenanntes Szenario an. Ein Szenario kann man sich als eine bestimmte Aktion vorstellen, die in der Kamera überwacht wird. Später lassen sich natürlich auch mehrere Szenarien kombinieren. Für unser Beispiel wählen wir `Line crossing` und dann `Human`, weil wir überwachen wollen, wie viele Personen eine gedachte Linie im Kamerabild überqueren.

![Szenarioauswahl in AXIS Object Analytics mit rot markierter Kachel Line crossing, deren Ereignisse später Peakboard zählt](/assets/2026-05-18/axis-q3556-line-crossing-scenario-selection.png)

Im letzten Schritt konfigurieren wir die eigentliche Linie und die Überquerungsrichtung, die überwacht wird. Wir können die Linie im Kamerabild frei verschieben und anpassen und sie zum Schluss speichern.

![Szenario Line Crossing der Axis mit gelber Linie, roten Richtungspfeilen und aktivem Humans im Kamerabild, für Peakboard](/assets/2026-05-18/axis-q3556-line-crossing-direction-configuration.png)

Sobald das Szenario aktiv ist, erzeugt es ein Event. Das Event allein führt aber noch nicht zu einer MQTT-Nachricht. Deshalb müssen wir beides miteinander verknüpfen, indem wir im entsprechenden Bereich des Konfigurationsportals eine Regel anlegen. Beim Anlegen einer neuen Regel müssen wir eine Bedingung angeben. Zu den verfügbaren Bedingungen gehören auch die Object-Analytics-Szenarien, die wir vorhin angelegt haben.

![Events-Seite der Axis Q3556 mit Regel LineCross: Line Crossing löst Send MQTT publish message aus, die Peakboard empfängt](/assets/2026-05-18/axis-q3556-event-rule-mqtt-publish.png)

## Die Peakboard-Anwendung bauen

Die Peakboard-Anwendung zu bauen ist unkompliziert. Die Datenquelle ist ein ganz normaler MQTT-Server mit einer Subscription auf das Topic, das wir in der Regel festgelegt haben.

![MQTT-Datenquelle im Peakboard Designer, konfiguriert für das Linienüberquerungs-Topic der Axis-Kamera](/assets/2026-05-18/peakboard-mqtt-data-source-axis-camera.png)

Mehr ist nicht nötig, um das Event zu abonnieren und die nachgelagerten Prozesse aufzubauen, z.B. im Refreshed-Skript der Datenquelle. In unserem Fall erhöhen wir einfach einen Zähler, wenn die MQTT-Nachricht eintrifft, weil jemand die Linie überquert hat.

![Peakboard-Skripteditor für das Refresh-Event von Axis_Cam mit Block change number variable Counter by 1 pro Überquerung](/assets/2026-05-18/peakboard-script-increment-counter-on-line-crossing.png)

Für den Kamerastream verwenden wir einfach ein Video-Control. Der RTSP-Stream wird unter der Adresse `rtsp://<UserName>:<Password>@192.168.20.173:554/axis-media/media.amp` bereitgestellt.

![Video-Control im Peakboard Designer vom Typ Stream mit RTSP-URL zur Axis Q3556 neben dem Zähler People crossed the line](/assets/2026-05-18/peakboard-rtsp-video-stream-axis-q3556.png)

## Ergebnis

Wie wir gesehen haben, sind die Schritte, um eine Axis-Kamera in eine Peakboard-Anwendung zu integrieren, ziemlich unkompliziert - sowohl für den Stream als auch für die eigentlichen Object-Analytics-Events. Dieses Grundprinzip gilt auch dann noch, wenn es deutlich komplizierter wird: mit mehr Kameras, mehr Logik, mehr Events und sogar eigens trainierten Objekten oder welchen zusätzlichen Aufgaben auch immer die Zukunft bringen wird.

![AXIS Object Analytics mit Linienüberquerung Scenario 2 im Bild der Axis Q3556, eine Person quert, gezählt in Peakboard](/assets/2026-05-18/AXIS.gif)