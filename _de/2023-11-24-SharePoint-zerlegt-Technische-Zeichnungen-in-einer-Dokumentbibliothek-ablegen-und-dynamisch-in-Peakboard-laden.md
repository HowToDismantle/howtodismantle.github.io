---
title: "Technische Zeichnungen aus einer SharePoint-Dokumentbibliothek laden"
seo_title: "Technische Zeichnungen aus SharePoint in Peakboard laden"
description: "Technische Zeichnungen als PDF in der Fertigung: Wir legen sie in einer SharePoint-Bibliothek ab und laden in Peakboard die passende Zeichnung zum Produkt."
date: 2023-11-24 12:00:00 +0200
en_url: /microsoft-365/sharepoint/document-library/
tags: bestpractice office365
image: /assets/2023-11-24/title.png
read_more_links:
  - name: Was ist eine Dokumentbibliothek? (Englisch)
    url: https://support.microsoft.com/en-us/office/what-is-a-document-library-3b5976dd-65cf-4c9e-bf5a-713c10ca2872
redirect_from:
  - /de/SharePoint-zerlegt-Technische-Zeichnungen-in-einer-Dokumentbibliothek-ablegen-und-dynamisch-in-Peakboard-laden.html
permalink: /de/microsoft-365/sharepoint/dokumentbibliothek/
---
Eine SharePoint-Dokumentbibliothek eignet sich gut, um technische Zeichnungen, Arbeitsanweisungen und Prüfanweisungen als PDF abzulegen, und Peakboard bindet sie als Cloud-Ressource ein und tauscht die Datei zur Laufzeit. In diesem Artikel verbinden wir eine Dokumentbibliothek mit einem Peakboard-Projekt und schreiben ein kurzes Skript, das die Zeichnung des Produkts zeigt, das der Werker auswählt. Weitere Artikel liegen in unserem Ordner [SharePoint](/de/microsoft-365/sharepoint/).

In Fabriken sehen wir oft Bildschirme, auf denen technische Zeichnungen der eigenen Produkte angezeigt werden. Am häufigsten ist das in der manuellen oder teilautomatisierten Fertigung und im Qualitätsmanagement der Fall.

Neben reinen technischen Zeichnungen werden auch andere unstrukturierte Daten angezeigt: Schritt-für-Schritt-Anleitungen, Prüfanweisungen für die Qualitätskontrolle und weitere Dokumentation. Das De-facto-Standardformat für all diese Dokumente ist PDF.

Dieser Artikel zeigt, wie sich diese PDFs in einer SharePoint-Dokumentbibliothek ablegen und im Peakboard Designer herunterladen lassen, um sie den Endanwendern anzuzeigen.

## Die SharePoint-Dokumentbibliothek

Der folgende Screenshot zeigt eine Standard-Dokumentbibliothek in einer typischen Office-365-Umgebung. Innerhalb der Bibliothek gibt es ein Unterverzeichnis namens "Current", das alle aktuellen Dokumente enthält. Die alten liegen in "Archive".

Nehmen wir an, unser Unternehmen stellt drei verschiedene Produkte her, P01 bis P03. Wir legen also für jedes Produkt eine technische Zeichnung an und benennen die PDF-Datei entsprechend. Die Datei `x.pdf` enthält nur ein rotes Kreuz und dient als Platzhalter für den Fall, dass keine sinnvollen Daten angezeigt werden.

![SharePoint-Dokumentbibliothek TechnicalDrawings mit Ordner Current, darin p01.pdf bis p03.pdf und x.pdf für Peakboard](/assets/2023-11-24/010.png)

## Das Peakboard-Projekt mit SharePoint verbinden

Nachdem wir ein neues Peakboard-Projekt angelegt haben, fügen wir dem Projekt eine neue Ressource hinzu (Rechtsklick auf Resources -> Cloud Resource -> SharePoint). Dafür ist eine Anmeldung mit dem O365-Konto nötig, und das Konto braucht ausreichende Berechtigungen für den Zugriff auf den Dokumentenspeicher.

