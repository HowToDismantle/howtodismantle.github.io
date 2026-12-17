---
title: "Peakboard 4.4 im Überblick"
description: "Peakboard 4.4 bringt Projekte als Tabs, neue Datums- und Zeitauswahl, schnellere Browser und PDFs, ein STEP-Control für 3D-CAD-Modelle und einen Daten-Debugger."
date: 2026-09-14 00:00:00 +0000
en_url: /administration/releases/peakboard-4-4/
tags: administration
image: /assets/2026-09-14/title.png
image_header: /assets/2026-09-14/title.png
bg_alternative: true
read_more_links:
  - name: Offizielle Versionshistorie (Englisch)
    url: https://help.peakboard.com/misc/en-version-history.html
  - name: Peakboard 4.3 - Optimiert, verfeinert und bereit zum Skalieren
    url: /de/administration/releases/peakboard-4-3/
redirect_from:
  - /de/Willkommen-in-der-Zukunft-Das-ist-Peakboard-4.4.html
permalink: /de/administration/releases/peakboard-4-4/
---
Peakboard 4.4 setzt beim Bauen von Anwendungen an: mehrere Projekte als Tabs im Designer, überarbeitete Datums- und Zeitauswahl, schnellere Webbrowser- und PDF-Controls, ein STEP-Control, das 3D-CAD-Modelle auf dem Bildschirm in der Fertigung darstellt, und ein Daten-Debugger, der in eine laufende Peakboard Box hineinschaut. In diesem Artikel gehen wir diese Highlights durch. Weitere Releases liegen in unserem Ordner [Releases](/de/administration/releases/).

