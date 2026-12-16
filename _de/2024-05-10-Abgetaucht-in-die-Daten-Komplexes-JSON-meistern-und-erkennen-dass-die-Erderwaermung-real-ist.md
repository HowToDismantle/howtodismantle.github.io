---
title: "Komplexes JSON in Peakboard verarbeiten"
description: "Komplexes JSON in Peakboard: Wir laden Klimadaten aus Jahrzehnten vom Climate Reanalyzer, machen das verschachtelte JSON flach und zeigen den Trend im Diagramm."
date: 2024-05-10 00:00:00 +0200
en_url: /data-integration/complex-json/
tags: api basics
image: /assets/2024-05-10/title.png
read_more_links:
  - name: Das JSON-Biest zähmen - JPath in Peakboard-Skripten verwenden
    url: /de/entwicklung/lua/jpath/
  - name: Climate Reanalyzer (Englisch)
    url: https://climatereanalyzer.org
downloads:
  - name: ClimateTemperatureChart.pbmx
    url: /assets/2024-05-10/ClimateTemperatureChart.pbmx
redirect_from:
  - /de/Abgetaucht-in-die-Daten-Komplexes-JSON-meistern-und-erkennen-dass-die-Erderwaermung-real-ist.html
permalink: /de/datenintegration/komplexes-json/
---
Tief verschachteltes JSON, das zuerst kaum beherrschbar wirkt, verarbeitet Peakboard, indem es als JSON-Datenquelle geladen und die verschachtelten Arrays Schritt für Schritt in Zeilen aufgelöst werden. In diesem Artikel nutzen wir tägliche Oberflächentemperaturen seit 1940 vom Climate Reanalyzer, machen aus dem JSON eine Tabelle und zeigen im Diagramm, wie deutlich sich das Klima erwärmt. Weitere Artikel liegen in unserem Ordner [Datenintegration](/de/datenintegration/).

Klimawandel und Erderwärmung sind real, und wer sich in die Zahlen und Fakten vertieft, ist oft erschrocken, wie klar und eindeutig das Bild ist. Genau darum geht es im heutigen Artikel. Nebenbei lernen wir einen schönen Ansatz kennen, um JSON-Daten zu verarbeiten, die auf den ersten Blick fast unbeherrschbar wirken.

