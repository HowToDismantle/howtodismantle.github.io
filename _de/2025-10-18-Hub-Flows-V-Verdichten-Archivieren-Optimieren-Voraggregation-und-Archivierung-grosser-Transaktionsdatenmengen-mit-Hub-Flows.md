---
title: "Transaktionsdaten mit Hub Flows verdichten und archivieren (Hub Flows V)"
seo_title: "Transaktionsdaten mit Hub Flows verdichten und archivieren"
description: "Maschinen liefern mehr Rohdaten, als Dashboards brauchen. Ein Hub Flow verdichtet Sensordaten in eine Übersichtsliste, ein zweiter archiviert die Rohdaten."
date: 2025-10-18 00:00:00 +0000
en_url: /peakboard-hub/hub-flows/archive-transaction-data/
tags: hubflows
image: /assets/2025-10-18/title.png
image_header: /assets/2025-10-18/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um Hub Flows
    url: /peakboard-hub/hub-flows/
downloads:
  - name: ArchiveAndAggregate.pbfx
    url: /assets/2025-10-18/ArchiveAndAggregate.pbfx
redirect_from:
  - /de/Hub-Flows-V-Verdichten-Archivieren-Optimieren-Voraggregation-und-Archivierung-grosser-Transaktionsdatenmengen-mit-Hub-Flows.html
permalink: /de/peakboard-hub/hub-flows/transaktionsdaten-archivieren/
---
Maschinen und Sensoren liefern weit mehr Rohdaten, als die meisten Dashboards brauchen, deshalb kann ein Hub Flow sie zu Minimum, Maximum und Durchschnitt in einer Übersichtsliste verdichten, und ein zweiter Flow verschiebt alte Rohdaten ins Archiv. Im fünften Teil unserer Reihe zu [Hub Flows](/de/peakboard-hub/hub-flows/) bauen wir beide Flows und zeigen, wie sie Hub-Listen klein und Anwendungen schnell halten.

Dieser Artikel ist Teil 5 unserer [Hub-Flows-Serie](/peakboard-hub/hub-flows/). Heute geht es darum, wie wir mit Transaktionsdaten in großen Mengen umgehen. Als Voraussetzung sollten die [Grundlagen der Hub Flows](/de/peakboard-hub/hub-flows/mqtt-nachrichten-historisieren/) bekannt sein.

## Einführung

Viele Maschinen und Sensoren in einem Lager oder einer Fabrik erzeugen laufend große Datenmengen. Peakboard-Anwendungen nutzen diese Daten oft für ganz unterschiedliche Zwecke, etwa um sie zu visualisieren, Erkenntnisse daraus zu gewinnen oder eine Benachrichtigung zu verschicken, wenn auffällige Werte erkannt werden.

### Voraggregation der Daten

Oft brauchen oder wollen Anwendungen aber gar nicht die Rohdaten der Maschinen. Nehmen wir zum Beispiel einen Temperatursensor im Lager und eine Peakboard-Anwendung, die die Höchst-, Tiefst- und Durchschnittstemperatur der letzten 7 Tage anzeigt.

Der Temperatursensor liefert aber alle 6 Minuten neue Daten. Die Peakboard-Anwendung muss also die Rohdaten abholen und selbst aggregieren. In der Praxis nutzen außerdem oft *mehrere* Peakboard-Anwendungen dieselben Daten, und jede müsste sie unabhängig von den anderen aggregieren. Besser wäre es, wenn wir unseren Peakboard-Anwendungen *voraggregierte Daten* bereitstellen könnten.

Unser erstes Ziel ist also ein Hub Flow, der Rohdaten aggregiert, damit Anwendungen sie leichter verarbeiten können.

### Archivierung der Daten

Es gibt noch ein zweites Problem, um das wir uns kümmern wollen. Weil Maschinen so viele Daten erzeugen, werden die Tabellen mit den Rohdaten irgendwann sehr groß, und der Zugriff wird langsamer. In der Praxis fragen womöglich mehrere Anwendungen die Rohdaten mehrmals täglich ab.

Eine Möglichkeit ist, alte Daten zu löschen. Was aber, wenn wir sie zu Archivzwecken behalten wollen? Dann sollten wir alte Daten aus der Rohdatentabelle löschen und in eine Archivtabelle schreiben.

Unser zweites Ziel ist also ein Hub Flow, der alle Daten, die älter als 7 Tage sind, aus der Tabelle mit den rohen Temperaturdaten löscht und archiviert. So bleibt die Tabelle klein, und Abfragen darauf bleiben schnell. Alle gelöschten Daten behalten wir aber in einer separaten Tabelle, sodass sie weiterhin zugänglich sind.

