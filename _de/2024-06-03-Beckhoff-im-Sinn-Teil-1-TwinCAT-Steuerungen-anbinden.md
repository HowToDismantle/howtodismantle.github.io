---
title: "Beckhoff TwinCAT mit Peakboard verbinden"
description: "Beckhoff TwinCAT 3 mit Peakboard verbinden: Wir richten die ADS-Route zwischen Peakboard und SPS ein und lesen die SPS-Variablen in eine Peakboard-Anwendung."
date: 2024-06-03 12:00:00 +0200
en_url: /hardware/twincat/connection/
tags: hardware twincat
image: /assets/2024-06-03/title.png
read_more_links:
  - name: YouTube-Videoserie zur Programmierung von TwinCAT 3 (Englisch)
    url: https://www.youtube.com/watch?v=WkNOm-hMH3k&list=PLimaF0nZKYHz3I3kFP4myaAYjmYk1SowO&ab_channel=JakobSagatowski
  - name: Beckhoff Information System (die Hilfeseite)
    url: https://infosys.beckhoff.com/
  - name: Beckhoff im Sinn - Teil 2 - Werte in TwinCAT-Steuerungen zurückschreiben
    url: /de/hardware/twincat/zurueckschreiben/
downloads:
  - name: TwincatFirstSteps.pbmx
    url: /assets/2024-06-03/TwincatFirstSteps.pbmx
redirect_from:
  - /de/Beckhoff-im-Sinn-Teil-1-TwinCAT-Steuerungen-anbinden.html
permalink: /de/hardware/twincat/anbindung/
---
Beckhoff TwinCAT 3 macht aus einem Industrie-PC eine SPS, und Peakboard liest ihre Variablen über das ADS-Protokoll von Beckhoff, sobald eine Route zwischen beiden Systemen eingerichtet ist. Im ersten Teil unserer [TwinCAT](/de/hardware/twincat/)-Reihe erklären wir die Grundlagen von TwinCAT, richten die Route ein und lesen SPS-Variablen in eine Peakboard-Anwendung.

TwinCAT von der deutschen Firma Beckhoff gehört zu den weltweit beliebtesten SPS-Plattformen. Dieser Artikel ist eine grundlegende Einführung, wie Beckhoff TwinCAT 3 mit Peakboard-Anwendungen verbunden wird. Außerdem sehen wir uns ein paar Grundlagen dazu an, wie TwinCAT im Hintergrund arbeitet.

## Installation und erste Schritte

Für diesen Artikel setzen wir voraus, dass eine TwinCAT-Instanz läuft und ein einfaches Programm darauf installiert ist. Das Programm muss einige Variablen haben, auf die von außen zugegriffen werden kann.

