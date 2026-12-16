---
title: "Sensordaten in Listen von Peakboard Hub Online speichern"
description: "Listen in Peakboard Hub speichern Sensordaten zentral. Wir schreiben Messwerte einer Klimaanlage in eine Hub-Liste, lesen sie und werten sie mit SQL aus."
date: 2023-09-20 01:00:00 +0200
en_url: /peakboard-hub/hub-lists/sensor-data/
tags: peakboardhub hardware
image: /assets/2023-09-20/title.png
read_more_links:
  - name: Peakboard Hub Online - Eine Einführung für absolute Einsteiger
    url: /de/peakboard-hub/peakboard-hub-online/
  - name: OPC-UA-Grundlagen - Erste Schritte mit einem öffentlichen OPC-UA-Server
    url: /de/opc-ua/opc-ua-testserver/
downloads:
  - name: AirConditionerList.pbmx
    url: /assets/2023-09-20/AirConditionerList.pbmx
redirect_from:
  - /de/Peakboard-Hub-Online-Sensordaten-in-Listen-speichern.html
permalink: /de/peakboard-hub/hub-listen/sensordaten/
---
Eine Liste in Peakboard Hub Online ist eine Tabelle auf dem Hub, in die Peakboard-Anwendungen schreiben und aus der sie lesen, und damit ein einfacher zentraler Speicher für Sensordaten. In diesem Artikel schreiben wir die Messwerte einer Klimaanlage per Skript in eine Hub-Liste, lesen sie in Tabellen zurück und werten sie mit SQL aus. Weitere Artikel liegen in unserem Ordner [Hub-Listen](/de/peakboard-hub/hub-listen/).

In diesem Artikel sehen wir uns an, wie wir Listen in Peakboard Hub Online (PBHO) nutzen. Wir schreiben Daten in eine Liste, lesen Daten aus einer Liste und aggregieren Daten aus einer Liste. Als Daten verwenden wir Sensordaten einer Klimaanlage.

Hier ein Überblick über die einzelnen Schritte:

1. **Eine neue Liste in PBHO anlegen.**
2. **Eine Datenquelle für die Sensordaten der Klimaanlage anlegen.** Wie das geht, haben wir in einem [früheren Artikel](/de/opc-ua/opc-ua-testserver/) gezeigt.
3. **Eine Datenquelle für unsere PBHO-Liste anlegen.** Damit können wir in die Liste schreiben und aus ihr lesen.
4. **Ein Skript anlegen, das neue Sensordaten in unsere PBHO-Liste schreibt.** Jedes Mal, wenn neue Sensordaten eintreffen, wird dieses Skript ausgeführt und schreibt die neuen Daten in die Liste.
5. **Eine Datenquelle anlegen, die die Daten unserer PBHO-Liste per SQL-Abfrage aggregiert.** Mit einer SQL-Abfrage ermitteln wir die höchste, die niedrigste und die durchschnittliche Temperatur aus unserer Liste.
6. **Tabellen-Controls für alle drei Datenquellen hinzufügen, um das Ergebnis zu visualisieren.**

Die Grundlagen von PBHO erklärt [dieser Artikel](/de/peakboard-hub/peakboard-hub-online/).

Das [fertige Dashboard](/assets/2023-09-20/AirConditionerList.pbmx) steht auch zum Download bereit.

## Eine neue Liste in PBHO anlegen

In PBHO legen wir eine leere Liste namens `AirConditionerLogs` an. In diese Liste schreiben wir unsere Sensordaten.

Wir fügen drei Spalten hinzu, die den Daten entsprechen, die wir von der Klimaanlage bekommen:

* `Temperature` (Zahl): die Umgebungstemperatur.
* `IsCooling` (Boolean): ob die Klimaanlage gerade aktiv kühlt oder nicht.
* `Quality` (String): die Luftqualität.

![Dialog Create New Variable List im Peakboard Hub für AirConditionerLogs mit den Spalten Temperature, IsCooling, Quality](/assets/2023-09-20/020.png)


## Eine Datenquelle für die Sensordaten anlegen

Im Peakboard Designer fügen wir eine neue OPC-UA-Datenquelle für unsere Sensordaten hinzu. Wir nennen sie `AirConditionerData`.

Wir abonnieren diese drei Nodes:

* `Temperature`: die Umgebungstemperatur.
* `PowerConsumption`: die Leistungsaufnahme. Daraus leiten wir die Spalte `IsCooling` in unserer PBHO-Liste ab, indem wir prüfen, ob `PowerConsumpition` 0 ist.
* `Quality`: die Luftqualität.

Zum Schluss setzen wir die Abfragerate auf 5 Sekunden, um das Ganze etwas zu verlangsamen.

![Peakboard-Designer-Dialog Edit OPC UA data mit drei Klimaanlagen-Subscriptions und einem Publishing Interval von 5000 ms](/assets/2023-09-20/010.png)

## Eine Datenquelle für unsere PBHO-Liste anlegen

Im Peakboard Designer fügen wir eine neue PBHO-Listen-Datenquelle hinzu. Wir nennen sie `AirConditionerLogs`. Über diese Datenquelle liest unsere Peakboard Box aus der PBHO-Liste.

![Kontextmenü Data im Peakboard Designer mit geöffnetem Add data source, der Eintrag Peakboard Hub List ist markiert](/assets/2023-09-20/030.png)

So richten wir die Datenquelle ein:

