---
title: "Suchformulare und Filter in Peakboard bauen"
description: "Suchformulare in Peakboard filtern Tabellendaten nach Datum, Status oder Linie. Wir vergleichen das Filtern geladener Daten mit dem Filtern im Quellsystem."
date: 2026-06-29 00:00:00 +0200
en_url: /ui-design/search-forms/
tags: ui
image: /assets/2026-06-29/title.png
image_header: /assets/2026-06-29/title.png
bg_alternative: true
read_more_links:
  - name: Einmal gebaut, überall genutzt - Wie Custom Components Stunden an Designarbeit sparen
    url: /de/ui-design/eigene-komponenten/
  - name: Peakboard UI Hacks - Eigene Dialoge auf dem nächsten Level
    url: /de/ui-design/eigene-dialoge/
  - name: Artikel rund um UI (Englisch)
    url: /de/ui-design/
downloads:
  - name: SearchFormLocalData.pbmx
    url: /assets/2026-06-29/SearchFormLocalData.pbmx
  - name: SearchFormRemoteData.pbmx
    url: /assets/2026-06-29/SearchFormRemoteData.pbmx
redirect_from:
  - /de/Filtern-wie-die-Profis-Suchformulare-in-Peakboard-meistern.html
permalink: /de/ui-design/suchformulare/
---
Ein Suchformular in Peakboard kann auf zwei Arten filtern: auf Daten, die schon in der Anwendung geladen sind, was bei kleinen Ergebnismengen schnell ist, oder im Quellsystem, indem die Filterwerte in die Abfrage wandern, was auch bei großen Tabellen trägt. In diesem Artikel bauen wir beide und erklären, wann welcher Weg passt. Wie sich die Eingaben eines solchen Formulars prüfen lassen, zeigt unser Artikel zur [Regex-Prüfung](/de/ui-design/regex-validierung/).

Fast jede Peakboard-Anwendung, die tabellarische Daten anzeigt, braucht früher oder später eine Möglichkeit, diese zu filtern. Ein Shopfloor-Terminal mit offenen Arbeitsaufträgen, ein Lager-Dashboard mit ausstehenden Lieferungen, eine Service-Desk-Ansicht mit offenen Tickets - irgendwann fragt jemand: "Können wir das nach Datum, Status, Linie oder Kunde eingrenzen?", und schon sind wir dabei, ein Suchformular zu bauen. In diesem Artikel sehen wir uns zwei grundlegend verschiedene Wege an, genau das umzusetzen, und die Entscheidung zwischen ihnen ist wichtiger, als es auf den ersten Blick scheint.

Der erste Ansatz filtert Daten, die bereits in der Anwendung geladen sind. Die vollständige Ergebnismenge liegt in einer Liste innerhalb des Peakboard-Projekts, und sobald der Benutzer das Suchformular ausgefüllt und auf den Filter-Button geklickt hat, ändern wir nur, welche Zeilen angezeigt werden. Es gibt keinen Round-Trip zu einer Datenbank oder API. Der zweite Ansatz reicht den Filter bis zum Quellsystem durch: Ein Klick auf den Filter-Button löst eine neue Abfrage gegen SQL Server, eine API oder welches Backend auch immer wir nutzen aus, und die Anwendung bekommt nur die Zeilen zu sehen, die zum Filter passen. Die Faustregel ist einfach: Der erste Ansatz funktioniert gut für eine begrenzte und überschaubare Anzahl von Datensätzen, die wir bequem im Speicher der Box halten können, während der zweite Ansatz auf eine praktisch unbegrenzte Anzahl von Datensätzen skaliert, weil die eigentliche Arbeit beim Quellsystem bleibt. Beide haben ihre Berechtigung, und wir bauen für jeden eine kleine Demo, damit wir sie direkt nebeneinander sehen.

## Lokale Daten filtern

Das vollständige Beispiel für diesen Abschnitt steht oben im Artikel als [SearchFormLocalData.pbmx](/assets/2026-06-29/SearchFormLocalData.pbmx) zur Verfügung. In unserer ersten Demo liegen die Daten komplett innerhalb der Anwendung. Wir verwenden eine Variablenliste namens `Orders` mit ein paar Dutzend Auftragszeilen und Spalten für Auftragsnummer, Material, Menge, Datum und Priorität. Genauso gut könnte es eine statische Excel-Datei, eine feste CSV-Datei oder jede andere nicht-dynamische Datenquelle sein. Entscheidend ist, dass die gesamte Ergebnismenge bereits im Speicher liegt, wenn der Benutzer den Bildschirm öffnet. Direkt neben `Orders` sehen wir außerdem `DF_FilteredOrders`, den Dataflow, an den die Auftragstabelle auf dem Hauptbildschirm tatsächlich gebunden ist. Immer wenn dieser Dataflow läuft, aktualisiert sich die Tabelle rechts mit dem gefilterten Ergebnis.

![Peakboard Designer mit der lokalen Variablenliste Orders, die über den Dataflow DF_FilteredOrders den Bildschirm Order Management versorgt](/assets/2026-06-29/peakboard-designer-local-orders-variable-list-and-order-management-screen.png)

