---
title: Es ist Weihnachten - Zeit für einen Rückblick
date: 2025-12-21 01:00:00 +0200
en_url: /Its-Christmas-time-to-look-back.html
tags: basics
image: /assets/2025-12-21/title.png
image_header: /assets/2025-12-21/title_landscape.png
---
Liebe Leserinnen und Leser in aller Welt: 2025 ist fast vorbei! Zeit also, einen Schritt zurückzutreten und auf all die Artikel zu blicken, die wir dieses Jahr veröffentlicht haben. So viele Themen und so viele neue Ideen. Das war das beste Jahr für Peakboard (zumindest bisher)!

## Hub Flows betreten die Bühne

Hätte dieser Blog ein Maskottchen für 2025, wäre es wohl ein kleines Hub-Flow-Diagramm, auf eine Serviette gekritzelt. Das mächtige Feature Hub Flows ist Anfang des Jahres erschienen. Und hier im Blog haben wir eine ganze Serie darauf verwendet, Automatisierung im Hintergrund von der "coolen Idee" zu echten, produktionsreifen Mustern zu machen:
* Mit den Grundlagen der Hub Flows haben wir in [Hub Flows I](/de/Hub-Flows-I-Erste-Schritte-und-MQTT-Nachrichten-historisieren.html) begonnen.
* Danach sind wir in [Hub Flows II](/de/Hub-Flows-II-Nur-Gecachtes-ist-Wahres-Datenverteilung-fuer-SAP-Kapazitaetsdaten.html) direkt in die SAP-Welt eingetaucht.
* Von dort aus haben wir in [Hub Flows III](/de/Hub-Flows-III-Eine-SPS-sie-alle-zu-versorgen-Siemens-S7-Werte-mit-Peakboard-Flows-teilen-und-verteilen.html) gezeigt, wie eine einzige SPS eine ganze Fabrik versorgen kann.
* Als Nächstes haben wir uns in [Hub Flows IV](/de/Hub-Flows-IV-Peakboard-Flows-in-der-Produktion-Asynchrone-Verarbeitung-von-SAP-Rueckmeldungen.html) mit asynchronen Warteschlangen für SAP-Rückmeldungen beschäftigt.
* Und schließlich haben wir in [Hub Flows V](/de/Hub-Flows-V-Verdichten-Archivieren-Optimieren-Voraggregation-und-Archivierung-grosser-Transaktionsdatenmengen-mit-Hub-Flows.html) große Mengen an Telemetriedaten mit Voraggregation und Archivierung bewältigt.

Mit dieser Serie haben wir einen Werkzeugkasten aus robusten, wiederverwendbaren und produktionsreifen Hub-Flow-Mustern für echte Fabriken aufgebaut.

## Peakboard Hub API überall

Ein weiteres großes Thema in diesem Jahr war die Peakboard Hub API. Wir haben gezeigt, was möglich ist, wenn man den Hub als vollständig programmierbare Steuerungsebene begreift und nicht nur als Admin-Dashboard:
* In [Cracking the code - Teil II](/de/Cracking-the-code-Teil-II-Funktionen-per-Peakboard-Hub-API-aus-der-Ferne-aufrufen.html) haben wir über die Hub API Alarme von außerhalb des lokalen Netzwerks an Peakboard Boxen geschickt.
* Dann wurde es in [Sssschlängelnd durch APIs](/de/Sssschlaengelnd-durch-APIs-Python-entfesselt-fuer-den-Peakboard-Hub.html) richtig pythonisch: Dort haben wir den Hub in einen Spielplatz für Skripte, Tabellen und Ad-hoc-SQL über Listen verwandelt.
* In [Mit einer Azure Logic App über den Peakboard Hub auf Peakboard Boxen zugreifen](/de/Von-der-Cloud-in-die-Werkshalle-Mit-einer-Azure-Logic-App-ueber-den-Peakboard-Hub-auf-Peakboard-Boxen-zugreifen.html) haben wir die cloudbasierten Workflows von Microsoft mit Peakboard Boxen auf dem Shopfloor verbunden.
* In [Cracking the code - Teil III](/de/Cracking-the-code-Teil-III-Listen-mit-der-Peakboard-Hub-API-lesen-und-schreiben.html) haben wir erklärt, wie sich Hub-Listen wie eine schlanke Datenbank nutzen lassen.
* Und in [Peakboard-Hub-Listen in Power-BI-Dashboards sichtbar machen](/de/Kuckuck-Peakboard-Hub-Listen-in-Power-BI-Dashboards-sichtbar-machen.html) haben wir Daten aus Hub-Listen in BI-Dashboards geleitet - womit die Hub API zum zentralen Rückgrat zwischen Cloud-Diensten, Fabrik-Apps und Analytics wird.

