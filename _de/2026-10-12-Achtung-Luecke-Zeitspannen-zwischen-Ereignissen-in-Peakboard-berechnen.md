---
title: "Zeit zwischen Ereignissen in Peakboard berechnen"
description: "Der Schritt Duration in Peakboard-Dataflows berechnet die Zeit zwischen Ereignissen pro Maschine. Wir machen aus einem Ereignisprotokoll Zustandsdauern."
date: 2026-10-12 00:00:00 +0200
en_url: /development/time-between-events/
tags: dataflows lua
image: /assets/2026-10-12/title.png
image_header: /assets/2026-10-12/title.png
bg_alternative: true
read_more_links:
  - name: Willkommen in der Zukunft - Das ist Peakboard 4.4
    url: /de/administration/releases/peakboard-4-4/
  - name: Artikel rund um Dataflows (Englisch)
    url: /category/dataflows
downloads:
  - name: DataflowDuration.pbmx
    url: /assets/2026-10-12/DataflowDuration.pbmx
redirect_from:
  - /de/Achtung-Luecke-Zeitspannen-zwischen-Ereignissen-in-Peakboard-berechnen.html
permalink: /de/entwicklung/zeit-zwischen-ereignissen/
---
Der Schritt Duration in einem Peakboard-Dataflow berechnet die Zeit von jedem Ereignis bis zum nächsten, pro Maschine, wenn eine Referenzspalte gesetzt ist, sodass aus einem Ereignisprotokoll Dauern werden, etwa wie lange eine Presse stand. In diesem Artikel starten wir mit einem einfachen Ereignisprotokoll, konfigurieren den Schritt und seine Einstellungen und zeigen, wo sich die Dauern auszahlen. Wie Maschinenzustände in einer Datenbank landen, zeigt unser Artikel zu [Maschinenzuständen](/de/datenintegration/sql-server/maschinenzustaende/).

Maschinen sind heutzutage gesprächig. Ob wir ihre Signale über OPC UA einsammeln, ein MQTT-Topic abonnieren oder eine SPS in eine Datenbanktabelle schreiben lassen, das Ergebnis sieht meistens gleich aus: eine lange Liste von Ereignissen, jedes mit einem Zeitstempel, der Maschine, von der es stammt, und ein paar Attributen, die beschreiben, was passiert ist. "CNC Mill 02 ging um 08:05 auf Running." "Press 01 meldete um 08:40 Breakdown."

Diese Liste beantwortet die Frage "Was ist passiert?" ganz hervorragend. Das Problem ist nur, dass niemand in der Fertigung diese Frage stellt. Dort wird gefragt: "Wie lange?". Wie lange stand die Presse heute Morgen still, wie viel der Schicht hat die Roboterzelle auf Material gewartet, und läuft die Fräse heute mehr als gestern? Und genau diese Information enthält die Ereignisliste nicht, denn die Dauer eines Ereignisses wird nirgends gespeichert. Sie existiert nur als Lücke zwischen einem Ereignis und dem nächsten derselben Maschine.

Diese Lücke zu schließen war früher eine Skript-Übung. Seit [Peakboard 4.4](/de/administration/releases/peakboard-4-4/) gibt es einen Dataflow-Schritt, der das für uns erledigt, und um diesen Schritt geht es in diesem Artikel.

## Der Ausgangspunkt: ein schlichtes Ereignisprotokoll

Unsere Beispielanwendung simuliert, was eine Datenquelle normalerweise liefern würde. `LIST_MachineEvents` enthält drei Spalten und sonst nichts: einen Zeitstempel, einen Maschinennamen und einen Ereignisnamen. Drei Maschinen melden in dieselbe Liste, und die Zeilen stehen in chronologischer Reihenfolge, die Ereignisse der einzelnen Maschinen sind also ineinander verschachtelt.

![Peakboard-Variablenliste LIST_MachineEvents mit Timestamp, MachineName und Event für CNC Mill 02, Press 01, Robot Cell 03](/assets/2026-10-12/peakboard-raw-machine-event-list.png)

Das ist die Form, die eine OPC-UA-Subscription oder ein MQTT-Topic typischerweise erzeugt, und es lohnt sich, sie einen Moment genau anzusehen. Zeile drei sagt, dass Robot Cell 03 um 06:00 in Setup ging. Die nächste Zeile von Robot Cell 03, zwei Zeilen weiter unten, sagt Running um 06:15. Das Rüsten hat also fünfzehn Minuten gedauert. Die Information ist vorhanden, aber sie verteilt sich auf zwei Zeilen, die nicht einmal direkt aufeinander folgen.

## Der Duration-Schritt

Der Duration-Schritt macht aus genau dieser Überlegung einen Konfigurationsdialog. Wir fügen ihn zu einem Dataflow hinzu, verweisen ihn auf die Zeitstempel-Spalte, und er schreibt eine neue Spalte mit der Anzahl der Sekunden von jeder Zeile bis zur nächsten.

![Peakboard-Dataflow-Schritt Duration mit Timestamp-Spalte, neuer Spalte DurationSec und Referenzspalte MachineName](/assets/2026-10-12/peakboard-dataflow-duration-step-settings.png)

