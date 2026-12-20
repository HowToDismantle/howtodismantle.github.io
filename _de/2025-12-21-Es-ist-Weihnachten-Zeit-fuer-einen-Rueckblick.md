---
title: "Jahresrückblick 2025"
description: "Unser Jahresrückblick 2025: Hub Flows von den ersten Schritten bis zu Produktionsmustern, die Peakboard Hub API, SAP bis BTP, Hardware und Peakboard 4.1."
date: 2025-12-21 01:00:00 +0200
en_url: /basics/year-in-review/2025/
tags: basics
image: /assets/2025-12-21/title.png
image_header: /assets/2025-12-21/title_landscape.png
redirect_from:
  - /de/Es-ist-Weihnachten-Zeit-fuer-einen-Rueckblick.html
permalink: /de/grundlagen/jahresrueckblick/2025/
---
2025 war das bisher beste Jahr für Peakboard, und in diesem Jahresrückblick schauen wir auf die Artikel in diesem Blog zurück: die Serie zu Hub Flows von den ersten Schritten bis zu produktionsreifen Mustern, die Peakboard Hub API, SAP von der Bestandsführung bis BTP, Hardware und Sensoren, Office 365, Extensions und den Sprung auf Peakboard 4.1. Der vorige Rückblick ist [2024](/de/grundlagen/jahresrueckblick/2024/), der folgende ist [2026](/de/grundlagen/jahresrueckblick/2026/).

Liebe Leserinnen und Leser in aller Welt: 2025 ist fast vorbei! Zeit also, einen Schritt zurückzutreten und auf all die Artikel zu blicken, die wir dieses Jahr veröffentlicht haben. So viele Themen und so viele neue Ideen. Das war das beste Jahr für Peakboard (zumindest bisher)!

## Hub Flows betreten die Bühne

Hätte dieser Blog ein Maskottchen für 2025, wäre es wohl ein kleines Hub-Flow-Diagramm, auf eine Serviette gekritzelt. Das mächtige Feature Hub Flows ist Anfang des Jahres erschienen. Und hier im Blog haben wir eine ganze Serie darauf verwendet, Automatisierung im Hintergrund von der "coolen Idee" zu echten, produktionsreifen Mustern zu machen:
* Mit den Grundlagen der Hub Flows haben wir in [Hub Flows I](/de/peakboard-hub/hub-flows/mqtt-nachrichten-historisieren/) begonnen.
* Danach sind wir in [Hub Flows II](/de/peakboard-hub/hub-flows/sap-kapazitaetsdaten/) direkt in die SAP-Welt eingetaucht.
* Von dort aus haben wir in [Hub Flows III](/de/peakboard-hub/hub-flows/siemens-s7-werte/) gezeigt, wie eine einzige SPS eine ganze Fabrik versorgen kann.
* Als Nächstes haben wir uns in [Hub Flows IV](/de/peakboard-hub/hub-flows/sap-rueckmeldungen/) mit asynchronen Warteschlangen für SAP-Rückmeldungen beschäftigt.
* Und schließlich haben wir in [Hub Flows V](/de/peakboard-hub/hub-flows/transaktionsdaten-archivieren/) große Mengen an Telemetriedaten mit Voraggregation und Archivierung bewältigt.

Mit dieser Serie haben wir einen Werkzeugkasten aus robusten, wiederverwendbaren und produktionsreifen Hub-Flow-Mustern für echte Fabriken aufgebaut.

## Peakboard Hub API überall

Ein weiteres großes Thema in diesem Jahr war die Peakboard Hub API. Wir haben gezeigt, was möglich ist, wenn man den Hub als vollständig programmierbare Steuerungsebene begreift und nicht nur als Admin-Dashboard:
* In [Cracking the code - Teil II](/de/peakboard-hub/hub-api/funktionen-aufrufen/) haben wir über die Hub API Alarme von außerhalb des lokalen Netzwerks an Peakboard Boxen geschickt.
* Dann wurde es in [Sssschlängelnd durch APIs](/de/peakboard-hub/hub-api/python/) richtig pythonisch: Dort haben wir den Hub in einen Spielplatz für Skripte, Tabellen und Ad-hoc-SQL über Listen verwandelt.
* In [Mit einer Azure Logic App über den Peakboard Hub auf Peakboard Boxen zugreifen](/de/peakboard-hub/hub-api/azure-logic-app/) haben wir die cloudbasierten Workflows von Microsoft mit Peakboard Boxen auf dem Shopfloor verbunden.
* In [Cracking the code - Teil III](/de/peakboard-hub/hub-api/listen/) haben wir erklärt, wie sich Hub-Listen wie eine schlanke Datenbank nutzen lassen.
* Und in [Peakboard-Hub-Listen in Power-BI-Dashboards sichtbar machen](/de/microsoft-365/power-bi/hub-listen/) haben wir Daten aus Hub-Listen in BI-Dashboards geleitet - womit die Hub API zum zentralen Rückgrat zwischen Cloud-Diensten, Fabrik-Apps und Analytics wird.

## SAP: von der Inventur bis zur BTP