## SAP: von der Inventur bis zur BTP

Natürlich ist kein Jahr komplett ohne ein paar SAP-Artikel! Dieses Jahr war allerdings etwas anders. Statt einzelne SAP-Konnektoren zu betrachten, haben wir uns darauf konzentriert, wie sich SAP ganz allgemein in einer hybriden, Hub-zentrierten Architektur gut benimmt:
* In [So gelingt die SAP-Inventur](/de/Weil-niemand-MI05-mag-So-gelingt-die-SAP-Inventur.html) haben wir eine papierbasierte Inventur durch einen MI05-Workflow ersetzt, bei dem eine Tablet-App direkt mit BAPIs spricht.
* In [SAP Integration Suite und Peakboard Hub](/de/Das-Eis-ist-gebrochen-Wie-SAP-Integration-Suite-und-Peakboard-Hub-beste-Freunde-wurden.html) haben wir gezeigt, wie SAP BTP und die Integration Suite in eine Zukunft passen, in der alles in der Cloud läuft und der Peakboard Hub einfach ein weiterer Teilnehmer in der Cloud-Landschaft ist.
* In [SAP Hana trifft Peakboard](/de/SAP-Hana-trifft-Peakboard-ODBC-Integration-Schritt-fuer-Schritt-meistern.html) haben wir gezeigt, wie man über ODBC direkt mit SAP Hana spricht.
* In [Mission RFC Possible](/de/Mission-RFC-Possible-Eigene-Funktionsbausteine-mit-Integration-Flows-ausfuehren.html) haben wir erklärt, wie sich klassische RFCs mit der Integration Suite in moderne HTTP-Endpunkte verpacken lassen.

## Hardware, Sensoren und eine Armee von Druckern

Auf der Hardware-Seite war 2025 das Jahr der *Dinge, die blinken, piepen oder Etiketten ausspucken*:
* In [Einstieg in den Etikettendruck](/de/Die-Kunst-des-Druckens-Einstieg-in-den-Etikettendruck-mit-dem-Seiko-SLP720RT.html) haben wir die Grundlagen des Etikettendrucks mit Peakboard erklärt.
* In [Bondrucker der Bixolon SRP-Q300-Serie meistern](/de/Die-Kunst-des-Druckens-Bondrucker-der-Bixolon-SRP-Q300-Serie-mit-erweiterten-ESCPOS-Befehlen-und-Tabellen-meistern.html) sind wir tief in ESC/POS eingetaucht, eine Befehlssprache für Etikettendrucker.
* In [Wie ZPL den Bixolon XD5-40 zum Etikettenzauberer macht](/de/Druckreif-verzaubert-Wie-ZPL-den-Bixolon-XD5-40-zum-Etikettenzauberer-macht.html) ging es dann voll und ganz um den Etikettendruck.
* In [Pick-by-Light-System mit Captron und Peakboard](/de/Licht-an-Schritt-fuer-Schritt-zum-Pick-by-Light-System-mit-Captron-und-Peakboard.html) haben wir Pick-by-Light-Systeme als Teil der Intralogistik erkundet.
* In [Ein smartes Dashboard für Temperatur und Luftfeuchtigkeit bauen](/de/Peakboard-trifft-Shelly-Ein-smartes-Dashboard-fuer-Temperatur-und-Luftfeuchtigkeit-bauen.html) haben wir uns die Shelly-Geräte noch einmal vorgenommen, mit einem ausgereifteren, produktionsreifen Dashboard.
* In [Die Peakboard Box als MQTT-Server](/de/Marke-Eigenbau-Die-Peakboard-Box-als-MQTT-Server.html) haben wir erklärt, wie eine Peakboard Box zur Zentrale für Sensoren und Gadgets wird.

