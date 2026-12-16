---
title: "Stromverbrauch mit dem Shelly Plug messen und auswerten"
description: "Wir messen den Stromverbrauch eines Kühlschranks alle fünf Sekunden mit einem Shelly Plug, speichern die Werte auf der Peakboard Box und zeigen den Verlauf an."
date: 2023-08-02 12:00:00 +0200
en_url: /hardware/shelly/power-consumption/
tags: hardware
image: /assets/2023-08-02/title.png
read_more_links:
  - name: Spaß mit dem Shelly Plug S - Strom ein- und ausschalten
    url: /de/hardware/shelly/plug-s/
  - name: Shelly Plug S bei Amazon
    url: https://www.amazon.de/dp/B093PW6JK6?psc=1&ref=ppx_yo2ov_dt_b_product_details
  - name: API-Dokumentation des Shelly Plug S (Englisch)
    url: https://shelly-api-docs.shelly.cloud/gen1/#shelly-button1-overview
downloads:
  - name: FridgePowerConsumptionMonitor.pbmx
    url: /assets/2023-08-02/FridgePowerConsumptionMonitor.pbmx
redirect_from:
  - /de/Dem-Kuehlschrank-den-Puls-fuehlen-Best-Practice-fuer-den-Umgang-mit-kontinuierlichen-Sensordaten.html
permalink: /de/hardware/shelly/stromverbrauch/
---
Um den Stromverbrauch fortlaufend zu messen, fragt eine Peakboard-Anwendung alle fünf Sekunden die Status-API eines Shelly Plug ab und hängt jeden Wert mit Zeitstempel an eine Tabellenvariable an, die auf der Peakboard Box gespeichert wird. In diesem Artikel zeichnen wir so die Leistungskurve eines Kühlschranks auf und zeigen sie in einem Diagramm, ein bewährtes Muster für alle fortlaufenden Sensordaten.

Schon an einem gewöhnlichen Kühlschrank lässt sich gut nachvollziehen, wie viel Strom alltägliche Haushaltsgeräte verbrauchen. Heute sehen wir uns an, wie wir den Stromverbrauch eines Kühlschranks mit Peakboard messen und visualisieren.

Für die Messung verwenden wir denselben Shelly-Zwischenstecker, den wir vor ein paar Monaten vorgestellt haben. Es lohnt sich, [diesen Artikel](/de/hardware/shelly/plug-s/) vorher gelesen und verstanden zu haben, denn für das, was wir heute machen, sind einige Grundkenntnisse über Shelly und seine API nötig.

## Die Datenstruktur vorbereiten und befüllen

In Peakboard ist die Datenquelle ein JSON-Aufruf an die Status-API des Shelly, der alle 5 Sekunden ausgeführt wird. Details dazu stehen im oben erwähnten älteren Artikel. Das _Reload Interval_ setzen wir auf 5 Sekunden.

![Peakboard-JSON-Datenquelle MyPlug lädt alle 5 Sekunden periodisch /status vom Shelly-Zwischenstecker unter 192.168.0.88](/assets/2023-08-02/005.png)

Für die Visualisierung speichern wir die Daten in einer lokalen Tabelle. Genauer gesagt verwenden wir eine tabellenartige Variable.

Die Tabelle hat nur zwei Spalten: _TS (String)_ ist der Zeitstempel und _Power (Number)_ der aktuelle Leistungswert. Außerdem setzen wir den Haken bei _Store variable value on the Peakboard box_. So sind die bisherigen Daten nach einem Neustart der Box immer noch da und gehen nicht verloren.

![Peakboard-Listenvariable LatestData mit Spalten TS (String) und Power (Number), Wert wird auf der Peakboard Box gesichert](/assets/2023-08-02/010.png)

Als Nächstes fügen wir eine normale Zeitquelle hinzu. So steht uns die aktuelle Uhrzeit zur Verfügung, wenn wir später einen Datenpunkt verarbeiten.

![Peakboard-Dialog Edit time data für die Datenquelle MyTime mit Format yyyyMMddHHmmss und Zeitzone UTC+01:00 Berlin](/assets/2023-08-02/020.png)

Jetzt kommt der wichtigste Teil: das _Refreshed_-Skript unserer JSON-Datenquelle. Es besteht aus zwei Hauptschritten:

1. Den neuesten Datenpunkt in unsere lokale Tabelle einfügen. Dafür verwenden wir das Element _power_ aus der JSON-Ausgabe sowie den Zeitstempel der Zeitquelle.
2. Die Anzahl der Elemente in der Tabelle prüfen. Sind es mehr als 1000, wird das erste (also älteste) Element gelöscht.

![Peakboard-Skript Refreshed von MyPlug fügt Leistung und Zeitstempel zu LatestData hinzu und löscht ab 1000 Einträgen Zeile 0](/assets/2023-08-02/030.png)

Mit diesem Muster enthält die lokale Tabelle immer die letzten 1000 Datenpunkte. Bei einer Aktualisierungsrate von 5 Sekunden hält die Tabelle 1000 x 5 = 5000 Sekunden, also rund 1,5 Stunden an Daten. Wir können also visualisieren, was in den letzten 1,5 Stunden passiert ist.

## Die Daten visualisieren

Zur Visualisierung verwenden wir ein normales Flächendiagramm. Den Stromverbrauch tragen wir auf der y-Achse ab. Auf der rechten Seite ergänzen wir eine kleine Tabelle mit den letzten 20 Datenpunkten und eine Kachel mit dem aktuellen Wert. Weitere Details finden sich in der [pbmx](/assets/2023-08-02/FridgePowerConsumptionMonitor.pbmx), die zum Download bereitsteht.

![Peakboard-Designer-Bildschirm Fridge Heartbeat mit Spline-Flächendiagramm, Leistungskachel und Tabelle an ResortLatestData](/assets/2023-08-02/040.png)

## Das Ergebnis

Hier sehen wir, wie unser Dashboard mit einem typischen zweitürigen LG-Kühlschrank aussieht. Deutlich zu erkennen sind die Kühlphasen (mit hohem Stromverbrauch) und die Phasen, in denen der Kühlschrank ruht (mit niedrigem Stromverbrauch).

Außerdem sehen wir, dass der Stromverbrauch innerhalb einer Kühlphase schwankt, was vermutlich mit den internen Abläufen des Kühlschranks zusammenhängt. Zu Beginn wird mehr Strom gebraucht, um den Kompressor in einen effizienten Arbeitszustand zu bringen.

Am Ende der Kühlphasen steigt der Stromverbrauch zudem für ein paar Sekunden in einer nadelartigen Spitze an, bevor er in den Ruhezustand abfällt. Kann das jemand erklären?

![Peakboard-Dashboard Fridge Heartbeat mit Flächendiagramm der Kühlzyklen eines Kühlschranks bis 128 W und Verlaufstabelle](/assets/2023-08-02/050.png)
