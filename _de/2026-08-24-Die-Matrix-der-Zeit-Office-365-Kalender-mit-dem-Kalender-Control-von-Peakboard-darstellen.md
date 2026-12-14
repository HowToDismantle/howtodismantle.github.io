---
title: "Office-365-Kalender mit dem Kalender-Control darstellen"
description: "Das Kalender-Control von Peakboard zeigt Termine als Raster aus Tagen und Stunden. Wir verbinden es mit Office 365, wechseln Woche und Monat und zeigen Details."
date: 2026-08-24 00:00:00 +0200
en_url: /microsoft-365/calendars/calendar-control/
tags: ui office365
image: /assets/2026-08-24/title.png
image_header: /assets/2026-08-24/title.png
bg_alternative: true
read_more_links:
  - name: Der Kalender kommt in die Halle - Office-365-Kalender in Peakboard integrieren
    url: /de/microsoft-365/kalender/office-365-kalender/
  - name: Erste Schritte mit den neuen Office-365-Datenquellen
    url: /de/microsoft-365/office-365-datenquellen/
  - name: Einmal gebaut, überall genutzt - Wie Custom Components Stunden an Designarbeit sparen
    url: /de/Einmal-gebaut-ueberall-genutzt-Wie-Custom-Components-Stunden-an-Designarbeit-sparen.html
  - name: Artikel rund um UI (Englisch)
    url: /category/ui
  - name: Artikel rund um Office 365
    url: /de/microsoft-365/
downloads:
  - name: FactoryEvents.pbmx
    url: /assets/2026-08-24/FactoryEvents.pbmx
redirect_from:
  - /de/Die-Matrix-der-Zeit-Office-365-Kalender-mit-dem-Kalender-Control-von-Peakboard-darstellen.html
permalink: /de/microsoft-365/kalender/kalender-control/
---
Das Kalender-Control von Peakboard zeichnet Termine als Blöcke in einem Raster aus Tagen und Stunden und braucht dafür nur eine Datenquelle und die Spalten für Betreff, Beginn und Ende. In diesem Artikel verbinden wir es mit einer [Office-365-Kalender-Datenquelle](/de/microsoft-365/kalender/office-365-kalender/), vergleichen Wochen- und Monatsansicht und öffnen beim Antippen eines Termins ein Pop-up mit den Details.

Letzte Woche haben wir [einen Office-365-Gruppenkalender in Peakboard geholt](/de/microsoft-365/kalender/office-365-kalender/) und zugesehen, wie seine Einträge im Vorschaubereich des Designers als fünf ordentliche Spalten ankommen: Subject, Start, End, Body und Location. Fünf ordentliche Spalten sind perfekt für eine gestaltete Liste oder eine KPI-Kachel, aber ein Kalender ist im Grunde eine Matrix - die Tage laufen in die eine Richtung, die Stunden in die andere, und die Termine liegen als Blöcke an den Schnittpunkten. Peakboard bringt ein eigenes Kalender-Control mit, das genau dieses Raster zeichnet, und in diesem Artikel richten wir es auf die Datenquelle von letzter Woche und machen aus den Zeilen wieder etwas, das tatsächlich wie ein Kalender aussieht.

## Das Control mit den Daten verbinden

Das Kalender-Control liegt in der Toolbox wie jedes andere Peakboard-Control. Wir ziehen es auf den Bildschirm, bringen es auf die gewünschte Größe, und es bleibt nur noch, ihm zu sagen, wo die Termine liegen. Darum kümmert sich der Abschnitt **Data** im Eigenschaftenbereich. Wir setzen das Feld **Data source** auf `MyFactoryEvents` - die Office-365-Kalender-Datenquelle, die wir im vorigen Artikel eingerichtet haben - und ordnen dann die drei Spalten zu, die das Control braucht, um einen Terminblock zu zeichnen: eine **Event column** mit dem Titel, der im Block angezeigt wird, eine **Start time column** und eine **End time column**. Diese drei sind das Minimum, das ein Kalendereintrag braucht - was es ist, wann es beginnt, wann es endet - und sie passen fast eins zu eins zu den Spalten, die wir aus Office 365 schon haben: Subject, Start, End. Das letzte Feld, **Data format**, sagt dem Control, wie es die Datumsstrings parsen soll; unsere Office-365-Datenquelle liefert Zeitstempel als `HH:mm:ss dd.MM.yyyy`, und genau das tragen wir ein.

![Der Eigenschaftenbereich des Kalender-Controls im Peakboard Designer mit hervorgehobener Datenquelle, den Spaltenbindungen Subject / Start / End, dem Datumsformat und den Einstellungen für View type](/assets/2026-08-24/peakboard-designer-calendar-control-data-bindings.png)

Etwas weiter unten können wir im Abschnitt **Appearance** den **View type** wählen - Day, Week, Working week, Month oder Year. Für einen Terminplan in der Fertigung, der Audits und Wartungsfenster Wochen im Voraus umfasst, ist Month meist die richtige Voreinstellung; für einen Bildschirm zum täglichen Standup lesen sich Day oder Working week besser. Einen Button oder Parameter, der zwischen den Ansichten umschaltet, können wir später jederzeit ergänzen. Der Rest des Abschnitts Appearance (Datumsformat, Schrift der Tageskopfzeile, Schrift der Tage, Farben) ist die übliche Gestaltungsarbeit - wir wählen, was sich aus der Entfernung gut lesen lässt, aus der der Bildschirm später betrachtet wird.

## Wochenansicht und Monatsansicht

