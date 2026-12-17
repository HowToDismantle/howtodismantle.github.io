---
title: "STEP-Dateien für Werkerassistenz in Peakboard nutzen"
description: "Das STEP-Control aus Peakboard 4.4 zeigt 3D-CAD-Modelle in der Fertigung. Wir laden eine STEP-Datei, lesen die Stückliste und steuern das Modell."
date: 2026-09-21 00:00:00 +0000
en_url: /ui-design/step-files-worker-assistance/
tags: usecase ui
image: /assets/2026-09-21/title.png
image_header: /assets/2026-09-21/title.png
bg_alternative: true
read_more_links:
  - name: Willkommen in der Zukunft - Das ist Peakboard 4.4
    url: /de/administration/releases/peakboard-4-4/
  - name: Artikel rund um Anwendungsfälle (Englisch)
    url: /category/usecase
downloads:
  - name: AssemblyAssistant.pbmx
    url: /assets/2026-09-21/AssemblyAssistant.pbmx
  - name: BearingUnit.step
    url: /assets/2026-09-21/BearingUnit.step
redirect_from:
  - /de/Schlauer-montieren-STEP-Dateien-als-Grundlage-fuer-Werkerassistenzsysteme.html
permalink: /de/ui-design/step-dateien-werkerassistenz/
---
Das STEP-Control, eingeführt mit [Peakboard 4.4](/de/administration/releases/peakboard-4-4/), zeigt ein 3D-CAD-Modell aus einer STEP-Datei auf dem Bildschirm in der Fertigung, drehbar, zoombar und per Skript steuerbar, und ist damit eine Grundlage für Werkerassistenz am Montageplatz. In diesem Artikel laden wir ein Modell, machen aus seiner Stückliste Daten und heben jedes Teil Schritt für Schritt nach einem Arbeitsplan hervor. Weitere Artikel liegen in unserem Ordner [UI-Design](/de/ui-design/).

Jedes Fertigungsunternehmen hat denselben Schatz ungenutzt herumliegen: ein CAD-System voller 3D-Modelle, die jedes einzelne Teil im Werk bis zur letzten Fase beschreiben. Und jedes Fertigungsunternehmen hat am Montagearbeitsplatz dasselbe Problem: Der Werker bekommt ein ausgedrucktes Blatt mit einem körnigen Screenshot dieses Modells, aufgenommen aus genau dem Blickwinkel, den der technische Redakteur vor zwei Jahren zufällig gewählt hat.

Mit dem Step-Control, das mit [Peakboard 4.4](/de/administration/releases/peakboard-4-4/) eingeführt wurde, fällt dieser Umweg weg. Wir legen die echte STEP-Datei in eine Peakboard-Anwendung, und das Modell erscheint auf dem Bildschirm in der Fertigung, drehbar, zoombar und vor allem per Skript ansprechbar. In diesem Artikel bauen wir darum herum ein komplettes Werkerassistenzsystem: eine Montageanleitung in fünf Schritten, bei der jeder Arbeitsschritt genau die Teile zeigt, die bereits montiert sind, und das Teil hervorhebt, das als Nächstes drankommt.

Das sind die Themen:

1. Was das Step-Control eigentlich tut
1. Ein Modell in die Anwendung laden
1. Die Teileliste, oder wie aus CAD-Geometrie Daten werden
1. Das Modell über einen Arbeitsplan steuern
1. Interaktiver Modus und Performance-Modus
1. Der fertige Montageassistent

## Was das Step-Control eigentlich tut