1. Wir setzen den Reload-Status auf *On Startup*. Das regelmäßige Neuladen übernimmt später ein Skript.
2. Wir klicken auf *Load lists*, um alle in PBHO verfügbaren Listen zu laden.
3. Wir wählen `AirConditionerLogs` aus.
4. Wir sortieren die Datenquelle absteigend nach `ID`. So bekommen wir die neuesten Zeilen zuerst.
5. Wir setzen die maximale Anzahl abzurufender Zeilen auf 5, da wir im Tabellen-Control ohnehin nur 5 auf einmal anzeigen.
6. Wir klicken auf *Load data*, um eine Vorschau unserer Liste zu sehen.

![Peakboard-Dialog Add Peakboard Hub list für AirConditionerLogs mit Reload On Startup, Sortierung nach ID und 5 Max. rows](/assets/2023-09-20/040.png)


## Ein Skript anlegen, das in unsere PBHO-Liste schreibt

Wir haben jetzt sowohl für die Sensordaten als auch für die Liste eine Datenquelle. Nun können wir ein Skript anlegen, das die Sensordaten in unsere PBHO-Liste schreibt.

Zuerst legen wir ein neues Refreshed-Skript für `AirConditionerData` an. Dieses Skript wird automatisch jedes Mal ausgeführt, wenn `AirConditionerData` neue Daten vom OPC-UA-Server bekommt.

![Kontextmenü der OPC-UA-Datenquelle AirConditionerData im Peakboard Designer, der Eintrag Edit refreshed script ist markiert](/assets/2023-09-20/050.png)

Das ist das Skript, das wir erstellen:

![Peakboard-Blockskript fügt der Hub-Liste AirConditionerLogs eine Zeile mit IsCooling, Quality und Temperature hinzu](/assets/2023-09-20/060.png)

Jedes Mal, wenn neue Sensordaten eintreffen, fügt dieses Skript der PBHO-Liste eine neue Zeile hinzu. Die Spaltenwerte der neuen Zeile stammen aus den Spalten der neuen Sensordaten. `IsCooling` ermitteln wir dabei, indem wir `PowerConsumption` in einen Boolean umwandeln.

Am Ende lädt das Skript außerdem die PBHO-Listen-Datenquelle neu, damit das Tabellen-Control die Änderungen sieht.

Zusätzlich entfernen wir den Haken bei *Execute only if data changed*. Wir wollen nämlich alle Sensordaten aufzeichnen, unabhängig davon, ob sie sich gegenüber den letzten Sensordaten geändert haben.

![Peakboard-Skripteditor für das Refreshed-Skript von AirConditionerData, Execute only if data changed ist deaktiviert](/assets/2023-09-20/070.png)

Damit haben wir ein Dashboard, das die Sensordaten in die PBHO-Liste schreibt und diese Liste auch wieder ausliest. Bevor wir aber Controls zur Visualisierung hinzufügen, probieren wir noch etwas Datenaggregation aus.

{% comment %}
## Tabellen zur Visualisierung hinzufügen

Jetzt fügen wir zwei Tabellen-Controls hinzu: eines für `AirConditionerData` und eines für `AirConditionerLogs`.

Wir sehen, dass neue Daten beim Eintreffen in unsere Liste geschrieben werden und wir die aktualisierte Liste lesen.

![Animiertes Peakboard-Dashboard mit OPC-UA-Werten der Klimaanlage und neuen Zeilen in der Liste AirConditionerLogs](/assets/2023-09-20/080.gif)
{% endcomment %}

## SQL auf PBHO-Listen anwenden

### Das Problem

Angenommen, wir wollen die Daten unserer Liste aggregieren: Wir möchten die höchste, die niedrigste und die durchschnittliche Temperatur ermitteln. Wie geht das?

Ein möglicher Weg wäre:

1. Die Zeilenbegrenzung in `AirConditionerLogs` entfernen, damit der gesamte Datenbestand zur Verfügung steht.
2. Einen neuen Dataflow auf `AirConditionerLogs` anlegen, der die Aggregatfunktionen *Max*, *Min* und *Average* verwendet.

Diese Methode hat aber ein paar Nachteile. Erstens lädt sie die gesamte Liste auf unsere Peakboard Box herunter, und die Liste kann ziemlich groß werden. Zweitens muss unsere Peakboard Box die Berechnungen über die gesamte Liste ausführen, die, wie gesagt, ziemlich groß werden kann. Beides ist nicht ideal.


### Die Lösung

Zum Glück können wir die Datenaggregation PBHO überlassen und bekommen nur die Ergebnisse zurück. So muss unsere Peakboard Box selbst nichts berechnen und nur drei Zahlen (die Ergebnisse) herunterladen. So gehen wir vor.

Wir legen eine neue PBHO-Listen-Datenquelle namens `AirConditionerLogsAnalysis` an. Wie zuvor klicken wir auf *Load lists*. Diesmal klicken wir aber auf *Select with SQL* und geben die folgende SQL-Abfrage ein:

{% highlight sql %}
SELECT
  ROUND(AVG(Temperature), 2) AS AvgTemp,
  MAX(Temperature) AS MaxTemp,
  MIN(Temperature) AS MinTemp
FROM
  AirConditionerLogs
{% endhighlight %}

Der Tabellenname ist der Name unserer PBHO-Liste: `AirConditionerLogs`.

![Peakboard-Dialog Add Peakboard Hub list für AirConditionerLogsAnalysis, Load lists und Select with SQL sind markiert](/assets/2023-09-20/090.png)

In unserem Skript von vorhin müssen wir außerdem einen Block anhängen, der `AirConditionerLogsAnalysis` neu lädt.


## Tabellen-Controls hinzufügen

Nachdem wir einige Tabellen-Controls hinzugefügt haben, sieht das fertige Ergebnis so aus:

![Fertiges Peakboard-Dashboard mit OPC-UA-Daten, der Liste AirConditionerLogs und AvgTemp, MaxTemp, MinTemp per SQL](/assets/2023-09-20/100.png)
