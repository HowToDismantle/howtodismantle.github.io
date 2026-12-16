---
title: "Historische Maschinenzustände per SQL mit LEAD auswerten"
description: "Historian-Daten speichern eine Zeile pro Zustandswechsel. Mit der SQL-Fensterfunktion LEAD machen wir daraus Dauern pro Zustand und Maschine für Peakboard."
date: 2023-05-23 12:00:00 +0200
en_url: /data-integration/sql-server/sql-historian/
tags: basics sqlserver
image: /assets/2023-05-23/title.png
redirect_from:
  - /de/Historian-Daten-zu-Maschinenzustaenden-in-SQL-Abfragen-verarbeiten-und-mit-dem-LEAD-Befehl-in-nuetzliche-Informationen-verwandeln.html
permalink: /de/datenintegration/sql-server/sql-historian/
---
Ein SQL-Historian speichert eine Zeile pro Zustandswechsel, und die Fensterfunktion `LEAD` liest den Zeitstempel der folgenden Zeile, sodass jeder Zustand in einer einzigen Abfrage sein Ende und seine Dauer erhält. In diesem Artikel machen wir mit `LEAD` aus den rohen Zustandswechseln zweier Bohrmaschinen Lauf- und Stillstandszeiten, die ein Peakboard-Dashboard anzeigen kann. Die Daten stammen aus unserem [Artikel zu Maschinenzuständen](/de/datenintegration/sql-server/maschinenzustaende/).

In diesem [Artikel](/de/datenintegration/sql-server/maschinenzustaende/) haben wir gelernt, wie sich historische Ereignisse in einer SQL-Server-Datenbank speichern lassen. Bei jedem Zustandswechsel wird eine neue Zeile mit dem Zeitstempel und dem Namen des neuen Zustands angelegt. Wie in den Beispieldaten zu sehen, gibt es zwei Bohrmaschinen, die im Laufe eines normalen Arbeitstags zwischen `RUN` und `STOP` wechseln.

![SQL-Server-Abfrage select * from MachineStateHistory für Peakboard mit RUN- und STOP-Wechseln von Drilling01 und Drilling02](/assets/2023-05-23/010.png)

In der Form, in der die Informationen gespeichert sind, taugen sie natürlich nicht für Endanwender und sind auch für Analysen relativ umständlich. In diesem Artikel lernen wir eine Best Practice kennen, wie sich solche Daten mit geschickten SQL-Befehlen einfach verarbeiten lassen.

Zuerst wollen wir die Ausgangsdaten in eine Tabelle umwandeln, in der jeder Zustand eine Start- und eine Endzeit hat. So lassen sich Berechnungen viel leichter durchführen. Dafür verwenden wir den SQL-Befehl LEAD. Wer ihn noch nicht kennt, findet die Details in der Dokumentation von [Microsoft](https://learn.microsoft.com/en-us/sql/t-sql/functions/lead-transact-sql?view=sql-server-ver16).

Der LEAD-Befehl (siehe unten) besagt: "Finde für jede Zeile die nächste Zeile mit einem neueren Zeitstempel (order by TS), aber nicht irgendeine nächste Zeile, sondern die nächste Zustandszeile derselben Maschine." Genau dafür sorgt `PARTITION BY MachineName`.

{% highlight sql %}
SELECT MachineName, State, TS as TimeStart,   
	LEAD (TS) OVER (PARTITION BY MachineName ORDER BY TS) AS TimeEnd
FROM MachineStateHistory
{% endhighlight %}

So sieht die Ergebnismenge aus:

![SQL-Server-Abfrage mit LEAD für Peakboard, partitioniert nach MachineName, liefert TimeStart und TimeEnd je Maschinenzustand](/assets/2023-05-23/title.png)

Später werden wir wahrscheinlich die Zeitdifferenz zwischen Start- und Endzeit jedes Zustands brauchen, am besten in Minuten. Das in Peakboard zu berechnen wäre nicht schwer, aber es ist etwas eleganter, die ganze Arbeit mit dem Befehl `DataDiff` dem SQL Server zu überlassen. Wer mit dem Befehl nicht vertraut ist, sollte einen Blick in die [offizielle Dokumentation](https://learn.microsoft.com/en-us/sql/t-sql/functions/datediff-transact-sql?view=sql-server-ver16) werfen.

Es gibt mehrere Möglichkeiten, `DataDiff` mit dem `LEAD`-Befehl zu kombinieren. Am einfachsten ist es, die `LEAD`-Anweisung in eine `WITH`-Anweisung zu packen und dann ein zweites `SELECT` um diese Ergebnismenge herum zu bauen.

{% highlight sql %}
WITH results AS
(
	SELECT MachineName, State, TS as TimeStart,   
		   LEAD (TS) OVER (PARTITION BY MachineName ORDER BY TS) 
                AS TimeEnd
	FROM MachineStateHistory
)
SELECT *, DATEDIFF(mi, TimeStart, TimeEnd) as TimeSpanInMinutes
   FROM results;
{% endhighlight %}

Und so sieht die Ergebnismenge im Peakboard Designer aus:

![Peakboard-SQL-Server-Datenquelle MyMachineHistory mit WITH-, LEAD- und DATEDIFF-Abfrage und Vorschau von TimeSpanInMinutes](/assets/2023-05-23/030.png)

Mit dieser Ergebnismenge ist es ganz einfach, alle zugehörigen Werte mit einem Dataflow zu berechnen. Das Beispiel zeigt, wie die Summe aller Zeitspannen gebildet und nach Maschine und Zustand gruppiert wird. Anschließend wird alles herausgefiltert, was nicht den Zustand `RUN` hat, und danach alles, was nicht die Maschine `Drilling01` ist. Am Ende steht eine einzige Zeile, die die gesamte Laufzeit der Maschine `Drilling01` darstellt.

![Peakboard-Dataflow auf MyMachineHistory gruppiert Zeitspannen nach Maschine und Zustand und filtert auf RUN und Drilling01](/assets/2023-05-23/040.gif)

Von da an ist es nur noch ein kleiner Schritt ins Ziel. Der aggregierte Wert wird einfach in einer Kachel angezeigt. Mission erfüllt.

![Peakboard-Designer-Kachel Drilling 01 mit dem Untertitel Minutes Running Today zeigt den aggregierten Wert von 305 Minuten](/assets/2023-05-23/050.png)

Eine wichtige Lektion sollten wir im Hinterkopf behalten: Auch wenn Peakboard viele Möglichkeiten bietet, Daten zu bearbeiten, ist es meist eine kluge Entscheidung, die Daten schon beim Erstellen der SQL-Anweisung für die spätere Verwendung aufzubereiten. Das spart später viel Zeit und macht die gesamte Datenlogik deutlich leichter verständlich und wartbar.
