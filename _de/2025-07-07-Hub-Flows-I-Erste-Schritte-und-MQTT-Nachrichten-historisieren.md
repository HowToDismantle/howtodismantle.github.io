---
title: "MQTT-Nachrichten mit Hub Flows historisieren (Hub Flows I)"
description: "Peakboard Hub Flows führen Logik auf dem Hub-Server statt auf einer Box aus. Wir erklären die Idee und bauen einen Flow, der MQTT-Daten in einer Liste ablegt."
date: 2025-07-07 00:00:00 +0000
en_url: /peakboard-hub/hub-flows/historize-mqtt-messages/
tags: hubflows
image: /assets/2025-07-07/title.png
image_header: /assets/2025-07-07/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um Hub Flows
    url: /de/peakboard-hub/hub-flows/
  - name: Hub Flows auf YouTube (Englisch)
    url: https://youtu.be/sFPEHCre3QE
downloads:
  - name: TemperatureFlow.pbfx
    url: /assets/2025-07-07/TemperatureFlow.pbfx
redirect_from:
  - /de/Hub-Flows-I-Erste-Schritte-und-MQTT-Nachrichten-historisieren.html
permalink: /de/peakboard-hub/hub-flows/mqtt-nachrichten-historisieren/
---
Peakboard Hub Flows sind Peakboard-Logik, die ohne Bildschirm auf dem Hub-Server läuft, sodass Aufgaben, die zentral und dauerhaft laufen sollen, keine Box mehr brauchen. Im ersten Teil unserer Reihe zu [Hub Flows](/de/peakboard-hub/hub-flows/) erklären wir die Idee, bauen einen Flow, der MQTT-Temperaturnachrichten in eine Hub-Liste schreibt, stellen ihn bereit und überwachen ihn.

Peakboard hat sich schon immer auf UI-zentrierte, lokale Anwendungen konzentriert - anders als Systeme wie Tulip oder Mendix. Bei Peakboard läuft die gesamte Verarbeitung auf einem lokalen Gerät (einer Box oder einer BYOD-Instanz), es braucht also weder einen zentralen Server noch eine Cloud, um die Anwendungen zu hosten. Das ist ein großer Vorteil gegenüber den Alternativen und einer der Hauptgründe, warum sich so viele Unternehmen und Entwickler für Peakboard entscheiden.

Es *gibt* aber durchaus Anwendungsfälle, in denen es sinnvoll ist, eine Anwendung auf einem zentralen Server laufen zu lassen. Deshalb hat das Peakboard-Entwicklungsteam vor Kurzem *Peakboard Hub Flows* eingeführt.

Dieser Artikel ist der erste einer Serie, die zeigt, wie Hub Flows eingesetzt werden. Er dient als Einstieg und erklärt alle Grundlagen, die man über Hub Flows wissen muss. Wir nutzen einen Hub Flow, um MQTT-Nachrichten in einer Hub-Liste zu historisieren.

Ein Überblick über die Themen dieser Serie:

1. [Erste Schritte und MQTT-Nachrichten historisieren](/de/peakboard-hub/hub-flows/mqtt-nachrichten-historisieren/)
2. [Nur Gecachtes ist Wahres - Datenverteilung für SAP-Kapazitätsdaten](/de/peakboard-hub/hub-flows/sap-kapazitaetsdaten/)
3. [Eine SPS, sie alle zu versorgen - Siemens-S7-Werte mit Peakboard Flows teilen und verteilen](/de/peakboard-hub/hub-flows/siemens-s7-werte/)
4. [Peakboard Flows in der Produktion - Asynchrone Verarbeitung von SAP-Rückmeldungen](/de/peakboard-hub/hub-flows/sap-rueckmeldungen/)
5. [Verdichten, Archivieren, Optimieren - Voraggregation und Archivierung großer Transaktionsdatenmengen mit Hub Flows](/de/peakboard-hub/hub-flows/transaktionsdaten-archivieren/)

## Die Idee hinter Hub Flows

Gebaut wird ein Hub Flow im Peakboard Designer. Gehostet und ausgeführt wird er im Peakboard Hub. Bevor wir einen Hub Flow bauen können, muss der Peakboard Designer also mit einer Peakboard-Hub-Instanz verbunden sein.

Ab Version 4 des Peakboard Designers gibt es einen neuen Projekttyp, das *Flow-Projekt*:

![Startbildschirm des Peakboard Designers mit den Schaltflächen New design project, New Flow project und Open file](/assets/2025-07-07/005.png)

Ein Flow-Projekt hat keine Screens, denn Hub Flows haben keine Benutzeroberfläche. Trotzdem haben Flow-Projekte viel mit normalen Designer-Projekten gemeinsam:
* Flow-Projekte nutzen Datenquellen und Dataflows, um Daten aus angebundenen Systemen abzurufen und zu verarbeiten.
* Flow-Projekte nutzen Funktionen (entweder LUA-Code oder Building Blocks) für komplexe Anwendungslogik.
* Flow-Projekte nutzen Hub Flows, um Aktionen zu koordinieren und die Anwendung zu steuern. Anders als in normalen Designer-Projekten werden Datenquellen, Dataflows und Funktionen nie automatisch ausgeführt. Und es gibt keine automatischen Reload-Skripte. Um Aktionen auszulösen, braucht es also immer einen Hub Flow. Damit sind Hub Flows das einzige Werkzeug, mit dem festgelegt und koordiniert wird, was ein Flow-Projekt tut und unter welchen Bedingungen.