### Temperatursensor

Für unsere Beispiel-Hub-Flows verwenden wir [Daten eines Temperatursensors](/de/peakboard-hub/hub-flows/mqtt-nachrichten-historisieren/).

Die rohen Temperaturdaten liegen in einer Hub-Liste namens `TemperatureActual`. Alle 6 Minuten fügt der Sensor der Tabelle eine neue Zeile hinzu, mit dem Zeitstempel in der Spalte `TS` und der aktuellen Temperatur in der Spalte `Temperature`.

![Seite Lists im Peakboard Hub mit TemperatureActual, Spalten ID, TS und Temperature und Sensorwerten alle sechs Minuten](/assets/2025-10-18/peakboard-hub-temperature-actual-raw-data.png)

## Den Hub Flow für die Datenaggregation bauen

Jetzt bauen wir den Hub Flow, der die Daten aggregiert. Hier ein Überblick darüber, wie der fertige Hub Flow funktioniert:
1. Der physische Temperatursensor schreibt alle 6 Minuten neue Daten in die Hub-Liste `TemperatureActual`.
1. Die Datenquelle `TemperatureForAggregation` des Hub Flows liest `TemperatureActual` und aggregiert die Daten.
1. Der Hub Flow schreibt die aggregierten Daten aus `TemperatureForAggregation` in die Hub-Liste `TemperatureDaily`.

### Die Hub-Liste für die aggregierten Daten anlegen

Zuerst legen wir die [Peakboard-Hub-Liste](/de/peakboard-hub/hub-listen/sensordaten/) an, in der die aggregierten Daten gespeichert werden. Wir nennen sie `TemperatureDaily` und fügen die folgenden Spalten hinzu:
* Das Datum
* Die Tiefsttemperatur
* Die Höchsttemperatur
* Die Durchschnittstemperatur

![Peakboard-Hub-Dialog Edit Variable List für TemperatureDaily mit String-Spalte Date und Number-Spalten wie MinTemp](/assets/2025-10-18/peakboard-hub-temperature-daily-columns.png)

Als Nächstes fügen wir in unserem Hub-Flow-Projekt eine Datenquelle für diese Hub-Liste hinzu, damit wir später in sie schreiben können:

![Peakboard-Dialog Edit data für die Datenquelle TemperatureDaily mit ausgewählter Hub-Liste TemperatureDaily und Vorschau](/assets/2025-10-18/hub-flow-temperature-daily-data-source.png)

### Die Datenquelle für die aggregierten Daten anlegen

Als Nächstes legen wir die Datenquelle an, die die aggregierten Daten erzeugt. Wir hinterlegen darin die folgende SQL-Anweisung:

{% highlight sql %}
select left(TS, 10) as Date, 
    min(Temperature) as MinTemp,
    max(Temperature) as MaxTemp, avg(Temperature) as AvTemp
from TemperatureActual where TS < FORMAT(GETDATE(), 'yyyy-MM-dd')
    and left(TS, 10) not in (Select date from TemperatureDaily)
group by left(TS, 10)
order by 1
{% endhighlight %}

![Peakboard-Datenquelle TemperatureForAggregation mit SQL, das TemperatureActual pro Tag zu MinTemp, MaxTemp, AvTemp verdichtet](/assets/2025-10-18/hub-flow-temperature-aggregation-query.png)

Diese SQL-Anweisung holt die Rohdaten aus der Tabelle `TemperatureActual`. Über die `where`-Klausel erledigt sie zwei Dinge:
* Sie holt nur Daten von vor dem aktuellen Datum (weil die Temperaturen des aktuellen Tages noch aufgezeichnet werden).
* Sie holt nur Daten für Tage, die noch nicht in `TemperatureDaily` stehen. (Mit `left(TS,10)` nehmen wir die ersten 10 Zeichen des Zeitstempels. Das ist das Datum ohne Uhrzeit.)

Für die eigentliche Aggregation nutzt sie die eingebauten SQL-Funktionen `min`, `max` und `avg`.

### Die Funktion anlegen, die die aggregierten Daten schreibt

Als Nächstes legen wir eine Funktion namens `AggregateAndStoreTemperature` an. Diese Funktion nimmt die aggregierten Daten aus unserer Datenquelle `TemperatureForAggregation` und schreibt sie in die Hub-Liste `TemperatureDaily`. So sieht sie aus:

![Peakboard-Funktion AggregateAndStoreTemperature schreibt Zeilen mit AvTemp, MinTemp und MaxTemp in TemperatureDaily](/assets/2025-10-18/hub-flow-aggregate-and-store-function.png)