In großen Organisationen mit vielen SharePoint-Sites oder OneDrive-Instanzen kann die hierarchische Ablage unübersichtlich werden. Wie im Screenshot zu sehen, findet sich die gewünschte Dokumentbibliothek, wenn man nur tief genug gräbt. Als Platzhalterdatei für das Projekt wählen wir `x.pdf`.

![Peakboard-Dialog Select file für eine SharePoint-Cloud-Ressource, geöffnet bis TechnicalDrawings, Current mit gewählter x.pdf](/assets/2023-11-24/020.png)

Jetzt ziehen wir die PDF-Ressource einfach per Drag-and-drop auf die Arbeitsfläche.

![Peakboard Designer, die SharePoint-Ressource x.pdf wird auf den Canvas gezogen und zeigt ein PDF mit rotem Kreuz](/assets/2023-11-24/030.png)

## Die Datenstruktur für das dynamische Laden aufbauen

Angenommen, der Werker soll das PDF aus einer Liste von Dokumentnummern auswählen können. Dafür legen wir im Project Explorer eine einfache Liste mit diesen Nummern als Datentyp "List" an.

![Peakboard-Listenvariable Products mit der String-Spalte ProductNr und den Werten P01, P02 und P03 für die Produktauswahl](/assets/2023-11-24/040.png)

Nun braucht der Anwender eine Möglichkeit, eine Produktnummer aus der Liste auszuwählen. Wir binden die Liste an eine Combobox, die wir über dem PDF-Control platzieren.

![Peakboard-Combobox mit Wert P01 über dem PDF-Control, ihre Datenquelle ist an Products, ProductNr gebunden](/assets/2023-11-24/050.png)

Damit wir die Combobox im Skript verwenden können, geben wir ihr einen passenden Namen.

![Peakboard-Combobox, Logic-Einstellungen mit aktivem Used in scripting, Control-Name MyCombo und Selection changed event](/assets/2023-11-24/060.png)

## Das Skript für das dynamische Laden

Die ganze Magie passiert im Event "Selection changed". Die Logik ist denkbar einfach:

1. Aus dem Wert der Combobox wird der Dateipfad des gewünschten PDFs relativ zum Stammverzeichnis der Dokumentbibliothek gebildet, zum Beispiel `"/Current/" + "p01" + ".pdf"`.
2. Die Quelle des PDF-Controls wird auf den neu gebildeten Dateipfad gesetzt.
3. Das löst einen Reload aus, und das PDF-Control lädt das Dokument aus SharePoint herunter und zeigt es an.

![Peakboard-Bausteine bilden FileName aus /current/, der Auswahl von MyCombo und .pdf und setzen die Quelle von MyPDFControl](/assets/2023-11-24/070.png)

Hier eine Animation des Ergebnisses. Jedes Mal, wenn sich der Wert in der Combobox ändert, wird der Reload ausgelöst und das PDF wechselt. Natürlich haben wir hier eine feste Liste von Produkten. In der Praxis könnte die Produktliste auch dynamisch aus einem ERP-System wie SAP kommen.

![Peakboard-App mit Combobox P01 und technischer Zeichnung als PDF aus SharePoint, die beim Produktwechsel neu geladen wird](/assets/2023-11-24/080.gif)

## Fazit

Dieser Artikel zeigt, wie einfach sich mit Peakboard unstrukturierte Daten wie technische Zeichnungen darstellen lassen. Eine SharePoint-Bibliothek ist nur eine von vielen Möglichkeiten, solche Dokumente abzulegen. Weitere gängige Wege sind freigegebene Verzeichnisse, Cloud-Speicher-Blobs, SAP und so weiter. Die Liste ist endlos, aber das Muster für die Peakboard-Seite ist immer ähnlich.