Natürlich ist kein Jahr komplett ohne ein paar SAP-Artikel! Dieses Jahr war allerdings etwas anders. Statt einzelne SAP-Konnektoren zu betrachten, haben wir uns darauf konzentriert, wie sich SAP ganz allgemein in einer hybriden, Hub-zentrierten Architektur gut benimmt:
* In [So gelingt die SAP-Inventur](/de/sap/mi05/) haben wir eine papierbasierte Inventur durch einen MI05-Workflow ersetzt, bei dem eine Tablet-App direkt mit BAPIs spricht.
* In [SAP Integration Suite und Peakboard Hub](/de/sap/sap-integration-suite/) haben wir gezeigt, wie SAP BTP und die Integration Suite in eine Zukunft passen, in der alles in der Cloud läuft und der Peakboard Hub einfach ein weiterer Teilnehmer in der Cloud-Landschaft ist.
* In [SAP Hana trifft Peakboard](/de/sap/sap-hana-odbc/) haben wir gezeigt, wie man über ODBC direkt mit SAP Hana spricht.
* In [Mission RFC Possible](/de/sap/eigene-funktionsbausteine/) haben wir erklärt, wie sich klassische RFCs mit der Integration Suite in moderne HTTP-Endpunkte verpacken lassen.

## Hardware, Sensoren und eine Armee von Druckern

Auf der Hardware-Seite war 2025 das Jahr der *Dinge, die blinken, piepen oder Etiketten ausspucken*:
* In [Einstieg in den Etikettendruck](/de/hardware/drucker/seiko-slp720rt/) haben wir die Grundlagen des Etikettendrucks mit Peakboard erklärt.
* In [Bondrucker der Bixolon SRP-Q300-Serie meistern](/de/hardware/drucker/bixolon-srp-q300-esc-pos/) sind wir tief in ESC/POS eingetaucht, eine Befehlssprache für Etikettendrucker.
* In [Wie ZPL den Bixolon XD5-40 zum Etikettenzauberer macht](/de/hardware/drucker/bixolon-xd5-40-zpl/) ging es dann voll und ganz um den Etikettendruck.
* In [Pick-by-Light-System mit Captron und Peakboard](/de/hardware/pick-by-light/) haben wir Pick-by-Light-Systeme als Teil der Intralogistik erkundet.
* In [Ein smartes Dashboard für Temperatur und Luftfeuchtigkeit bauen](/de/mqtt/shelly-mqtt/) haben wir uns die Shelly-Geräte noch einmal vorgenommen, mit einem ausgereifteren, produktionsreifen Dashboard.
* In [Die Peakboard Box als MQTT-Server](/de/mqtt/mqtt-broker/) haben wir erklärt, wie eine Peakboard Box zur Zentrale für Sensoren und Gadgets wird.

## Office 365, Extensions und ein Sprung in 4.1-Größe

Das letzte große Thema dieses Jahres war *alles rund um die Box*. Also all das, was Peakboard zu einer vollständigen Plattform für die Digitalisierung der Fabrik macht und nicht nur zu einem einzelnen Werkzeug.

Wir haben eine ganze Reihe von Artikeln zu Office 365 veröffentlicht:
* In [Erste Schritte mit den neuen Office-365-Datenquellen](/de/microsoft-365/office-365-datenquellen/) haben wir Daten aus der Zusammenarbeit näher an den Shopfloor gebracht.
* In [SharePoint-Listen mit der Graph-Extension lesen und schreiben](/de/microsoft-365/sharepoint/listen-graph-extension/) haben wir den Graph-Ansatz erweitert.
* In [SharePoint-Listen im Turbomodus](/de/microsoft-365/sharepoint/listen-office-365-datenquelle/) haben wir die Automatisierung von Listen noch weiter getrieben.
* In [Ein Continuous-Improvement-Board der nächsten Generation](/de/microsoft-365/microsoft-to-do/) haben wir eine stärker prozessgetriebene Perspektive eingenommen.

Außerdem gab es zwei Artikel speziell für Entwickler:
* In [Plug-in, Baby - Die Grundlagen](/de/entwicklung/extensions/grundlagen/) haben wir eine Einführung gegeben, wie sich eigene Extensions für Peakboard erstellen lassen.
* In [Zeitreihendaten mit Peakboard schreiben und abfragen](/de/datenintegration/bi/influxdb-tutorial/) haben wir ein sauberes, wiederverwendbares Muster für Zeitreihen-Workloads vorgestellt.

All das gipfelte im [Überblick über das Release von Peakboard 4.1](/de/administration/releases/peakboard-4-1/), in dem wir alle neuen Features von Peakboard 4.1 durchgegangen sind. Dazu gehören BACnet, KI-Helfer, das neue Zeichenwerkzeug, verbessertes Debugging und intelligentere Hub-Interna.

Alles in allem hat dieses Thema 2025 zu dem Jahr gemacht, in dem Peakboard in die Breite genauso stark gewachsen ist wie in die Tiefe: breitere Integrationen, reichhaltigere Plattform-Features und ein deutlich mächtigerer Werkzeugkasten für alle, die damit bauen.

## Bis nächstes Jahr

Zum Abschluss noch ein kleines Gedicht:

*Die Boxen schlafen, kein Bildschirm mehr wacht,*  
*Dashboards träumen von festlicher Nacht.*  
*Kabel gerollt, die Flows sind bereit -*  
*Frohe Weihnachten und ein neues Jahr voller Helligkeit!*

Allen Leserinnen und Lesern da draußen schöne Feiertage - wir sehen uns im nächsten Jahr!

Alles Liebe, Michelle

![Lächelnde Frau im schwarzen Band-T-Shirt hält ein Peakboard-Schild vor einem beleuchteten Weihnachtsbaum, Rückblick 2025](/assets/2025-12-21/title.png)