Wer ganz neu im Thema ist und diese Voraussetzungen noch nicht erfüllt, findet auf YouTube eine gute Videoserie namens [PLC programming using TwinCAT 3](https://www.youtube.com/watch?v=WkNOm-hMH3k&list=PLimaF0nZKYHz3I3kFP4myaAYjmYk1SowO&ab_channel=JakobSagatowski). Neben Programmiergrundlagen erklärt die Serie auch, wie eine TwinCAT-Instanz installiert und gestartet wird und wie man mit einer Entwicklungsumgebung einfache Programme darauf bringt.

Abgesehen von dieser Videoserie ist auch die [Beckhoff-Hilfeseite](https://infosys.beckhoff.com/) eine gute Anlaufstelle für alle Probleme, die unterwegs auftauchen können.

## Den Router für die Entwicklung konfigurieren

Nehmen wir an, die SPS-Instanz läuft auf einem entfernten Rechner, und die Entwicklungsumgebung (XAE Shell für TwinCAT und Peakboard Designer) läuft auf dem lokalen Computer. In diesem Szenario können wir den "Client" nicht einfach mit dem "Server" verbinden, wie wir es bei anderen Quellen tun würden. Stattdessen müssen wir zuerst eine Route konfigurieren.

Die Routen sowohl auf dem Entwicklungsrechner als auch auf dem SPS-Rechner erreichen wir über das Symbol im Infobereich der Taskleiste (siehe folgenden Screenshot). Handelt es sich beim SPS-Rechner um einen Linux-basierten Rechner oder ein physisches Beckhoff-Gerät, bringt dieser eine Weboberfläche mit, über die sich dasselbe erledigen lässt.

![TwinCAT-Taskleistenmenü mit Router und Edit Routes, um die ADS-Route zwischen Peakboard und der Steuerung einzurichten](/assets/2024-06-03/010.png)

Wir beginnen mit dem lokalen Entwicklungsrechner. Wenn wir eine Route hinzufügen und auf **Broadcast Search** klicken, sollte unsere entfernte SPS im Netzwerk gefunden werden. (Der Name der entfernten SPS beginnt mit "Desktop", es handelt sich aber tatsächlich um einen entfernten Rechner. Entschuldigung für die schlechte Namenswahl.)

Findet die Broadcast-Suche sie nicht, helfen wir nach, indem wir die IP-Adresse angeben. Wichtig ist, **Remote Route** auf **None / Server** zu setzen. Je nach SPS-Konfiguration müssen wir eventuell auch Benutzername und Passwort angeben. Haben wir eine TwinCAT-Instanz unter Windows eingerichtet, wie in der Videoserie erklärt, lassen wir alle Authentifizierungsfelder leer.

Außerdem notieren wir uns die angezeigte AMS ID, denn die brauchen wir später noch.

![TwinCAT-Dialog Add Route am Peakboard-Entwicklungsrechner findet SPS 192.168.132.254, Remote Route None / Server](/assets/2024-06-03/020.png)

Nachdem die Route hinzugefügt ist, sehen wir sie in der Liste. Falls sie nicht auftaucht, hilft ein Klick auf **Refresh Status**. Wie zu sehen ist, ist die Spalte **Connected** leer.

![TwinCAT Static Routes auf dem Peakboard-Entwicklungsrechner mit SPS-Route, AmsNetId 192.168.132.254.1.1, unverbunden](/assets/2024-06-03/021.png)

Jetzt wechseln wir auf die Seite der entfernten SPS und fügen dort eine Route hinzu, die auf unseren Entwicklungsrechner zeigt.

![TwinCAT-Dialog Add Route auf der SPS mit statischer Route zum Peakboard-Rechner 192.168.132.126, AmsNetId 172.27.20.124.1.1](/assets/2024-06-03/030.png)

Nachdem die zweite Route hinzugefügt ist, sollte der Routeneintrag auf beiden Seiten auf **Connected** springen. Das ist das Zeichen dafür, dass sich beide Rechner kennen und miteinander kommunizieren können. Die folgenden zwei Screenshots zeigen den Router, nachdem der Router auf beiden Rechnern hinzugefügt wurde:

![TwinCAT Static Routes auf der SPS zeigt die Route zum Peakboard-Entwicklungsrechner unter 192.168.132.126 als verbunden](/assets/2024-06-03/031.png)

![TwinCAT Static Routes auf dem Peakboard-Entwicklungsrechner zeigt die SPS-Route unter 192.168.132.254 nun als verbunden](/assets/2024-06-03/040.png)

## Das Programm auf der SPS

Für unser Beispiel verwenden wir ein sehr einfaches Programm, das auf der entfernten SPS läuft. Es hat zwei Variablen: einen einfachen Zähler und einen statischen String. Der Screenshot zeigt, wie das Programm im Debugging-Modus aussieht. Der Zähler ändert sich ständig, solange das Programm läuft.

![TwinCAT-XAE-Onlineansicht von HelloWorld MAIN mit iMyCounter, der in 12er-Schritten zählt, und sMyString für Peakboard](/assets/2024-06-03/050.gif)

## Die Peakboard-Datenquelle einrichten

Wir wechseln in den Peakboard Designer und legen eine Beckhoff-TwinCAT-3-Datenquelle an. Zwei wesentliche Angaben sind nötig:
* Die AMS ID der entfernten SPS, wie vorhin notiert.
* Der Port. Der Standardport ist 851. Läuft mehr als ein Programm auf der SPS, kommen das zweite und dritte Programm auf Port 852, 853 usw.

Mit diesen Angaben können wir die Module des Programms laden, auf das wir zugreifen. Die Variablen, die uns interessieren, stehen im Programm MAIN zur Verfügung. Ein Klick auf den Aktualisieren-Button listet die Variablen als Spalten der Ergebnismenge auf.

![Peakboard-TwinCAT-Datenquelle mit AMS NetID 192.168.132.254.1.1, ADS-Port 851, Programm MAIN sowie iMyCounter und sMyString](/assets/2024-06-03/060.png)

Und so sieht das Ergebnis aus, wenn wir die Ergebnismenge in einer einfachen Tabelle anzeigen:

![Peakboard-Tabelle mit dem Titel My Twincat remote PLC zeigt den hochzählenden iMyCounter 1128 und sMyString Hello? It's me!](/assets/2024-06-03/061.gif)

## Dynamischer lokaler Router

Bis hierhin war alles ziemlich einfach. Die Ziel-Instanz der Peakboard Runtime (eine physische Box oder eine BYOD-Instanz) hat aber vermutlich keinen Router wie der lokale Entwicklungsrechner. Die Anwendung, die wir bis jetzt gebaut haben, läuft also nicht auf einer Box.

Die Beckhoff-Datenquelle löst dieses Problem mit der Option, im laufenden Betrieb einen temporären Router aufzubauen, der den vorhin konfigurierten Router ersetzt.

Der folgende Screenshot zeigt, wie das funktioniert. Um den dynamischen Router zu nutzen, müssen wir zwei Dinge angeben:
* Die lokale AMS ID (sie muss mit der AMS ID übereinstimmen, die auf der SPS-Seite verwendet wird, um das Gegenstück zu diesem Router zu konfigurieren).
* Die IP-Adresse der entfernten SPS.

Peakboard startet dann den temporären Router, bevor die Verbindung aufgebaut wird.

![Peakboard-TwinCAT-Verbindung mit aktiviertem Router, lokaler AMS NetID 172.27.20.124.1.1 und Remote-IPv4 192.168.132.254](/assets/2024-06-03/070.png)

### Achtung!
Drei Dinge müssen wir erledigen, damit der temporäre Router funktioniert. Fehlt eines davon, funktioniert der Router nicht:
* Läuft auf dem lokalen Entwicklungsrechner noch ein statischer Router, fahren wir ihn herunter (indem wir die lokalen TwinCAT-Windows-Dienste beenden). Sonst laufen zwei Router gleichzeitig, und das ist nicht möglich.
* Damit die Verbindung auf einer Box läuft, muss der SPS-Router entsprechend konfiguriert werden und die IP-Adresse der Box zusammen mit der AMS ID kennen - *nicht nur* die IP-Adresse des Entwicklungsrechners.
* Die Ports 48899 (Discovery), 48898 (unverschlüsselt) und 8016 (verschlüsselt) sollten sowohl auf der SPS-Seite als auch auf der Seite der Peakboard Runtime offen sein. Über diese Ports kommunizieren die Router (statisch wie dynamisch) miteinander.

## Fazit

Beckhoff TwinCAT 3 ist im Zusammenhang mit Peakboard ein kniffliges Thema, weil die Arbeitsweise von Peakboard nicht perfekt zur Routen-Architektur von TwinCAT passt. Jeder Peakboard-Entwickler und -Designer muss genau verstehen, wie das funktioniert. Sonst kommt keine Verbindung zustande. Selbst wenn es auf dem Entwicklungsrechner funktioniert, heißt das nicht automatisch, dass es auch auf der Box funktioniert, wenn sie nicht richtig konfiguriert ist.