Die Daten, die wir verwenden, stammen von einer Website namens [Climate Reanalyzer](https://climatereanalyzer.org/), die von der University of Maine betrieben wird. Sie stellt rohe Wetterdaten - insbesondere historische Klimadaten - öffentlich zur Verfügung. [Hier](https://climatereanalyzer.org/clim/t2_daily/?dm_id=world) gibt es Informationen zur täglichen Oberflächentemperatur auf der Nordhalbkugel seit 1940.

## Die Daten

Die eigentlichen Daten, die wir brauchen, liegen unter dieser URL:

{% highlight url %}
https://climatereanalyzer.org/clim/t2_daily/json/era5_world_t2_day.json
{% endhighlight %}

Die Daten sind ein JSON-Array, in dem jedes Objekt die Temperaturdaten für ein bestimmtes Jahr oder einen Zeitraum aus mehreren Jahren enthält. Jedes Objekt hat die folgenden Felder:

* `data_source`: die Quelle der Temperaturdaten.
* `name`: das Jahr bzw. die Jahre, auf die sich die Temperaturdaten beziehen. Manche Objekte enthalten die durchschnittlichen Wetterdaten über mehrere Jahre. In diesem Fall sieht `name` etwa so aus: `1979-2000 avg`.
* `data`: ein Array mit der Temperatur für jeden Tag. Der Index des Elements entspricht dem Tag im Jahr. Das nullte Element ist also die Temperatur des ersten Tages im Jahr (1. Januar), und das 364. Element ist die Temperatur des letzten Tages im Jahr (31. Dezember) - sofern es kein Schaltjahr ist.

So sieht das erste Element des Arrays aus. Dieses Objekt enthält die Temperaturdaten für 1940 (der Screenshot zeigt nur die ersten Tage bis Tag vier).

![Climate-Reanalyzer-JSON für Peakboard, das erste Array-Objekt enthält data_source ERA5, name 1940 und tägliche Datenwerte](/assets/2024-05-10/011.png)


Und hier die Rohdaten:

![Rohes Climate-Reanalyzer-JSON für Peakboard mit einem Objekt pro Jahr ab 1940 und Arrays täglicher Oberflächentemperaturen](/assets/2024-05-10/010.png)

Erwähnenswert ist, dass das `data`-Array für das aktuelle Jahr (2024) trotzdem 365 Einträge hat; die Tage, die noch in der Zukunft liegen, sind jedoch `null`:

![Climate-Reanalyzer-JSON-Objekt für das Jahr 2024 in Peakboard mit Tagestemperaturen, gefolgt von null für zukünftige Tage](/assets/2024-05-10/020.png)

Hier ein Objekt, das die durchschnittlichen Wetterdaten zwischen 1990 und 2020 enthält:

![Climate-Reanalyzer-JSON für Peakboard mit markiertem Objekt 1991-2020 avg, das die mittleren Tagestemperaturen enthält](/assets/2024-05-10/030.png)

## Die Datenquelle bauen

Jetzt wechseln wir in Peakboard und bauen eine JSON-Datenquelle, die die Wetterdaten von Climate Reanalyzer abholt.

Um das Jahr auszuwählen, setzen wir den Pfad so, dass er auf das gewünschte Element im Array zeigt. Diese erste Datenquelle stellen wir auf 2024 ein.

Weil jedes Jahr ein Array-Eintrag ist und die Daten 1940 mit Index 0 beginnen, liegt das Jahr 2024 bei Index 84. Wir setzen den Pfad also auf das Feld `data` des Objekts mit Index 84.

Über den Button mit den drei Punkten zeigt der Peakboard Designer außerdem eine hierarchische Gliederung der Daten an. Das hilft, denn manchmal ist es gar nicht so einfach, den richtigen Pfad zu finden.

Die eigentliche Ausgabe ist das Temperatur-Array.

![Peakboard-JSON-Datenquelle MyClimate2024 liest era5_world_t2_day.json mit dem Datenpfad von Index 84 und Temperaturvorschau](/assets/2024-05-10/040.png)

Um die Daten in einem Diagramm zu verwenden, müssen wir sie mit einem Dataflow etwas aufhübschen.

Zuerst geben wir der unbekannten Spalte einen besseren Namen: `Temperature`.

Als Nächstes fügen wir eine Spalte für das eigentliche Datum hinzu. Hinter der Spaltenerzeugung steckt ein kleines Lua-Skript. Um das Datum zu berechnen, nimmt es den `1. Januar 2023` und addiert den Index der Zeile. Zurückgegeben werden nur Tag und Monat. Das Jahr ergibt sich ja bereits aus der Datenquelle selbst.

![Peakboard-Dataflow Temperature2024 mit Dialog Add column für Date, ein Lua-Skript addiert den Zeilenindex zum 1. Januar 2023](/assets/2024-05-10/050.png)

Danach wandeln wir den Datentyp der Temperatur in eine Zahl um.

![Peakboard-Dataflow-Dialog Change column data type wandelt die Spalte Temperature von String in Number mit Standardwert 0 um](/assets/2024-05-10/060.png)

Außerdem filtern wir die `0`-Werte heraus. Die brauchen wir nicht mehr.

![Peakboard-Dataflow-Schritt Filter mit erweitertem Filter, der nur Zeilen mit einem Temperature-Wert größer als 0 behält](/assets/2024-05-10/070.png)

## Das Diagramm bauen

Wir legen drei Datenquellen an:

* Eine für den Durchschnitt der Jahre 1990-2020.
* Eine für 2023.
* Eine für 2024.

Die Dataflows sind immer gleich. Das Einzige, was sich ändert, ist der Pfad der JSON-Datenquelle.

Zur Visualisierung verwenden wir ein Liniendiagramm mit drei Datenreihen. Jede davon zeigt auf eine andere Datenquelle. Wenn die Daten gut vorbereitet sind, ist das Binden des Diagramms an die Daten ganz einfach.

![Peakboard-Dataflow Temperature2024 mit Dialog Add column für Date, ein Lua-Skript addiert den Zeilenindex zum 1. Januar 2023](/assets/2024-05-10/050.png)

## Ergebnis und Fazit

Der folgende Screenshot zeigt das Ergebnis unseres Projekts. Zwei Punkte haben wir gelernt:

1. Auch wenn das ursprüngliche JSON unübersichtlich aussieht, lassen sich die Daten leicht in eine Form bringen, mit der man gut arbeiten kann. Auch wenn es verlockend ist, die Rohdaten direkt an ein Diagramm zu binden, ist es wichtig, sie vorher aufzuräumen: den Spalten ordentliche Namen geben, die Werte in passende Datentypen umwandeln und so weiter. Diese Arbeit zahlt sich am Ende aus.
2. Klimawandel und Erderwärmung sind real. Die PBMX steht zum Download bereit, und es lohnt sich, selbst mit den Daten zu experimentieren. Die Art, wie sich die Oberflächentemperatur verändert, ist so offensichtlich und eindeutig, dass es eigentlich keine Diskussionen geben dürfte. [Climate Reanalyzer](https://climatereanalyzer.org/) bietet noch viele weitere Daten zum Ausprobieren.

![Peakboard-Liniendiagramm Daily Average Temperature vergleicht das Mittel 1991-2020 mit 2023 und 2024, beide deutlich höher](/assets/2024-05-10/result.png)
