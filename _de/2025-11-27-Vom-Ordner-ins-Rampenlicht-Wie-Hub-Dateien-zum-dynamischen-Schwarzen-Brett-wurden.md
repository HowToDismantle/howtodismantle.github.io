---
title: "Aushänge als PDF aus den Peakboard-Hub-Dateien anzeigen"
description: "Seit Peakboard 4.1 lädt die Hub-Dateien-Datenquelle Dateien aus Peakboard Hub. Wir bauen ein Schwarzes Brett, das die PDFs eines Hub-Ordners anzeigt."
date: 2025-11-27 00:00:00 +0000
en_url: /peakboard-hub/hub-files/bulletin-board/
tags: peakboardhub usecase
image: /assets/2025-11-27/title.png
image_header: /assets/2025-11-27/title.png
bg_alternative: true
read_more_links:
  - name: Vorlage für die Schwarzes-Brett-Anwendung (Englisch)
    url: https://templates.peakboard.com/Company_Information_PDF/en
redirect_from:
  - /de/Vom-Ordner-ins-Rampenlicht-Wie-Hub-Dateien-zum-dynamischen-Schwarzen-Brett-wurden.html
permalink: /de/peakboard-hub/hub-dateien/aushaenge/
---
Seit Peakboard 4.1 lädt eine Anwendung mit der Hub-Dateien-Datenquelle Dokumente direkt aus der Dateiverwaltung von Peakboard Hub, sodass neue PDFs auf dem Bildschirm erscheinen, sobald sie hochgeladen sind. In diesem Artikel bauen wir ein dynamisches Schwarzes Brett, das die PDFs eines Hub-Ordners auflistet und das angetippte öffnet. Weitere Artikel liegen in unserem Ordner [Hub-Dateien](/de/peakboard-hub/hub-dateien/).

Viele nutzen den Peakboard Hub schon länger als Dateiablage. Mit [Peakboard Version 4.1](/de/administration/releases/peakboard-4-1/) lassen sich Hub-Dateien jetzt auch direkt in Peakboard-Anwendungen verwenden, und zwar über die neue *Hub-Files-Datenquelle*. Das eröffnet eine ganze Reihe spannender Möglichkeiten.

In diesem Artikel zeigen wir, wie die neue Hub-Files-Datenquelle funktioniert. Dazu bauen wir eine dynamische Schwarzes-Brett-Anwendung, mit der sich Info-PDFs anzeigen lassen.