Stellen wir den **View type** von Month auf Working week um, wird aus dem leeren Raster, das wir im Designer gesehen haben, etwas, nach dem der Werker tatsächlich seinen Tag planen kann. Während die Monatsansicht jeden Tag als einzelne Zelle behandelt, in die höchstens ein oder zwei Termintitel passen, gibt die Wochenansicht jedem Tag eine ganze Spalte mit Stunden und stellt jeden Termin als farbigen Block dar, der an seiner tatsächlichen Startzeit sitzt und so groß ist wie seine Dauer.

![Der Kalender Factory Events in der Ansicht Working week vom 10. - 14. August 2026, mit Terminen wie Weekly Site Coordination Meeting, Structural Takedown, Crane Lift und Progress Photo Survey als farbige Blöcke an ihren Startzeiten](/assets/2026-08-24/peakboard-application-calendar-control-working-week-view.png)

Plötzlich liest sich der Terminplan eher wie der Wandplaner, den der Vorarbeiter früher neben der Kaffeemaschine hängen hatte. Wir sehen auf einen Blick, dass der Dienstag der volle Abbruch-Slot ist, dass am Donnerstagmorgen ein Kranhub und ein Schuttabtransport nebeneinander liegen und dass der Freitag fast frei ist. Die beiden Ansichten können unterschiedliche Dinge gut und nutzen dieselbe Datenquelle: Die Monatsansicht ist die richtige Wahl für den Bildschirm des Vorgesetzten, der einen Horizont von vier Wochen auf einen Blick braucht, während die Arbeitswochenansicht neben das Team gehört, das die nächsten fünf Tage tatsächlich durchstehen muss.

## Ein Pop-up für die Details

Die Blöcke im Raster zeigen Titel und Uhrzeit, was für den schnellen Überblick reicht, aber selten die ganze Geschichte ist. Meistens will der Werker mehr wissen: wer den Termin angesetzt hat, wo er stattfindet, was im Briefing eigentlich steht. Dafür bauen wir einen kleinen eigenen Pop-up-Dialog, der sich öffnet, wenn ein Termin angeklickt wird. Das grundsätzliche Rezept haben wir in [Peakboard UI Hacks - Eigene Dialoge auf dem nächsten Level](/de/Peakboard-UI-Hacks-Eigene-Dialoge-auf-dem-naechsten-Level.html) beschrieben: Die Controls des Dialogs werden im Explorer gruppiert, zur Designzeit unsichtbar gehalten und per Lua-Skript sichtbar geschaltet, wenn der Dialog erscheinen soll.

Die Gruppe, die wir diesmal anlegen, liegt in einem Ordner namens `DetailPopUp` und enthält vier Controls: ein Rechteck als Hintergrund, ein Text-Control für die Überschrift (`txtPopUpHeadline`), ein HTML-Code-Control (`MyHTMLControl`), in dem der Body des Termins dargestellt wird, und einen Close-Button, der das Ganze wieder ausblendet.

![Der Peakboard Designer mit aufgeklappter Explorer-Gruppe DetailPopUp und dem zugehörigen modalen Dialog auf der Arbeitsfläche über dem Kalender, mit Überschrift, HTML-Inhaltsbereich und Close-Button](/assets/2026-08-24/peakboard-designer-detail-popup-html-control.png)

Das HTML-Code-Control ist hier das kleine Stück Magie. Die Spalte **Body** aus der Office-365-Datenquelle kommt als HTML-Block zurück - dasselbe Markup, das Outlook in seinem eigenen Lesebereich darstellen würde - also geben wir es ohne jede Umformatierung direkt an `MyHTMLControl` weiter. Fettdruck, Aufzählungen, eingebettete Bilder, Hyperlinks, alles dabei.

## Das Antippen verdrahten

Das Pop-up erscheint nicht von selbst; es erscheint, weil das Kalender-Control eine Eigenschaft **Event tapped** hat, die ausgelöst wird, sobald einer der farbigen Blöcke angetippt oder angeklickt wird, und wir an dieses Event ein kurzes Skript hängen. Das Skript ist dank des blockbasierten Editors im Designer nur drei Blöcke lang - ganz ohne Lua.

![Das blockbasierte Skript am Event-tapped-Handler des Kalender-Controls. Drei Blöcke: HTML Code von MyHTMLControl aus der Spalte Body setzen, Text von txtPopUpHeadline aus der Spalte Subject setzen und Show auf der Gruppe DetailPopUp ausführen](/assets/2026-08-24/peakboard-designer-event-tapped-block-script.png)

Der erste Block holt mit dem Helfer **Get event column value** die Spalte **Body** des angetippten Termins und schreibt sie in die Eigenschaft HTML Code von `MyHTMLControl`. Der zweite macht dasselbe mit **Subject** und landet in `txtPopUpHeadline`. Der dritte führt **Show** auf dem Ordner `DetailPopUp` aus, wodurch die ganze Gruppe auf einen Schlag von unsichtbar auf sichtbar wechselt. Wird ein Termin im Kalender angetippt, öffnet sich der Dialog darüber, und der Briefing-Text wird genau so dargestellt, wie er in Outlook aussehen würde. Der Werker sieht den vollständigen Termininhalt, ohne den Bildschirm je zu verlassen, und wir mussten die Office-365-API nicht ein einziges Mal selbst anfassen.

## Fazit

Zwei Artikel, ein Bildschirm: Die Datenquelle liefert die Zeilen, das Kalender-Control macht daraus eine Matrix, und ein Tap-Handler aus drei Blöcken öffnet bei Bedarf ein Pop-up mit dem vollständigen Briefing in Rich-HTML. Termin anklicken, Briefing lesen - genau so sollte es aussehen, wenn der Kalender in die Halle kommt.

![Die fertige Peakboard-Anwendung mit dem Kalender Factory Events, in dem ein Termin angetippt wird und sich der Pop-up-Dialog mit dem vollständigen HTML-Body öffnet](/assets/2026-08-24/peakboard-application-calendar-with-popup-detail-result.gif)