Das Filterformular selbst liegt auf einem eigenen Bildschirm. Jedes Eingabe-Control auf diesem Bildschirm ist an eine eigene Variable gebunden: Das Suchtextfeld schreibt in `FilterText`, der Mengen-Schieberegler in `FilterMinQuantity` und das Prioritäts-Dropdown in `FilterPriority`. Der Button "Apply Filters" enthält überhaupt keine Geschäftslogik. Er stößt lediglich den Dataflow `DF_FilteredOrders` an und wechselt zurück zum Hauptbildschirm. Die eigentliche Filterarbeit passiert vollständig im Dataflow.

![Filterbildschirm im Peakboard Designer mit Such-, Mengen- und Prioritäts-Controls, die jeweils an eine eigene Filtervariable gebunden sind](/assets/2026-06-29/peakboard-designer-filter-screen-with-controls-bound-to-variables.png)

Öffnen wir `DF_FilteredOrders`, sehen wir die Liste `Orders` als Basis-Datenquelle und darüber gestapelt je einen Filter-Schritt pro Filterkriterium. Der interessanteste ist der Textfilter, denn von einem einzelnen Suchfeld wird erwartet, dass es über mehr als eine Spalte hinweg sucht: Der Benutzer tippt vielleicht eine Auftragsnummer ein, genauso gut aber auch einen Materialnamen. Das kleine Lua-Snippet im Schritt wandelt sowohl den Suchbegriff als auch die betreffenden Spalten in Kleinbuchstaben um, gibt sofort `true` zurück, wenn der Suchtext leer ist, und liefert ansonsten `true`, sobald der Begriff in der Auftragsnummer oder im Material vorkommt. Wer lieber gar keinen Code schreiben möchte, kann genau dieselbe Logik auch mit Building Blocks abbilden.

![Dataflow DF_FilteredOrders mit gestapelten Filter-Schritten und dem Lua-Skript für eine Textsuche über mehrere Spalten](/assets/2026-06-29/peakboard-designer-dataflow-filter-step-with-lua-script-multi-column-text-search.png)

## Im Quellsystem filtern

Das vollständige Beispiel für diesen Abschnitt steht oben im Artikel als [SearchFormRemoteData.pbmx](/assets/2026-06-29/SearchFormRemoteData.pbmx) zur Verfügung. Auf den ersten Blick sieht der Aufbau ähnlich aus wie im lokalen Fall. Wir haben einen Bildschirm Production Orders mit einem Textfeld Material No und einem Dropdown Status am oberen Rand, jedes Control ist an eine Variable gebunden (`FilterMaterialNo` und `FilterStatus`), und daneben befindet sich ein Search-Button. Der entscheidende Unterschied: Die Tabelle auf diesem Bildschirm ist nicht an eine lokale Liste gebunden, sondern direkt an eine SQL-Server-Datenquelle namens `MyProductionOrders`, und der Search-Button macht genau eine Sache: Er stößt einen Reload dieser Datenquelle an.

![Bildschirm Production Orders mit Filterfeldern, die an FilterMaterialNo und FilterStatus gebunden sind, und einem Search-Button, der die SQL-Datenquelle neu lädt](/assets/2026-06-29/peakboard-designer-production-orders-screen-with-filter-fields-bound-to-variables.png)

Ein Blick in `MyProductionOrders` zeigt eine ganz normale SQL-Server-Verbindung, allerdings ist die Abfrage kein statisches Stück SQL. Sie wird von einem kleinen Lua-Skript erzeugt, das bei jedem Reload der Datenquelle läuft. Das Skript beginnt mit einer Basisabfrage und hängt dann für jede Filtervariable, die tatsächlich gefüllt ist, eine zusätzliche `WHERE`-Bedingung an. So muss die Datenbank keine unnötigen Zeilen durchsuchen.

![SQL-Server-Datenquellendialog mit einem dynamischen Lua-Skript, das die SQL-Abfrage aus den aktuellen Filtervariablen zusammenbaut](/assets/2026-06-29/peakboard-designer-sql-server-data-source-with-dynamic-lua-query-script.png)

Hier das vollständige Skript zum Nachlesen:

{% highlight lua %}
local sql = 'SELECT * FROM ProductionOrders WHERE 1=1'

local m = data.FilterMaterialNo;
if m ~= nil and m ~= '' then
   sql = sql .. " AND MaterialNo LIKE '%" .. m .. "%'"
end
local s = data.FilterStatus;
if s ~= nil and s ~= '' then
   sql = sql .. " AND Status LIKE '%" .. s .. "%'"
end

return sql
{% endhighlight %}

Der Trick mit `WHERE 1=1` ist der bequeme Teil: Damit können wir jede Bedingung mit `AND` anhängen, ohne uns merken zu müssen, ob wir das erste `WHERE` schon geschrieben haben. Heraus kommt eine Abfrage, die ganz natürlich mit den Filtern wächst, die der Benutzer ausgefüllt hat, während die eigentliche Suche auf dem SQL Server bleibt - genau dort, wo sie bei großen Tabellen hingehört.

Das letzte Puzzleteil ist, wie das zur Laufzeit aussieht. Der Benutzer tippt eine Materialnummer ein, wählt einen Status, klickt auf Search, und Peakboard baut das SQL neu auf, schickt es an die Datenbank und bindet die Tabelle neu. Die passenden Zeilen erscheinen ohne spürbare Verzögerung.

![Peakboard-Laufzeit mit dem Bildschirm Production Orders, während der Benutzer nach Materialnummer und Status filtert und sich die Tabelle aus einer dynamisch erzeugten SQL-Abfrage aktualisiert](/assets/2026-06-29/peakboard-runtime-dynamic-sql-filter-in-action.gif)