Als Letztes fehlt noch die Rolle der Hub-Listen. Hub-Listen lassen sich wie eine normale Tabelle nutzen, um Daten zu speichern und zu lesen. Innerhalb eines Flow-Projekts ist es besonders einfach, Daten in Hub-Listen abzulegen: Es gibt eine eingebaute Funktion, mit der sich Daten aus Datenquellen oder Dataflows in Hub-Listen speichern lassen. Diese sehen wir uns später in diesem Artikel an.

## Temperaturdaten mit Hub Flows historisieren

Als erstes Beispielprojekt bauen und deployen wir einen Hub Flow, der Temperaturdaten historisiert. Zum Start öffnen wir den Peakboard Designer und wählen *New Flow project*.

### Die Temperatur-Datenquelle

Zuerst legen wir eine MQTT-Datenquelle an, die einen Temperaturwert entgegennimmt. Die Temperaturwerte kommen von einem [Shelly-Sensor](/de/mqtt/shelly-mqtt/). Wie das funktioniert, haben wir in einem früheren Artikel beschrieben, deshalb gehen wir hier nicht ins Detail.

Wie zu sehen ist, abonniert unsere MQTT-Datenquelle einen einzelnen MQTT-Knoten, der die Temperatur liefert:

![Peakboard-Dialog Edit MQTT data für MyTemperature auf test.mosquitto.org mit Shelly-Temperatur-Topic, Tester zeigt 28.6](/assets/2025-07-07/010.png)

### Der Zeitstempel-Dataflow

Wir wollen unseren Temperaturwert mit einem Zeitstempel versehen. Dazu hängen wir einen Dataflow an unsere Datenquelle. Der Dataflow besteht aus zwei Schritten:
1. Eine Spalte mit dem aktuellen Zeitstempel hinzufügen.
2. Die Reihenfolge der Spalten ändern, sodass der Zeitstempel vor der Temperatur steht. Das sieht etwas schöner aus.

![Peakboard-Dataflow MyTemperatureWithTS fügt eine TS-Spalte aus DateTime im Format yyyy.MM.dd HH:mm:ss hinzu](/assets/2025-07-07/020.png)

### Den Hub Flow bauen

Zum Schluss bauen wir unseren Hub Flow:
1. Einen neuen Hub Flow anlegen.
2. Einen Trigger hinzufügen. Unser Hub Flow soll jedes Mal laufen, wenn der Shelly-Sensor eine neue MQTT-Nachricht sendet und unsere Datenquelle sie empfängt. Der Trigger ist also die Aktualisierung der Liste unserer Datenquelle.
3. Die Schritte für den Hub Flow hinzufügen:
    1. Unseren Zeitstempel-Dataflow laden. In Flow-Projekten werden Dataflows nicht automatisch ausgelöst. Deshalb müssen wir den Dataflow hier im Hub Flow selbst ausführen. Dieser Schritt liefert uns Temperatur und Zeitstempel.
    2. Die Ausgabe des Dataflows in einer Hub-Liste speichern. Mehr ist in diesem Schritt nicht zu tun, denn der Hub Flow legt die Hub-Liste anhand der Metadaten automatisch an und benennt sie.

![Peakboard-Hub-Flow UploadTemperature mit List-Trigger auf MyTemperature, Load-list-Schritt und Output-Schritt mit Append](/assets/2025-07-07/030.png)

## Den Hub Flow deployen und überwachen

Um unseren Hub Flow zu deployen und zu aktivieren, klicken wir auf den Button **Upload**:

![Peakboard-Designer-Dialog nach Klick auf Upload mit der Meldung Flow successfully deployed und orangem Fortschrittsbalken](/assets/2025-07-07/040.png)

Zur Überwachung öffnen wir das Peakboard-Hub-Portal. Dort klicken wir auf den Tab *Hub Flows* und wählen unseren Hub Flow aus. Wir sehen die Ergebnisse der letzten Ausführung und können außerdem die Logeinträge durchsehen. Die grünen Statussymbole bedeuten, dass unsere letzte eingehende MQTT-Nachricht erfolgreich verarbeitet wurde:

![Flows-Seite im Peakboard Hub für UploadTemperature mit den grünen Schritten List, LoadList und OutputToList und Logs](/assets/2025-07-07/050.png)

Um unsere Temperaturdaten anzusehen, klicken wir auf den Tab *Lists*. Dort sehen wir die automatisch erzeugte Liste mit allen Daten, die bisher hochgeladen wurden. Das zeigt: Mit Hub Flows müssen wir keine Listen von Hand anlegen, um unsere Daten zu speichern - das erledigt der Hub Flow automatisch für uns.

![Listenseite im Peakboard Hub mit der automatisch erstellten Flow-Liste MyTemperatureWithTS mit zwei Messwerten](/assets/2025-07-07/060.png)

## Ergebnis und Fazit

Damit haben wir unseren ersten Hub Flow durchgespielt und kennen alle grundlegenden Konzepte von Hub Flows. Wir können klassische Elemente wie Datenquellen und Dataflows verwenden und dann mit Hub Flows alles zusammenfügen und die Anwendungslogik abbilden. Zum Speichern der Daten nutzen wir eine eingebaute Funktion, die die Daten in eine Hub-Liste hochlädt.