## Office 365, Extensions und ein Sprung in 4.1-Größe

Das letzte große Thema dieses Jahres war *alles rund um die Box*. Also all das, was Peakboard zu einer vollständigen Plattform für die Digitalisierung der Fabrik macht und nicht nur zu einem einzelnen Werkzeug.

Wir haben eine ganze Reihe von Artikeln zu Office 365 veröffentlicht:
* In [Erste Schritte mit den neuen Office-365-Datenquellen](/de/Erste-Schritte-mit-den-neuen-Office-365-Datenquellen.html) haben wir Daten aus der Zusammenarbeit näher an den Shopfloor gebracht.
* In [SharePoint-Listen mit der Graph-Extension lesen und schreiben](/de/SharePoint-Listen-mit-der-Graph-Extension-lesen-und-schreiben.html) haben wir den Graph-Ansatz erweitert.
* In [SharePoint-Listen im Turbomodus](/de/SharePoint-Listen-im-Turbomodus-angetrieben-von-Peakboard.html) haben wir die Automatisierung von Listen noch weiter getrieben.
* In [Ein Continuous-Improvement-Board der nächsten Generation](/de/Mehr-Schwung-im-Arbeitsalltag-Ein-Continuous-Improvement-Board-der-naechsten-Generation-mit-Office-365-To-Do.html) haben wir eine stärker prozessgetriebene Perspektive eingenommen.

Außerdem gab es zwei Artikel speziell für Entwickler:
* In [Plug-in, Baby - Die Grundlagen](/de/Plug-in-Baby-Der-ultimative-Leitfaden-fuer-eigene-Peakboard-Extensions-Die-Grundlagen.html) haben wir eine Einführung gegeben, wie sich eigene Extensions für Peakboard erstellen lassen.
* In [Zeitreihendaten mit Peakboard schreiben und abfragen](/de/Influx-und-chillen-Zeitreihendaten-mit-Peakboard-schreiben-und-abfragen.html) haben wir ein sauberes, wiederverwendbares Muster für Zeitreihen-Workloads vorgestellt.

All das gipfelte im [Überblick über das Release von Peakboard 4.1](/de/Peakboard-4.1-ist-da-und-veraendert-alles.html), in dem wir alle neuen Features von Peakboard 4.1 durchgegangen sind. Dazu gehören BACnet, KI-Helfer, das neue Zeichenwerkzeug, verbessertes Debugging und intelligentere Hub-Interna.

Alles in allem hat dieses Thema 2025 zu dem Jahr gemacht, in dem Peakboard in die Breite genauso stark gewachsen ist wie in die Tiefe: breitere Integrationen, reichhaltigere Plattform-Features und ein deutlich mächtigerer Werkzeugkasten für alle, die damit bauen.

## Bis nächstes Jahr

Zum Abschluss noch ein kleines Gedicht:

*Die Boxen schlafen, kein Bildschirm mehr wacht,*  
*Dashboards träumen von festlicher Nacht.*  
*Kabel gerollt, die Flows sind bereit -*  
*Frohe Weihnachten und ein neues Jahr voller Helligkeit!*

Allen Leserinnen und Lesern da draußen schöne Feiertage - wir sehen uns im nächsten Jahr!

Alles Liebe, Michelle

![Bild](/assets/2025-12-21/title.png)


