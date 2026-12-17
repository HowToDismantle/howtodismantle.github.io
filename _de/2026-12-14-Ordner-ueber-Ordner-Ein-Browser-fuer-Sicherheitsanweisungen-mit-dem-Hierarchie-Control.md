---
title: "Sicherheitsunterweisungen mit dem Hierarchie-Control durchsuchen"
seo_title: "Sicherheitsunterweisungen mit dem Hierarchie-Control"
description: "Sicherheitsunterweisungen als PDF in verschachtelten Hub-Ordnern: Das Hierarchie-Control zeigt den Ordnerbaum zur Laufzeit, ein Tipp öffnet das PDF daneben."
date: 2026-12-14 00:00:00 +0000
en_url: /peakboard-hub/hub-files/hierarchy-control/
tags: ui peakboardhub dataflows
image: /assets/2026-12-14/title.jpg
image_header: /assets/2026-12-14/title.jpg
bg_alternative: true
read_more_links:
  - name: Artikel rund um UI
    url: /de/ui-design/
  - name: Versionskontrolle ohne Git - Ablage der Projektdateien im Hub
    url: /de/administration/versionskontrolle/
  - name: SharePoint zerlegt - Technische Zeichnungen in einer Dokumentbibliothek ablegen und dynamisch in Peakboard laden
    url: /de/microsoft-365/sharepoint/dokumentbibliothek/
  - name: Unendliche Präzision - Hochwertige UIs mit parametrisierten Dataflows und verschachtelten Styled Lists
    url: /de/ui-design/verschachtelte-listen/
downloads:
  - name: HubSafetyInstructions.pbmx
    url: /assets/2026-12-14/HubSafetyInstructions.pbmx
  - name: SafetyInstructions.zip (the sample PDFs)
    url: /assets/2026-12-14/SafetyInstructions.zip
redirect_from:
  - /de/Ordner-ueber-Ordner-Ein-Browser-fuer-Sicherheitsanweisungen-mit-dem-Hierarchie-Control.html
permalink: /de/peakboard-hub/hub-dateien/hierarchie-control/
---
Das Hierarchie-Control von Peakboard kann einen Ordnerbaum aus Peakboard Hub zur Laufzeit anzeigen, sodass ein Terminal verschachtelte Ordner mit Sicherheitsunterweisungen zeigt, ohne dass ein Ordner oder Button im Projekt angelegt ist. In diesem Artikel lesen wir die Dateien aus dem Hub, formen sie mit einem Dataflow zu einer Hierarchie und öffnen das angetippte PDF im PDF-Viewer. Weitere Artikel liegen in unserem Ordner [Hub-Dateien](/de/peakboard-hub/hub-dateien/).

Jedes Werk hat sie: Sicherheitsanweisungen für die Presse, den Schweißplatz, den Gabelstapler, den Säureschrank. Meist sind es PDFs, und meist liegen sie in einer Ordnerstruktur, die irgendjemand vor Jahren angelegt hat und die mit jeder neuen Maschine weiterwächst. Die Leute in der Fertigung brauchen sie direkt an der Maschine, und die Leute, die sie schreiben, wollen ein neues PDF in einen Ordner legen und damit fertig sein.

In diesem Artikel bauen wir ein Terminal, das genau das leistet. Die PDFs liegen in der Dateiverwaltung des Peakboard Hub, in beliebig vielen verschachtelten Ordnern. Auf dem Board zeigt ein **Hierarchie-Control** diesen Ordnerbaum, und ein Tipp auf eine Anweisung öffnet das PDF im **PDF-Viewer** daneben.

Spannend ist vor allem, was wir *nicht* bauen: Es gibt im Projekt nirgends eine Liste von Ordnern, keinen Button pro Dokument, keinen Bildschirm pro Bereich. Die Struktur, die wir auf dem Board sehen, entsteht zur Laufzeit aus der Struktur im Hub. Ein neuer Ordner oder ein neues PDF im Hub erscheint beim nächsten Reload auf dem Terminal, und niemand muss dafür den Designer öffnen.

## Die Ordner im Hub

Wir beginnen in der Dateiverwaltung des Peakboard Hub. Unter einem neuen Ordner `SafetyInstructions` legen wir pro Bereich einen Ordner an und legen die PDFs hinein. Damit es interessant wird, ist die Tiefe nicht überall gleich: Die allgemeinen Anweisungen liegen eine Ebene tiefer, das Lager zwei Ebenen und die Montagelinie in Halle 2 sogar drei Ebenen tiefer.

