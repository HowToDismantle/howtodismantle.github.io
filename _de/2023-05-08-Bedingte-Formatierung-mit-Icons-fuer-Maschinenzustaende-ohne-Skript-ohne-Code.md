---
title: "Bedingte Formatierung mit Icons für Maschinenzustände"
description: "Bedingte Formatierung zeigt Maschinenzustände in Peakboard ohne Skript. Wir wechseln Icon und Farbe eines Icon-Controls anhand einer Spalte mit RUN oder STOP."
date: 2023-05-08 12:00:00 +0200
en_url: /basics/conditional-formatting/
tags: basics
image: /assets/2023-05-08/title.png
redirect_from:
  - /de/Bedingte-Formatierung-mit-Icons-fuer-Maschinenzustaende-ohne-Skript-ohne-Code.html
permalink: /de/grundlagen/bedingte-formatierung/
---
Bedingte Formatierung ändert das Aussehen eines Controls abhängig von Daten, sodass ein Icon-Control in Peakboard den Zustand RUN oder STOP einer Maschine mit passendem Icon und passender Farbe zeigt, ohne eine Zeile Skript. In diesem Artikel richten wir eine solche Regel auf einer Zustandsspalte ein. Wie die Zustände erfasst und gespeichert werden, zeigt unser Artikel zu [Maschinenzuständen in SQL Server](/de/datenintegration/sql-server/maschinenzustaende/).

In einem anderen [Artikel](/de/datenintegration/sql-server/maschinenzustaende/) haben wir gesehen, wie wir den Zustand eines Objekts (Maschine, Person usw.) mit einer SQL-Server-Datenbank erfassen, speichern und überwachen können. Das eigentliche Ziel ist aber natürlich, dem Endanwender klare und nützliche Informationen über diesen Zustand zu geben. Dieser Artikel erklärt deshalb ein sehr einfaches Best-Practice-Muster, mit dem sich ein Zustand ganz ohne Skripte visualisieren lässt. Dafür verwenden wir die bedingte Formatierung (Conditional Formatting, CF).

Zur Erinnerung, so sehen die Ausgangsdaten aus: Wir haben eine Zeile pro Maschine und eine Spalte `State`, die den aktuellen Zustand enthält. `State` ist entweder `RUN` oder  `STOP`.

![Peakboard-Dialog Edit SQL server data für MyMachines, die Vorschau zeigt die Spalten MachineName und State mit RUN und STOP](/assets/2023-05-08/010.png)

Diese beiden Zustände wollen wir nun mit dem Icon-Control visualisieren.
Der Ausgangszustand dieses Icon-Controls ist ein grauer Kreis (keine Daten verfügbar), wie im Screenshot zu sehen. Den grauen Kreis legen wir über die Suchleiste und den Farbwähler fest.

![Peakboard-Dialog Select icon mit Suche nach circle und grauer Color 1 und Color 2 für das Icon-Control der Maschine](/assets/2023-05-08/020.png)

Damit dieser Kreis automatisch den tatsächlichen Zustand der Maschine anzeigt, wenden wir bedingte Formatierung an. Der CF-Bereich öffnet sich über den CF-Button im Eigenschaftenbereich.

![Eigenschaftsbereich des Icon-Controls im Peakboard Designer, markiert ist der Button für bedingte Formatierung mit 2 Regeln](/assets/2023-05-08/030.png)

Die Grundidee der bedingten Formatierung ist, einen Satz von Regeln anzuwenden. Es kann beliebig viele Regeln geben. Jedes Mal, wenn sich der Zustand ändert, geht Peakboard alle Regeln (von oben beginnend) durch, prüft die Bedingung und führt die Aktion aus, wenn die Bedingung zutrifft.

Eine Regel besteht aus zwei Teilen. Zuerst die Bedingung, unter der die Regel greifen soll (z. B. "Wenn die Spalte `State` in Zeile 0 der Datenquelle `MyMachines` gleich `RUN` ist"). Dann die Aktion, die ausgeführt werden soll, wenn die Bedingung zutrifft. In unserem Fall setzt die Aktion die Eigenschaft `Icon`.  Ist der Zustand `RUN`, setzen wir `Icon` auf einen grünen Haken.  Ist der Zustand `STOP`, setzen wir `Icon` auf ein rotes Kreuz.

![Peakboard-Formatierungsregel Run: Ist State in Zeile 0 von MyMachines gleich RUN, wird das Icon zum grünen Haken](/assets/2023-05-08/title.png)
![Peakboard-Formatierungsregel Stop: Ist State in Zeile 0 von MyMachines gleich STOP, wird das Icon zum roten Kreuz](/assets/2023-05-08/041.png)

Und das war's - kein Code, keine komplizierte Formel.

So sieht das Icon in der Vorschau aus:

![Peakboard-Vorschau des Boards My Drilling Machine mit grünem Haken für den Zustand RUN sowie den Buttons Start und Stop](/assets/2023-05-08/050.png)