[Peakboard Version 4.4](https://help.peakboard.com/misc/en-version-history.html) ist da, und bei diesem Release geht es vor allem darum, wie wir arbeiten, und nicht nur darum, was wir bauen können. Wer schon einmal mit drei Fenstern des Peakboard Designers jongliert hat, um ein Dashboard mit seiner Building-Block-Bibliothek zu vergleichen, wird den Unterschied sofort spüren. Gleichzeitig öffnet 4.4 eine ganz neue Tür: 3D-CAD-Modelle, die direkt auf dem Bildschirm in der Werkshalle dargestellt werden.

Das Release deckt eine Menge ab, von einem neu gestalteten Datums- und Uhrzeitauswahlfeld bis hin zu einem Remote-Datendebugger, mit dem wir endlich in eine laufende Peakboard Box hineinschauen können, ohne raten zu müssen. Das sind aus unserer Sicht die Highlights:

1. Mehrere geöffnete Projekte als Tabs
1. Überarbeiteter Datepicker und Timepicker
1. Performance-Verbesserungen für Web Browser und PDF
1. STEP-Control für 3D-CAD-Modelle
1. Der Data Debugger

Gehen wir sie der Reihe nach durch!

## Mehrere geöffnete Projekte als Tabs

Wer bisher an mehr als einem Peakboard-Projekt gleichzeitig arbeiten wollte, musste eine zweite Instanz des Peakboard Designers öffnen, dann eine dritte, und verlor irgendwann den Überblick, welches Fenster welche Anwendung enthielt. Mit 4.4 können wir mehrere Projekte als Tabs in einem einzigen Designer-Fenster öffnen und mit einem Klick zwischen ihnen wechseln. Das klingt nach einer Kleinigkeit, verändert den Arbeitsalltag aber spürbar. Eine Gruppe von Controls aus einem Referenzprojekt in das Projekt zu kopieren, an dem wir gerade tatsächlich arbeiten, ist nur noch ein Tabwechsel, statt Fenster auf dem Desktop anzuordnen. Dasselbe gilt für den Vergleich zweier Versionen einer Anwendung oder dafür, ein Vorlagenprojekt neben dem eigentlichen Projekt offen zu halten, während wir arbeiten.

![Animation des Peakboard Designers 4.4 mit mehreren Projekten wie DailyHuddle als Tabs in einem Fenster, per Klick gewechselt](/assets/2026-09-14/peakboard-designer-projects-as-tabs.gif)

## Überarbeiteter Datepicker und Timepicker

Die Controls Datepicker und Timepicker wurden gründlich überarbeitet. Das Popup ist optisch an den Rest des Designers angeglichen, der Eckenradius passt jetzt zu den anderen Controls, und zwischen dem Auswahlfeld und seinem Popup liegt ein sauberer Abstand von 5 Pixeln, sodass die beiden nicht mehr wie zusammengeklebt aussehen. Noch wichtiger für alle, die mehrsprachige Anwendungen bauen: Die bedingte Formatierung bietet jetzt eine Eigenschaft für die Farbe des Icons und eine Formateinstellung für die Ausgabesprache. Damit kann ein Datumsfeld seine Monatsnamen in der Sprache des Werks anzeigen, in dem es läuft, ohne Umweg über ein Skript. Außerdem verhalten sich transparente Hintergründe und Rahmenfarben wieder korrekt, und das Springen per Tab-Taste zum nächsten Element in einem Formular funktioniert wie erwartet.

![Animation des überarbeiteten Peakboard-Datepickers mit 24.08.2026 und des Timepickers mit 17:18, die ihr neues Popup öffnen](/assets/2026-09-14/peakboard-designer-datepicker-timepicker-revised.gif)

## Performance-Verbesserungen für Web Browser und PDF

Nicht jede Verbesserung kommt mit einem Screenshot daher. Peakboard 4.4 bringt einen allgemeinen Performance-Schub für das Web-Browser-Control und ändert, wie sich die Controls Web Browser und PDF auf Bildschirmen verhalten, die gerade nicht sichtbar sind. In einer typischen Anwendung mit mehreren Bildschirmen, die durch fünf oder sechs Ansichten rotiert, haben diese verborgenen Bildschirme bisher im Hintergrund weitergearbeitet und Ressourcen verbraucht, die der sichtbare Bildschirm gebraucht hätte. Jetzt halten sie still, bis sie tatsächlich angezeigt werden. Auf einer Peakboard Box, die ein anspruchsvolles Dashboard eine ganze Schicht lang flüssig halten muss, ist das genau die Art von Änderung, die wir bemerken, ohne je die Release Notes gelesen zu haben.

## STEP-Control für 3D-CAD-Modelle

Das ist das Hauptfeature von 4.4. Das neue Step-Control zeigt 3D-CAD-Modelle direkt in einer Peakboard-Anwendung an. Wir ziehen das Control einfach auf die Arbeitsfläche, verweisen auf eine STEP-Datei, und das Modell erscheint, dreh- und zoombar, direkt neben unseren Produktionskennzahlen. Wer Montageanleitungen, Wartungshandbücher oder Bildschirme für die Qualitätsprüfung baut, spart sich damit einen umständlichen Umweg. Statt eine Reihe statischer Bilder aus dem CAD-System zu exportieren und zu hoffen, dass niemand im nächsten Monat das Teil ändert, zeigen wir das echte Modell. Ein Werker am Montageplatz kann das Bauteil auf dem Bildschirm drehen und den Befestigungspunkt aus genau dem Winkel sehen, auf den es ihm ankommt.

![Animation des Peakboard Step-Controls mit drehbarem 3D-CAD-Modell eines Box-PCs neben einer Teileliste mit Visible und Active](/assets/2026-09-14/peakboard-step-control-3d-cad-model.gif)

## Der Data Debugger

Der Dialog Box Management enthält jetzt einen Data Debugger, mit dem wir die Daten einer laufenden Peakboard Box aus der Ferne untersuchen können. Das ist eines dieser Features, von denen wir nicht wussten, dass sie uns fehlen, bis wir sie hatten. Wenn ein Dashboard am anderen Ende der Fabrik eine Zahl anzeigt, die falsch aussieht, stellt sich immer dieselbe Frage: Liefert die Datenquelle falsche Werte, oder verarbeitet die Anwendung richtige Werte falsch? Um das zu beantworten, waren bisher ein Gang zur Box, eine Remote-Sitzung oder ein Neubau mit zusätzlicher Debug-Ausgabe nötig. Jetzt öffnen wir Box Management vom Schreibtisch aus, sehen uns die Daten so an, wie die Box sie gerade hält, und wissen innerhalb von Sekunden, auf welcher Seite des Zauns das Problem liegt.

![Animation des Dialogs Peakboard Box Settings mit Box-Liste, Reiter General und dem neuen Reiter Data debugger für Live-Daten](/assets/2026-09-14/peakboard-box-management-data-debugger.gif)

## Und noch viel mehr

Wie immer ist das Gesamtbild größer als die Highlights. 4.4 bringt außerdem einen Z-Index-Schieberegler, mit dem wir überlappende Controls bei gedrückter Alt-Taste neu anordnen können, die Möglichkeit, verwandte Controls über das Kontextmenü ineinander umzuwandeln, Deckkraft für Farbverläufe, eine Drag-and-Drop-Vorschau, die das echte Control statt eines schlichten Cursors zeigt, und ein Hub-Benutzerfeld in globalen Funktionen, das die E-Mail-Adresse des aufrufenden Benutzers in Skripten verfügbar macht. Die vollständige Liste steht in der [offiziellen Versionshistorie](https://help.peakboard.com/misc/en-version-history.html).