```
SafetyInstructions/
├── Chemicals/
│   ├── Compressed Gas Cylinders.pdf
│   └── Handling Acids and Alkalis.pdf
├── General/
│   ├── Emergency Procedures.pdf
│   └── Fire Safety.pdf
├── Logistics/
│   ├── Forklift Operation.pdf
│   └── Warehouse/
│       ├── High-Bay Racking.pdf
│       └── Loading Dock.pdf
└── Production/
    ├── Hall 1/
    │   ├── CNC Milling Machine.pdf
    │   └── Hydraulic Press.pdf
    └── Hall 2/
        ├── Paint Booth.pdf
        ├── Welding Station.pdf
        └── Assembly Line/
            └── Torque Tools.pdf
```

Ordner legen wir mit **New folder** an, die PDFs laden wir mit **Add file** hoch. Die Beispiel-PDFs, die wir hier verwenden, stehen im Download-Bereich am Ende des Artikels bereit, sodass sich derselbe Baum in wenigen Minuten nachbauen lässt.
![Peakboard Hub Seite Files mit dem Ordnerbaum SafetyInstructions und dem Ordner Hall 2 mit Assembly Line und zwei PDFs](/assets/2026-12-14/hub-file-management-folders.png)

## Die Dateien aus dem Hub lesen

Im Designer fügen wir eine Datenquelle vom Typ **Peakboard Hub Files** hinzu. Sie listet die Dateien eines Hub-Ordners auf, und mit aktiviertem **Check subfolders** läuft sie den gesamten Baum hinunter. Wir lassen sie auf `/SafetyInstructions/` zeigen, setzen den Dokumenttyp-Filter auf **PDF** und lassen sie alle 300 Sekunden neu laden.

Jede Zeile des Ergebnisses ist eine Datei. Die für uns wichtigste Spalte ist `Path`: Sie enthält den vollständigen Hub-Pfad der Datei, zum Beispiel `/SafetyInstructions/Production/Hall 2/Welding Station.pdf`. Die Ordner selbst tauchen nicht als Zeilen auf, nur die Dateien darin. Warum das überhaupt kein Problem ist, sehen wir gleich.
![Datenquelle Peakboard Hub Files mit Pfad, Unterordner-Option und PDF-Filter sowie die Vorschau mit der Spalte Path](/assets/2026-12-14/hub-files-data-source.png)

## Der Dataflow

Wir könnten das Hierarchie-Control direkt an die Datenquelle binden, aber drei kleine Details würden uns stören:

- Die Datenquelle liefert die neuesten Dateien zuerst. Das Hierarchie-Control baut den Baum in der Reihenfolge der Zeilen auf, die Ordner würden also in mehr oder weniger zufälliger Reihenfolge erscheinen.
- Jeder Pfad beginnt mit `/SafetyInstructions/`. So wie er ist, würde der ganze Baum unter einem einzigen Wurzelknoten namens *SafetyInstructions* hängen, und der Werker müsste ihn jedes Mal erst aufklappen, bevor er etwas Nützliches sieht.
- Die Dateinamen enden auf `.pdf`, was auf einem Terminal niemand lesen muss.

Ein Dataflow behebt alle drei Punkte. Er heißt `InstructionTree` und hat nach der Datenquelle drei Schritte:

1. **Sort** nach `Path`, aufsteigend. Jetzt kommen die Bereiche und Ordner in alphabetischer Reihenfolge.
2. **Add column** `TreePath`, der Pfad ohne den Wurzelordner.
3. **Add column** `Title`, der Dateiname ohne Endung.

![Peakboard-Dataflow InstructionTree mit den Schritten Sort und Add column und Vorschau der neuen Spalten TreePath und Title](/assets/2026-12-14/dataflow-overview.png)

Beide neuen Spalten werden mit einem kurzen Lua-Ausdruck berechnet, der einmal pro Zeile läuft. Für `TreePath` schneiden wir den Wurzelordner vorne vom Pfad ab:

{% highlight lua %}
-- Path relative to the folder the data source reads from
local treePath = item.Path:gsub('^/SafetyInstructions/', '')
return treePath
{% endhighlight %}

![Peakboard-Dialog Add column für TreePath mit Lua-Skript, das das Präfix /SafetyInstructions/ aus item.Path entfernt](/assets/2026-12-14/dataflow-treepath-column.png)

Die Spalte `Title` funktioniert genauso mit dem Dateinamen:

{% highlight lua %}
-- File name without the extension
local title = item.Name:gsub('%.pdf$', '')
return title
{% endhighlight %}

Ein kleines Lua-Detail: `gsub` liefert zwei Werte zurück, den neuen String und die Anzahl der Ersetzungen. Weisen wir das Ergebnis einer lokalen Variablen zu, bleibt nur der erste übrig, und das ist genau der String, den wir zurückgeben wollen.

Nach dem Dataflow steht in der Zeile für den Schweißplatz `Production/Hall 2/Welding Station.pdf` in `TreePath` und `Welding Station` in `Title`. Die ursprüngliche Spalte `Path` mit dem vollständigen Hub-Pfad ist weiterhin vorhanden, und wir brauchen sie später, um das PDF zu öffnen.

## Das Hierarchie-Control

Jetzt zur Hauptattraktion. Das Hierarchie-Control zeigt die Zeilen einer Datenquelle als Baum mit Knoten, die sich auf- und zuklappen lassen. Die Struktur des Baums kann es auf zwei Arten bekommen, festgelegt in der Eigenschaft **Structure**:

- **Parent ID column**: Jede Zeile hat ihre eigene ID und die ID ihrer Elternzeile. Das ist der klassische Weg, einen Baum in einer Datenbanktabelle abzulegen, zum Beispiel ein Organigramm oder eine Stückliste.
- **Path column**: Jede Zeile hat einen Pfad wie `A/B/C`, und der Baum wird aus den Pfadsegmenten abgeleitet.

Für Dateien passt die zweite Variante perfekt, denn ein Dateipfad *ist* die Position im Baum. Wir setzen:

- **Data source**: `InstructionTree`, unser Dataflow
- **Structure**: Path column
- **Path column**: `TreePath`
- **Separator**: `/`
- **Display column**: `Title`
- **Expand on start**: First level

![Eigenschaften des Peakboard-Hierarchie-Controls mit Datenquelle InstructionTree, Pfadspalte TreePath und Expand on start](/assets/2026-12-14/hierarchy-properties.png)

Hier kommen die Ordner zurück, die in den Daten fehlen. Das Control zerlegt jeden Pfad am Trennzeichen. Für `Production/Hall 2/Welding Station.pdf` braucht es einen Knoten *Production*, darunter einen Knoten *Hall 2* und darunter die Datei. Existiert ein Knoten noch nicht, legt das Control ihn einfach an. So entstehen alle Ordner auf dem Weg automatisch aus den Pfaden der Dateien, und jeder Ordner erscheint nur einmal, egal wie viele Dateien darin liegen. Das letzte Segment jedes Pfads ist die Zeile selbst, und für diese Knoten zeigt das Control die **Display column** an, der Werker liest also *Welding Station* statt des Dateinamens.

Das ist schon der ganze Trick. Der Baum auf dem Bildschirm hat genau die Form der Ordner im Hub, weil er aus nichts anderem aufgebaut wird. Drei Ebenen in einem Bereich, eine Ebene in einem anderen, ein Ordner, der gleichzeitig Dateien und Unterordner enthält; dem Control ist das egal.

**Expand on start** bestimmt, was der Werker zuerst sieht: alles zugeklappt, nur die erste Ebene offen oder der komplette Baum. Mit *First level* sind die vier Bereiche offen, und die tieferen Ordner wie *Warehouse* oder *Hall 2* warten auf einen Tipp.

Auch die Darstellungseinstellungen lohnen einen Blick. Das Hierarchie-Control hat drei Schriftarten: eine für Dateien, eine für Ordner und eine für den ausgewählten Knoten. In unserem Board sind die Ordner fett, die Dateien normal, und die ausgewählte Datei erscheint dunkel auf der gelben **Selection color**. Eine **Row height** von 52 macht die Knoten groß genug für einen Finger auf einem Touchscreen.
![Peakboard Designer mit ausgewähltem Hierarchie-Control InstructionBrowser, Hub-Ordnerbaum und PDF Emergency Procedures](/assets/2026-12-14/designer-hierarchy-selected.png)

## Der PDF-Viewer