[STEP (ISO 10303)](https://en.wikipedia.org/wiki/ISO_10303) ist das neutrale Austauschformat, das jedes ernstzunehmende CAD-System schreiben kann, und es transportiert nicht nur die Geometrie, sondern auch die Baugruppenstruktur und die Namen der enthaltenen Teile. Genau die zwei Dinge, die wir für ein Werkerassistenzsystem brauchen.

Das Control liest auch glTF (`.glb`, `.gltf`), und wo wir die Wahl haben, ist das die bessere Option: Eine glTF-Datei ist bereits tesselliert, öffnet also schneller und braucht spürbar weniger Speicher als eine STEP-Datei, die bei jedem Laden erst in Dreiecke zerlegt werden muss. Wir bleiben hier trotzdem bei STEP, weil das nun einmal aus dem CAD-System herauskommt.

Das Control findet sich in der Toolbar unter "Others".

![Toolbar des Peakboard Designers mit aufgeklapptem Menü Others, das Step-Control-Symbol neben QR-Code-, Web- und HTML-Control](/assets/2026-09-21/peakboard-designer-step-control-in-others-toolbar.png)

## Ein Modell in die Anwendung laden

Sobald wir das Control auf die Arbeitsfläche ziehen, fragt es nach der Modelldatei. STEP-Dateien werden wie jede andere [Peakboard-Ressource](https://help.peakboard.com/resources/en-resources-intro.html) behandelt, und diese Entscheidung ist wichtiger, als sie zunächst aussieht. Eine lokale Ressource wird in das Projekt eingebettet und wandert mit ihm auf die Box. Das ist praktisch für eine in sich geschlossene Demo wie die, die wir unten mitliefern, im produktiven Einsatz aber selten das, was wir wollen: Sobald die Konstruktion das Teil überarbeitet, zeigt die Anwendung immer noch die Geometrie aus dem letzten Quartal.

In einer echten Installation lassen wir die Ressource auf den Ort zeigen, an dem die CAD-Daten tatsächlich liegen. Das Menü "Add resource" bietet die volle Auswahl: eine Netzwerkfreigabe, die mit einem Domänenbenutzer gelesen wird, eine einfache Web-URL, Dropbox, Google Drive, Office 365 und den Peakboard Hub. Das Modell auf dem Bildschirm in der Fertigung bleibt dann synchron mit der Konstruktion, ohne dass jemand das Peakboard-Projekt noch einmal öffnen muss.

![Peakboard Designer mit STEP Viewer auf der Arbeitsfläche und geöffnetem Dialog Select resource mit Add first resource](/assets/2026-09-21/peakboard-designer-step-viewer-select-resource.png)

Für diesen Artikel verwenden wir eine kleine Lagereinheit als Baugruppe: eine Grundplatte, einen Stützwinkel, ein Lagergehäuse, eine Antriebswelle, einen Abschlussdeckel und vier Sechskantschrauben. Neun Teile, jedes davon ein benanntes Produkt in der STEP-Datei. Die Namen sind wichtiger, als man vielleicht erwartet, und darauf kommen wir gleich zurück.

Sobald die Ressource zugewiesen ist, erscheint das Modell direkt auf der Arbeitsfläche im Designer, in den Farben, die in den CAD-Daten hinterlegt waren.

![Eigenschaftenbereich des Step-Controls im Peakboard Designer mit Modelldatei, Teileliste und Darstellungseinstellungen](/assets/2026-09-21/peakboard-designer-step-viewer-properties.png)

## Die Teileliste, oder wie aus CAD-Geometrie Daten werden

Das ist der Teil, der aus einem hübschen 3D-Viewer ein echtes Assistenzsystem macht. Das Control zeichnet das Modell nicht nur, es stellt jedes seiner Teile als Zeile in einer ganz normalen Peakboard-Liste bereit. Ein Klick auf "Create parts list", und der Designer durchläuft die Baugruppenstruktur der STEP-Datei und erzeugt eine Variablenliste mit vier Spalten.

![Peakboard-Dialog Edit variable für StepViewerParts mit einer Zeile pro STEP-Teil wie PL-1001 Base Plate und Spalte Visible](/assets/2026-09-21/peakboard-designer-step-viewer-generated-parts-list.png)

- **Name** ist der Produktname aus der STEP-Datei. Das ist der Schlüssel, der die Geometrie mit allem anderen verbindet.
- **Assembly** (gespeichert in der Spalte Group) ist der Knoten, in dem das Teil sitzt. In einer sauber strukturierten CAD-Baugruppe können wir damit eine ganze Unterbaugruppe auf einmal ansprechen.
- **Visible** entscheidet, ob das Teil überhaupt gezeichnet wird.
- **Active** hebt das Teil in der Farbe hervor, die wir als "Active color" konfigurieren.

Die letzten beiden sind die interessanten, weil sie in beide Richtungen unseres Datenflusses funktionieren. Setzt unser Skript `Visible` auf false, verschwindet das Teil aus der Szene. Setzt es `Active` auf true, wird das Teil in der Hervorhebungsfarbe dargestellt, während alles andere in seiner CAD-Farbe bleibt.

Rund um `Active` gibt es eine Regel, die leicht zu übersehen ist und das ganze Design prägt: **Es kann immer nur ein Teil gleichzeitig aktiv sein.** Wird ein zweites Teil aktiv gesetzt, verliert das erste stillschweigend seine Markierung. Die Hervorhebung ist also ein Scheinwerfer, keine Auswahl. Immer wenn wir eine Gruppe von Teilen betonen wollen, ist die Sichtbarkeit das Werkzeug, nicht die Hervorhebung.

Über ein Detail stolpert man leicht, deshalb machen wir es ausdrücklich: Das Control **schreibt** die Spalten Name und Assembly selbst, jedes Mal, wenn es das Modell lädt. Diese beiden Spalten sollten wir als schreibgeschützt behandeln und niemals zweckentfremden, um eigene Informationen darin abzulegen; sie werden überschrieben. Visible und Active gehören uns.

## Das Modell über einen Arbeitsplan steuern

Jetzt können wir die eigentliche Logik bauen. Die Anwendung enthält drei Listen:

- `StepViewerParts` ist die erzeugte Teileliste, die dem Control gehört.
- `WorkSteps` enthält die fünf Arbeitsschritte mit Nummer, Titel, Anweisungstext und dem einen Teil, das ins Scheinwerferlicht rückt. In einer echten Installation kommt das aus dem Arbeitsplan im ERP statt aus einer fest hinterlegten Liste.
- `StepParts` ordnet jeden Teilenamen dem Arbeitsschritt zu, zu dem er gehört. Das ist der Teil, den ein echtes System aus der Stückliste übernehmen würde.

Die Trennung zwischen den letzten beiden ergibt sich genau aus der Regel mit dem einzelnen aktiven Teil. `StepParts` darf einem Schritt mehrere Teile zuordnen, und alle werden gemeinsam sichtbar; Schritt fünf bringt den Abschlussdeckel und seine vier Schrauben auf einmal auf den Bildschirm. Die Spalte `Highlight` von `WorkSteps` nennt dann das eine Teil, das die Hervorhebung trägt, in diesem Fall den Abschlussdeckel.

Eine einzige gemeinsame Funktion, `ApplyStep`, erledigt die ganze Arbeit. Für jedes Teil im Modell schlägt sie nach, zu welchem Schritt es gehört, und entscheidet dann zwei Dinge: Teile aus früheren Schritten bleiben sichtbar, damit der Werker sieht, was bereits gebaut ist, und das führende Teil des aktuellen Schritts wird hervorgehoben.

![Peakboard-Skripteditor mit der Lua-Funktion ApplyStep, die Visible und Active für jedes Teil in StepViewerParts setzt](/assets/2026-09-21/peakboard-designer-applystep-script.png)

```lua
local i = 0
local j = 0
local s = data.CurrentStep
local highlight = data.WorkSteps[s - 1].Highlight

for i = 0, data.StepViewerParts.count - 1 do
   local partStep = 0
   for j = 0, data.StepParts.count - 1 do
      if data.StepParts[j].Part == data.StepViewerParts[i].Name then
         partStep = data.StepParts[j].StepNo
      end
   end

   -- everything up to the current step stays on screen
   local visible = partStep <= s
   if data.StepViewerParts[i].Visible ~= visible then
      data.StepViewerParts[i].Visible = visible
   end

   -- the control allows exactly one active part, so we highlight
   -- the single leading part of the step and nothing else
   local active = data.StepViewerParts[i].Name == highlight
   if data.StepViewerParts[i].Active ~= active then
      data.StepViewerParts[i].Active = active
   end
end
```

Zwei Dinge in diesem Ausschnitt verdienen einen Kommentar. Das Schreiben ist durch einen Vergleich abgesichert, wir fassen eine Eigenschaft also nur an, wenn sich der Wert wirklich ändert, und die Szene wird nicht umsonst neu gezeichnet. Und die ganze Funktion wird von einem Timer im Sekundentakt aufgerufen statt nur von den Buttons, weil das Control seine Teileliste neu aufbaut, sobald das Modell fertig geladen ist, und unsere sorgfältig gesetzten Sichtbarkeits-Flags sonst direkt nach dem Start wieder zurücksetzen würde.

Die beiden Buttons sind dann fast schon peinlich einfach:

```lua
if data.CurrentStep < data.WorkSteps.count then
   data.CurrentStep = data.CurrentStep + 1
   ApplyStep()
end
```

![Peakboard Designer mit Projekt AssemblyAssistant: Listen, Timer SyncModel, Funktion ApplyStep und Screen bei Step 1 of 5](/assets/2026-09-21/peakboard-designer-assembly-assistant-project.png)

## Interaktiver Modus und Performance-Modus

Zwei Checkboxen am Control sollte man kennen.

**Interactive** entscheidet, ob der Werker das Modell per Touch oder Maus drehen und zoomen darf. Für einen Montagearbeitsplatz ist das genau das, was wir wollen, denn ein Teil drehen und die Montagestelle von der anderen Seite ansehen zu können, ist der ganze Grund, 3D statt eines Fotos zu zeigen. Ist die Option ausgeschaltet, zeigt das Control stattdessen eine statische Momentaufnahme. Das spart Leistung und passt zu einer reinen Informationsanzeige, die einfach durch ihre Bildschirme rotiert.

**Performance mode**, versteckt im Bereich Advanced, ist nicht der allgemeine Qualitätsschalter, den der Name vermuten lässt. Das Control rendert in einer eingebetteten Browserebene, und dieser Modus hält diese Ebene dauerhaft im Vordergrund. Das ist schneller, hat aber einen Preis, den der Tooltip klar benennt: Jedes Control, das über dem Viewer platziert ist, ist nicht mehr sichtbar. Für einen Bildschirm, auf dem das Modell für sich allein steht, ist das also die richtige Wahl, und die falsche, sobald wir ein Badge, einen Button oder eine Beschriftung über den 3D-Bereich legen wollen.

Die **Active color** rundet das Bild ab. Voreingestellt ist DarkOrange, und bleibt das Feld leer, ist die Hervorhebung komplett abgeschaltet. Wir setzen sie auf dieselbe Akzentfarbe, die auch der Rest der Anwendung verwendet, damit das hervorgehobene Teil als "das ist jetzt die Aufgabe" gelesen wird und nicht als zufälliger Farbwechsel.

## Der fertige Montageassistent

Hier ist das Ergebnis. Schritt eins: Nur die Grundplatte ist vorhanden, hervorgehoben, mit der Anweisung und dem Anzugsdrehmoment daneben.

![Peakboard-Montageassistent für ASM-4400 Bearing Unit bei Step 1 of 5, Mount base plate, nur die hervorgehobene Platte in 3D](/assets/2026-09-21/peakboard-runtime-assembly-step-1-base-plate.png)

Bei Schritt drei sind Platte und Stützwinkel bereits an ihrem Platz und in ihrer normalen Farbe dargestellt, während das Lagergehäuse, das jetzt montiert werden muss, hervorgehoben ist.

![Peakboard-Montageassistent bei Step 3 of 5, Insert bearing housing, Platte und Halter grau, das Lagergehäuse hervorgehoben](/assets/2026-09-21/peakboard-runtime-assembly-step-3-bearing-housing.png)

Und bei Schritt fünf ist die Einheit komplett: Der Abschlussdeckel und seine vier Schrauben sind erschienen, und der Deckel trägt die Hervorhebung.

![Peakboard-Montageassistent bei Step 5 of 5, Close with end cover, mit kompletter Einheit und hervorgehobenem Deckel](/assets/2026-09-21/peakboard-runtime-assembly-step-5-end-cover.png)

Der Werker kann das Modell jederzeit drehen, um eine Montagestelle aus einem anderen Blickwinkel anzusehen, und das Ganze läuft auf einer Peakboard Box, ohne CAD-Lizenz, ohne Viewer-Installation und ohne Browser-Plugin.

## Was sich dadurch ändert

Der eigentliche Wert liegt hier ehrlicherweise nicht im 3D-Rendering; ein CAD-Modell zeichnen können viele Werkzeuge. Der Wert liegt darin, dass das Modell zu einer Datenquelle wie jede andere geworden ist. Die Teile der Geometrie sind Zeilen in einer Liste, die Liste wird von einem Skript gesteuert, und das Skript wird aus denselben ERP-Daten gespeist, die auch den Rest unserer Shopfloor-Anwendungen antreiben. Ändert die Konstruktion das Teil, tauschen wir eine Ressource im Projekt aus, statt eine Serie von Screenshots neu aufzunehmen. Ändert sich der Arbeitsplan, zieht das Assistenzsystem automatisch nach.

Genau das macht es lohnenswert, die Sache ordentlich zu verdrahten, statt nur ein hübsches Modell auf einen Bildschirm zu legen.

Die komplette Anwendung und die verwendete STEP-Datei stehen oben zum Download bereit. Die pbmx-Datei lässt sich in Peakboard Designer 4.4 oder neuer öffnen; ein Klick auf Preview, und schon können wir uns durch die Schritte klicken.