Wer direkt mitbauen möchte, kann die offizielle Peakboard-[Vorlage für das Schwarze Brett](https://templates.peakboard.com/Company_Information_PDF/en) herunterladen.

## Die PDFs in den Peakboard Hub laden

Im ersten Schritt laden wir unsere Info-PDFs in den Peakboard Hub hoch. Wir öffnen also den Peakboard Hub und klicken auf den Reiter *Files*. Dort legen wir einen neuen Ordner für die PDFs unseres Schwarzen Bretts an:
```
Template_Company_Information_PDF/
```

Als Nächstes legen wir in `Template_Company_Information_PDF/` Unterordner an, um die PDFs nach Kategorien zu gruppieren. Das sorgt für Ordnung und hat einen weiteren Vorteil: Unsere Peakboard-Anwendung kann daran erkennen, zu welcher Kategorie ein PDF gehört.

In unserer Demo-Anwendung gibt es drei PDF-Kategorien:
* Allgemeine Ankündigungen
* Kantinenpläne
* Schichtpläne

Wir legen also für jede PDF-Kategorie einen Unterordner an:
```
Template_Company_Information_PDF/
├── Announcements/
├── Lunch/
└── Shifts/
```

### Eine zweite Sprache

Nehmen wir nun an, wir arbeiten in einem zweisprachigen Betrieb, und zu allen PDFs gibt es auch eine deutsche Fassung. Die deutschen PDFs wollen wir ebenfalls im Peakboard Hub ablegen, damit unsere Schwarzes-Brett-Anwendung darauf zugreifen kann. Also bekommt jede PDF-Kategorie zusätzlich einen deutschen Unterordner:

```
Template_Company_Information_PDF/
├── Announcements/
├── Lunch/
├── Shifts/
├── Ankuendigungen/
├── Kantinenplan/
└── Schichtplan/
```

Der Einfachheit halber verwenden wir die deutschen PDFs in unserer Demo-Anwendung allerdings nicht.

### Die PDFs hinzufügen

Jetzt legen wir alle PDFs in die passenden Unterordner:
![Files-Seite im Peakboard Hub mit Unterordnern von Template_Company_Information_PDF und drei PDFs im Ordner Announcements](/assets/2025-11-27/peakboard-hub-category-folder-structure.png)

Bei der Benennung der PDFs halten wir uns an dieses Schema:
```
YYYY_MM_TITLE.pdf
```
So kann die Anwendung Datum und Titel jedes PDFs direkt aus dem Dateinamen ablesen.

## Die Peakboard-Anwendung erstellen

Jetzt geht es an die Peakboard-Anwendung.

### Eine Hub-Files-Datenquelle hinzufügen
Zuerst fügen wir eine Hub-Files-Datenquelle hinzu. Als *Path* der Datenquelle tragen wir den PDF-Hauptordner ein, den wir im Peakboard Hub angelegt haben, also `Template_Company_Information_PDF/`. Dann aktivieren wir *Check subfolders*, damit die Datenquelle auch alle Unterordner einbezieht, in denen die PDFs tatsächlich liegen.

![Peakboard-Hub-Files-Datenquelle Hub_PDF_Files mit Pfad /Template_Company_Information_PDF, Check subfolders und PDF-Vorschau](/assets/2025-11-27/peakboard-hub-files-data-source.png)


### Einen Dataflow hinzufügen

Als Nächstes erstellen wir einen Dataflow, der die Ausgabe der Datenquelle weiterverarbeitet. Mit dem Dataflow bereinigen wir die Daten, sortieren die Zeilen und ermitteln die Titel. So sieht der fertige Dataflow aus:

![Peakboard-Dataflow DF_PDF_Files mit Filter, Sort, Remove columns, Add column, Update column und Replace column text](/assets/2025-11-27/peakboard-data-flow-cleanup.png)

Die ersten Schritte des Dataflows sind recht einfach. (Wie sie funktionieren, zeigt die [Vorlage zum Herunterladen](https://templates.peakboard.com/Company_Information_PDF/en).) Wir springen deshalb direkt zu dem Schritt, in dem wir den Titel des PDFs aus dem Dateinamen gewinnen.

#### Den Titel ermitteln

Im Schritt *Update column* holen wir den Titel aus dem Dateinamen und schreiben ihn in die Spalte `Name`. Aus der Datei `2025-05-MyAnnouncement.pdf` wird so zum Beispiel `My Announcement`. Dafür kürzen wir Anfang und Ende des Dateinamens, um das Datum (`2025-05-`) und die Dateiendung (`.pdf`) zu entfernen. Mit einem `if`-Block prüfen wir dabei, ob der Dateiname überhaupt mit einem Datum beginnt. Fehlt das Datum, muss nur die Dateiendung entfernt werden.

![Peakboard-Schritt Update column für Name mit If-Block, der Datumspräfix und Endung .pdf aus dem Dateinamen entfernt](/assets/2025-11-27/peakboard-update-column-extract-month.png)


Das Ergebnis sind saubere, gut lesbare Titel:

![Vorschau des Peakboard-Dataflows nach Replace column text mit lesbaren Namen wie Lunch Week 22 und Christmas Charity Event](/assets/2025-11-27/peakboard-human-readable-file-names.png)

#### Dataflows für die Kategorien hinzufügen

Unterhalb des Haupt-Dataflows legen wir für jede PDF-Kategorie einen weiteren Dataflow an. Diese Dataflows filtern die Ausgabe des Haupt-Dataflows und liefern nur die Dateien ihrer jeweiligen Kategorie. In unserem Kantinen-Dataflow filtern wir zum Beispiel auf die Zeilen, bei denen die Spalte `Path` gleich `Lunch` ist.

![Peakboard-Dataflow DF_Lunch mit erweitertem Filter, Path enthält Lunch, die Vorschau zeigt Lunch Week 22 bis 25](/assets/2025-11-27/peakboard-lunch-data-flow-filter.png)

## Das Dashboard bauen

Jetzt bauen wir das Dashboard der Anwendung.

Im linken Bereich des Dashboards platzieren wir drei Styled Lists, die die verfügbaren PDFs der einzelnen Kategorien anzeigen - eine Styled List pro Kategorie. Als Datenquelle der Styled Lists wählen wir jeweils die Kategorie-Dataflows, die wir angelegt haben.

Im rechten Bereich des Dashboards fügen wir ein PDF-Control hinzu, das das ausgewählte PDF anzeigt. Als Standard-PDF setzen wir `placeholder.pdf`, eine leere PDF-Datei, die wir in unserem Hauptverzeichnis abgelegt haben. So wird anfangs nichts angezeigt.

![Peakboard-Designer-Arbeitsfläche mit Seitenleiste Company News für Shift plan, Lunch, Announcements und leerer PDF-Fläche](/assets/2025-11-27/peakboard-infoboard-layout-preview.png)

## Die Tapped-Events der Styled Lists behandeln

Zum Schluss kümmern wir uns um die Tapped-Events unserer Styled Lists. Angezeigt werden soll das PDF, auf das der Benutzer geklickt hat. Dazu öffnen wir für jede Styled List den Template-Editor und fügen ein Skript hinzu, das das PDF-Control auf das ausgewählte PDF umstellt.

Außerdem speichern wir den Index der Dokument-ID. Damit können wir die Farbe des PDF-Titels ändern und so kenntlich machen, welcher Eintrag ausgewählt ist. Das ist optional, aber eine schöne Komfortverbesserung.

![Peakboard-Tapped-Skript eines Vorlagen-Buttons setzt PDF_Viewer, VarS_Selected_DocumentID und VarN_Current_Index](/assets/2025-11-27/peakboard-tapped-event-conditional-formatting.png)

## Ergebnis

Bei Peakboard-Anwendungen, die mit Hub-Dateien arbeiten, lohnt es sich, die Dateien im Hub nach einem einheitlichen Schema zu benennen. So kann die Anwendung Metadaten direkt aus dem Dateinamen lesen, und auch die Pflege der Dateien wird deutlich einfacher.

So sieht die fertige Anwendung aus:
![Animiertes Peakboard-Infoboard Company News wechselt zwischen Schicht-, Speiseplan- und Ankündigungs-PDFs](/assets/2025-11-27/result.gif)