Sie durchläuft die Datenquelle `TemperatureForAggregation` und schreibt jede Zeile in die Hub-Liste `TemperatureDaily`. Normalerweise ist das nur eine Zeile pro Tag; fällt die Funktion aber aus irgendeinem Grund an einem Tag aus, wird die fehlende Zeile am nächsten Tag nachgetragen.

### Den Flow anlegen

Zum Schluss legen wir den Flow selbst an. So sieht er aus:
![Peakboard Hub Flow AggregateTemperature mit Schedule-Trigger um 23:00, Reload von TemperatureForAggregation und Run function](/assets/2025-10-18/hub-flow-daily-aggregation-overview.png)

Der Trigger ist ein Zeitplan, der den Flow jeden Tag um 23 Uhr ausführt.

Der Flow besteht aus diesen Schritten:
1. Die Datenquelle `TemperatureForAggregation` neu laden, damit sie die neuesten Temperaturdaten enthält.
1. Die Funktion `AggregateAndStoreTemperature` ausführen.

Ist die Hub-Liste `TemperatureDaily` komplett leer - was beim ersten Einrichten des Flows der Fall ist - schreibt der Flow alle fehlenden Zeilen der vergangenen 7 Tage. Danach schreibt der Flow nur noch eine Zeile pro Tag.

Dieser Screenshot zeigt, wie die Hub-Liste aussieht. Der 10. Januar ist der erste Tag, an dem der Sensor Daten geliefert hat, deshalb ist er die erste Zeile unserer Liste.

![Peakboard-Hub-Liste TemperatureDaily mit einer Zeile pro Tag ab dem 2025-01-10 und den Werten MinTemp, MaxTemp und AvTemp](/assets/2025-10-18/peakboard-hub-temperature-daily-list.png)

## Den Hub Flow für die Datenarchivierung bauen

Jetzt bauen wir den Hub Flow, der alle Rohdaten, die älter als 7 Tage sind, löscht und archiviert.

Zuerst legen wir eine neue Hub-Liste namens `TemperatureArchive` an, in der alle archivierten Daten gespeichert werden. Dann fügen wir unserem Flow-Projekt eine Datenquelle für diese Hub-Liste hinzu, damit wir in die Hub-Liste schreiben können.

Als Nächstes legen wir die Datenquelle `TemperatureForArchive` mit der folgenden SQL-Anweisung an:

{% highlight sql %}
select * from TemperatureActual
where TS < FORMAT(GETDATE() - 7, 'yyyy-MM-dd')
    and TS not in (select TS from TemperatureArchive)
{% endhighlight %}

Sie wählt alle Daten aus `TemperatureActual` aus, die älter als 7 Tage sind und noch nicht in unserer Hub-Liste `TemperatureArchive` stehen.

![Peakboard-Dialog Edit data für TemperatureForArchive mit SQL, das alte Zeilen aus TemperatureActual wählt, samt Vorschau](/assets/2025-10-18/hub-flow-archive-query.png)

Als Nächstes legen wir die Funktion an, die die Hub-Listen verändert:

![Peakboard-Funktion ArchiveTemperature schreibt jede Zeile in TemperatureArchive und entfernt sie aus TemperatureActual](/assets/2025-10-18/hub-flow-archive-function.png)

Sie durchläuft jede Zeile der Datenquelle `TemperatureForArchive` und macht für jede Folgendes:
* Die Zeile in die Hub-Liste `TemperatureArchive` schreiben.
* Die entsprechende Zeile aus `TemperatureActual` entfernen.

Zum Schluss fügen wir den Flow selbst hinzu. Er funktioniert ähnlich wie unser anderer Flow: Er läuft täglich, lädt die Datenquelle neu und führt dann die Funktion `ArchiveTemperature` aus:

![Peakboard Hub Flow ArchiveTemperature mit Schedule-Trigger um 23:15, Reload von TemperatureForArchive und Run function](/assets/2025-10-18/hub-flow-archive-overview.png)

## Ergebnis und Fazit

Wir haben uns gerade zwei Wege angesehen, Tabellen zu optimieren: Voraggregation und Archivierung. Es lässt sich einer der beiden Wege nutzen, beide oder auch eine Kombination daraus.

Zum Beispiel können wir die Daten aggregieren und anschließend die zugehörigen Rohdaten löschen. Dann sind diese Rohdaten allerdings für immer verloren; sind die Daten nicht wichtig, kann das aber durchaus sinnvoll sein.

Entscheidend ist: Wer die grundlegenden Muster einmal verstanden hat, kann eigene Hub Flows bauen, die große Datenmengen genau so verarbeiten, wie es die jeweiligen Anforderungen verlangen.