Neben den Baum setzen wir einen PDF-Viewer namens `SafetyDocument`. Damit beim Start des Boards schon ein Dokument angezeigt wird, geben wir ihm eine Hub-Ressource: Im Explorer klicken wir mit der rechten Maustaste auf **Resources**, wählen **Add Peakboard Hub resource** und nehmen `/SafetyInstructions/General/Emergency Procedures.pdf`. **Fit to screen** steht auf *Fit Height*, damit die ganze Seite sichtbar ist. Und weil ein Skript das Dokument ändern wird, muss **Used in scripting** eingeschaltet sein.
![Peakboard-PDF-Control SafetyDocument mit Quelltyp Resource, Hub-Pfad /SafetyInstructions/General und Used in scripting](/assets/2026-12-14/pdf-viewer-properties.png)

## Die beiden verbinden

Das letzte Puzzleteil ist das Event **SelectionChanged** des Hierarchie-Controls. Es feuert, wenn der Werker auf eine Datei tippt. Ordnerknoten lösen es nicht aus; sie klappen nur auf und zu. `e.index` ist der Index der ausgewählten Zeile und ist -1, wenn die Auswahl aufgehoben wird.

{% highlight lua %}
-- Only a file (a node without children) raises this event
if e.index < 0 then
  return
end

-- The selected row of the dataflow, with the full Hub path of the PDF
local row = screens['Screen1'].InstructionBrowser.selectedrow
screens['Screen1'].SafetyDocument.source = row.Path
{% endhighlight %}

`selectedrow` liefert uns die komplette Zeile des Dataflows hinter dem ausgewählten Knoten, mit allen Spalten. Wir nehmen die ursprüngliche Spalte `Path` und übergeben sie an den PDF-Viewer. Weil der Viewer mit einer Hub-Ressource eingerichtet wurde, wird eine neue Quelle mit einem vollständigen Pfad wie `/SafetyInstructions/Production/Hall 2/Welding Station.pdf` direkt aus dem Hub geladen. Es gibt keinen Download-Schritt und keine Ressourcenliste, die synchron gehalten werden müsste.
![Peakboard-Skripteditor mit dem SelectionChanged-Skript von InstructionBrowser, das die PDF-Quelle auf row.Path setzt](/assets/2026-12-14/selection-changed-script.png)

Neben `selectedrow` bietet das Hierarchie-Control noch ein paar weitere Member für Skripte. `selectedkey`, `selectedtext` und `selectedpath` liefern den ausgewählten Knoten in anderer Form, und `select`, `expand`, `collapse`, `expandall`, `collapseall` und `clearselection` steuern den Baum aus einem Skript heraus, zum Beispiel um direkt zu einer bestimmten Anweisung zu springen, wenn eine Maschine eine Störung meldet.

## Das Ergebnis

Hier ist das Board in Aktion. Der Werker öffnet *Production*, dann *Hall 2*, dann *Assembly Line* und tippt drei Ebenen tiefer auf *Torque Tools*. Rechts erscheint die Anweisung.
![Peakboard-Board Safety Instructions mit ausgewähltem Torque Tools unter Production, Hall 2, Assembly Line samt PDF](/assets/2026-12-14/runtime-torque-tools.png)

Ein Tipp auf *Welding Station* eine Ebene höher, und das PDF rechts wechselt.
![Peakboard-Board Safety Instructions mit ausgewählter Welding Station im Ordner Hall 2 und dem zugehörigen PDF rechts](/assets/2026-12-14/runtime-welding-station.png)

Das Beste ist, was passiert, wenn die Sicherheitsfachkraft eine neue Anweisung hinzufügt. Sie lädt ein PDF in einen neuen Ordner im Hub hoch, etwa `Logistics/Warehouse/Cold Store/`. Beim nächsten Reload der Datenquelle läuft der Dataflow erneut, und das Hierarchie-Control hat unter *Warehouse* einen neuen Ordner *Cold Store* mit der neuen Anweisung darin. Das Board selbst wird nie angefasst.

## Fazit

Das Hierarchie-Control ist die naheliegende Wahl, wann immer Daten eine Baumform haben, und mit der Struktur **Path column** muss diese Form nirgends definiert werden. Dateien im Peakboard Hub haben bereits einen Pfad, und jeder Ordner auf dem Weg zu einer Datei wird von selbst zum Knoten. Ein kleiner Dataflow erledigt den Rest: Er sortiert die Zeilen, entfernt den Wurzelordner und macht die Namen lesbar.

Dasselbe Muster funktioniert für alle Daten, die einen Pfad mitbringen: Dokumente in einer SharePoint-Bibliothek, Maschinenhierarchien wie `Plant/Hall/Line/Station` oder die Topics eines MQTT-Brokers. Die Struktur lebt dort, wo die Daten leben, und das Board folgt ihr einfach.