Vier Einstellungen sind wichtig, und die dritte ist diejenige, die den Schritt in der Praxis nützlich macht.

**Timestamp column** und **Input format** sagen dem Schritt, wo die Zeit steht und wie sie zu lesen ist. Unsere Liste speichert den Zeitstempel als String im Format `yyyy-MM-dd HH:mm:ss`, also wählen wir genau das aus. Ist die Spalte bereits ein echter Datumstyp, kann das Format auf automatischer Erkennung bleiben.

**New column name** ist der Name der Spalte, die hinzugefügt wird. Wir nennen sie `DurationSec`, denn der Schritt liefert Sekunden. Eine Viertelstunde kommt als 900 an, nicht als 0:15.

**Reference column** ist die entscheidende Einstellung. Ohne sie behandelt der Schritt die ganze Tabelle als eine einzige Folge und misst die Zeit von jeder Zeile zur nächsten, egal zu welcher Maschine diese Zeile gehört. In unserer verschachtelten Liste käme dabei kompletter Unsinn heraus: die Lücke zwischen einem Ereignis der CNC Mill und dem Ereignis der Presse, das zufällig darauf folgt. Steht die Reference column auf `MachineName`, misst der Schritt getrennt innerhalb jeder Gruppe von Zeilen mit demselben Wert, sodass jede Maschine gegen ihr eigenes nächstes Ereignis gemessen wird. Der Tooltip formuliert es ganz direkt: "Measure the duration separately within each group of rows that share the same value in this column - e.g. per machine."

**Open duration up to now** kümmert sich um die letzte Zeile jeder Gruppe, die keinen Nachfolger und damit keine Dauer hat. Ist die Option eingeschaltet, misst der Schritt diese letzte Zeile stattdessen gegen eine Zeit-Datenquelle, sodass ein Zustand, der gerade noch andauert, auf dem Dashboard weiter wächst. Unser Beispiel lässt die Option aus und schließt die Schicht stattdessen mit einer expliziten Zeile "Shift end" ab, was das andere gängige Muster ist.

Eine Regel übersieht man leicht: Der Schritt misst immer von einer Zeile zur nächsten, *so wie die Zeilen gerade stehen*. Die Eingabe muss also nach Zeitstempel sortiert sein, bevor der Schritt läuft. Ist sie das nicht, warnt uns der Designer und schlägt vor, vorher einen Sortierschritt einzufügen.

## Das Ergebnis

Mit dem Schritt an seinem Platz trägt der Dataflow eine Spalte `DurationSec`, und jede Zeile gibt jetzt an, wie lange dieser Zustand gedauert hat. Der Rest des Dataflows ist gewöhnliche Routinearbeit: Zwei berechnete Spalten machen aus den Sekunden Minuten und einen lesbaren Text wie "2 h 25 min", ein Filter wirft die technischen Zeilen "Shift end" heraus, und eine Sortierung bringt die Maschinen für die Anzeige wieder zusammen.

![Peakboard-Dataflow DF_EventDurations mit den Schritten Duration, Add column, Filter und Sort und Vorschau der Dauern](/assets/2026-10-12/peakboard-dataflow-steps-and-preview.png)

Von dort ist es nur ein kleiner Schritt zu dem, was die Leute eigentlich sehen wollen. Ein zweiter Dataflow, `DF_DurationByMachine`, gruppiert die Zeilen nach Maschine und Ereignis und summiert die Minuten, und mehr braucht ein gestapeltes Balkendiagramm nicht, um zu zeigen, wie die Schicht verbracht wurde.

![Peakboard-Dashboard mit Ereignisprotokoll, berechneter Dauer und gestapeltem Balkendiagramm der Minuten pro Zustand](/assets/2026-10-12/peakboard-duration-dashboard.png)

Die Formatierungshelfer, die Diagrammkonfiguration und die Aggregation stecken alle in der Beispielanwendung oben in diesem Artikel, und ein Blick darauf lohnt sich, falls dieser Teil neu ist. Aber das Interessante ist nichts davon. Das Interessante ist, dass der Schritt oben ersetzt, was früher eine verschachtelte Schleife in Lua war, die jede Zeile mit der nächsten derselben Maschine verglich, in der Hoffnung, dass die Sortierung hält.

## Wo sich das auszahlt

Sobald Dauern eine Spalte sind und keine Berechnung mehr, wird eine ganze Kategorie von Fragen aus der Fertigung zu einem ganz normalen Diagramm. Stillstandszeit pro Maschine und pro Schicht. Der Anteil einer Schicht, der mit Warten auf Material verging. Wie lange ein Teil zwischen zwei Stationen liegt. Die durchschnittliche Rüstzeit pro Maschine, also die Zahl, die uns sagt, ob ein SMED-Workshop tatsächlich etwas verändert hat.

All das stammt aus derselben unscheinbaren Ereignisliste, die die Maschinen ohnehin schon geschickt haben. Wir mussten nur auf die Lücke achten.
