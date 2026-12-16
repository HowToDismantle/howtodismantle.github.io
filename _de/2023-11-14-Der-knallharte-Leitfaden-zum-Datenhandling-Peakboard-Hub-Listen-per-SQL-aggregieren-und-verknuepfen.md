---
title: "Peakboard-Hub-Listen mit SQL aggregieren und verknüpfen"
description: "Listen in Peakboard Hub verstehen SQL. Wir zählen und aggregieren Listendaten auf dem Hub und verknüpfen zwei Listen, sodass nur Ergebnisse übertragen werden."
date: 2023-11-14 12:00:00 +0200
en_url: /peakboard-hub/hub-lists/sql/
tags: sqlserver peakboardhub
image: /assets/2023-11-14/title.png
read_more_links:
  - name: SQL-Joins (Englisch)
    url: https://www.w3schools.com/sql/sql_join.asp
  - name: Die Funktionen Min und Max (Englisch)
    url: https://www.w3schools.com/sql/sql_min_max.asp
  - name: Peakboard Hub Online - Eine Einführung für absolute Einsteiger
    url: /de/peakboard-hub/peakboard-hub-online/
downloads:
  - name: HUBSQLHacks.pbmx
    url: /assets/2023-11-14/HUBSQLHacks.pbmx
redirect_from:
  - /de/Der-knallharte-Leitfaden-zum-Datenhandling-Peakboard-Hub-Listen-per-SQL-aggregieren-und-verknuepfen.html
permalink: /de/peakboard-hub/hub-listen/sql/
---
Listen in Peakboard Hub nehmen SQL-Anweisungen an, sodass Aggregationen wie Anzahl, Summe und Durchschnitt und Verknüpfungen zwischen Listen auf dem Hub laufen und nur das Ergebnis übers Netz geht. In diesem Artikel schreiben wir Aggregatfunktionen, verknüpfen zwei Hub-Listen und zeigen, wann das besser ist, als alle Zeilen zu laden und in einem Datenfluss zu verarbeiten. Weitere Artikel liegen in unserem Ordner [Hub-Listen](/de/peakboard-hub/hub-listen/).

In diesem Artikel sehen wir uns an, wie wir SQL-Anweisungen mit Aggregatfunktionen und Tabellen-Joins nutzen, um Daten aus Peakboard-Hub-Tabellen abzufragen.

Auch in anderen Artikeln haben wir uns bereits mit verschiedenen Themen rund um Peakboard-Hub-Listen beschäftigt (die Links dazu stehen am Ende dieser Seite).


## Warum Aggregation und Joins, wenn sich Daten auch mit Dataflows bearbeiten lassen?

Der naheliegendste Grund ist, den Netzwerkverkehr zu begrenzen. Angenommen, wir haben mehr als 10.000 Zeilen Sensordaten und wollen nur wissen, wie viele Zeilen es sind. Dann ergibt es keinen Sinn, alle 10.000 Zeilen herunterzuladen, nur um sie zu zählen. Stattdessen lassen wir den Peakboard Hub zählen und laden lediglich eine einzige Zeile herunter, die das Ergebnis enthält.

Bei Tabellen-Joins ist es dasselbe: Nehmen wir an, wir haben Aufträge und Auftragspositionen. Der Auftrag hat eine Datumsspalte, wir wollen aber die Positionen der Aufträge eines bestimmten Datums sehen. Natürlich könnten wir alle Aufträge und alle Positionen herunterladen, sie verknüpfen und alle Positionen verwerfen, die nicht zu Aufträgen am gewünschten Datum gehören. Oder wir lösen das Problem mit einem Tabellen-Join direkt an der Quelle und vermeiden so, zu viele Daten über das Netzwerk zu übertragen.

## Daten mit Aggregatfunktionen verdichten

Sehen wir uns an einem Beispiel an, wie wir Daten mit Aggregatfunktionen verdichten können.

Grundlage des Beispiels ist eine einfache Tabelle mit Sensordaten, genauer gesagt eine Liste von Temperaturwerten. Sie hat zwei Spalten:

* **TS** - Datum und Uhrzeit, zu der die Temperatur gemessen wurde
* **Temperature** - die eigentliche Temperatur

![Peakboard-Hub-Liste TemperatureData mit den Spalten TS und Temperature und Messwerten im Sechs-Sekunden-Takt](/assets/2023-11-14/010.png)

Nehmen wir an, uns interessieren nicht alle Daten. Wir wollen nur wissen (und später auf unserem Dashboard anzeigen), welche Höchst- und welche Tiefsttemperatur heute gemessen wurde. Dazu übergeben wir dem Hub diese SQL-Anweisung:

{% highlight sql %}
select 
min(temperature) as MinTemperature, 
max(temperature) as MaxTemperature
from temperaturedata
where cast(TS as date) = cast(getdate() as date)
{% endhighlight %}

Um in der Peakboard-Hub-List-Datenquelle direktes, reines SQL zu verwenden, aktivieren wir den SQL-Modus mit einem Klick auf den Button "Select with SQL":

![Peakboard-Dialog Edit data der Hub-Listen-Datenquelle TemperatureAggregation mit eingekreistem Select with SQL](/assets/2023-11-14/020.png)

Dann können wir die obige Anweisung eintragen und das Ergebnis auf der rechten Seite prüfen. Damit haben wir tausende Zeilen auf genau die zwei Zahlen verdichtet, die uns interessieren:

![Peakboard-Hub-Listen-Datenquelle im SQL-Modus mit Min- und Max-Abfrage auf temperaturedata und Vorschau mit 14.97 und 28.21](/assets/2023-11-14/030.png)

## Peakboard-Hub-Listen verknüpfen

Als Nächstes sehen wir uns an, wie wir zwei Peakboard-Hub-Listen per Join verknüpfen.

In diesem Beispiel gibt es eine sehr einfache relationale Beziehung zwischen zwei Tabellen:

* **"Products"** enthält die Produkte, die wir auf Lager haben. Sie hat eine Spalte für die Produktnummer und eine Spalte für die Menge dieses Produkts im Lager.

* **"ProductTexts"** enthält zu jeder Produktnummer eine kurze Produktbeschreibung in verschiedenen Sprachen (Englisch, Deutsch und Chinesisch).

Das ist die Tabelle "Products":

![Peakboard-Hub-Liste Products mit den Spalten Quantity und ProductNo und drei Zeilen für die Produkte P01, P02, P03](/assets/2023-11-14/040.png)

Und das ist die Tabelle "ProductTexts":

![Peakboard-Hub-Liste ProductTexts mit ProductNo, Language und ProductText sowie EN-, DE- und CN-Texten für drei Produkte](/assets/2023-11-14/050.png)

In unserer Peakboard-Anwendung wollen wir eine einzige Tabelle, die die aktuellen Lagermengen jedes Produkts **und** die deutschen Beschreibungstexte enthält. Das erreichen wir mit dieser SQL-Anweisung:

{% highlight sql %}
select p.ProductNo, Quantity, Producttext
from
Products as p inner join ProductTexts as pt
on p.ProductNo = pt.ProductNo
where Language = 'DE'
{% endhighlight %}

Und so sieht das Ergebnis aus:

![Peakboard-Hub-Listen-Datenquelle ProductTextJoin mit Inner Join von Products und ProductTexts, gefiltert auf DE](/assets/2023-11-14/060.png)

## Fazit

Daten schon an der Quelle aufzubereiten, bevor sie in die Peakboard-Anwendung kommen, ist eine kluge Entscheidung, weil es die Performance steigert und die Netzwerkbandbreite schont. Neben Peakboard-Hub-Listen (wie in diesem Artikel gezeigt) funktioniert das mit nahezu jeder Datenbank und jeder SQL-basierten Umgebung. Diese Option lohnt sich bei jeder neuen Datenquelle in einem Peakboard-Projekt zu prüfen.