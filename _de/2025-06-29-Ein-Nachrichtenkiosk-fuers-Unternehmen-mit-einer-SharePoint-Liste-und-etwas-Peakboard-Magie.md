---
title: "Unternehmensnews mit einer SharePoint-Liste in Peakboard anzeigen"
seo_title: "Unternehmensnews aus SharePoint in Peakboard anzeigen"
description: "Ein Nachrichtenkiosk in Peakboard: News stehen mit formatiertem Text in einer SharePoint-Liste, Bilder in einer Bibliothek, Peakboard zeigt die neuesten."
date: 2025-06-29 00:00:00 +0000
en_url: /microsoft-365/sharepoint/company-newsstand/
tags: office365
image: /assets/2025-06-29/title.png
image_header: /assets/2025-06-29/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um Office 365
    url: /de/microsoft-365/
  - name: Mehr Schwung im Arbeitsalltag - Ein Continuous-Improvement-Board der nächsten Generation mit Office 365 To Do
    url: /de/microsoft-365/microsoft-to-do/
downloads:
  - name: CompanyNewsFromSharepoint.pbmx
    url: /assets/2025-06-29/CompanyNewsFromSharepoint.pbmx
redirect_from:
  - /de/Ein-Nachrichtenkiosk-fuers-Unternehmen-mit-einer-SharePoint-Liste-und-etwas-Peakboard-Magie.html
permalink: /de/microsoft-365/sharepoint/unternehmensnews/
---
Eine SharePoint-Liste ist ein einfaches Redaktionssystem für Unternehmensnews auf Bildschirmen in der Fertigung: Redakteure schreiben die Meldungen in die Liste, Bilder liegen in einer SharePoint-Dokumentbibliothek, und Peakboard zeigt die neuesten Einträge. In diesem Artikel richten wir SharePoint ein, verarbeiten formatierten Text und verbinden die Listeneinträge mit ihren Bildern in einer Peakboard-App. Weitere Artikel liegen in unserem Ordner [SharePoint](/de/microsoft-365/sharepoint/).

Office 365 dient in vielen Unternehmen als Daten-Backend für unterschiedliche Anwendungen.
In früheren Artikeln haben wir gezeigt, wie sich [Peakboard und Office-365-Apps](/de/microsoft-365/) kombinieren lassen. In diesem Artikel erklären wir, wie wir mit SharePoint-Listen eine Kiosk-Anwendung bauen, die die neuesten Unternehmensnachrichten anzeigt.

Vorab empfiehlt sich ein Blick in unseren [Leitfaden zu den Office-365-Datenquellen](/de/microsoft-365/office-365-datenquellen/). Der Authentifizierungsprozess hat seine Tücken, deshalb ist es wichtig, ihn zu verstehen.

Außerdem gibt es einen weiteren [Leitfaden zu SharePoint-Listen](/de/microsoft-365/sharepoint/listen-office-365-datenquelle/), der erklärt, wie SharePoint-Listen in Peakboard genutzt werden. Jener Artikel ist allgemeiner gehalten, während dieser Artikel die folgenden speziellen Themen behandelt:
* Wie wir mit formatiertem Rich Text umgehen.
* Wie wir strukturierte Daten aus einer SharePoint-Liste mit unstrukturierten Daten (etwa Bildern) aus einer SharePoint-Dokumentbibliothek kombinieren.

## Das große Ganze

Wir bauen eine Peakboard-Anwendung, die die neuesten Unternehmensnachrichten präsentiert. So sieht das fertige Ergebnis aus:

![Peakboard-Nachrichtenkiosk mit News-Liste links, Artikel Team Logistics Breaks Delivery Record und einem Lagerfoto](/assets/2025-06-29/010.png)

Auffällig ist:
* Links steht eine Liste der neuesten Nachrichtenartikel.
* In der Mitte steht ein vollständiger Artikel - der "aktive" Artikel.
* Rechts steht ein Bild zum aktiven Artikel.

Der aktive Artikel und das zugehörige Bild wechseln automatisch alle 10 Sekunden und gehen so reihum durch die Liste der Nachrichtenartikel. Läuft die Anwendung auf einem Touchscreen, können Benutzer einen Artikel auch von Hand auswählen.

Die Anwendung holt die Nachrichtenartikel aus einer SharePoint-Liste. Die Idee dahinter: Über diese SharePoint-Liste kann jeder die Nachrichtenartikel übernehmen und an anderer Stelle veröffentlichen. Zum Beispiel in einem Newsletter, einem Intranetportal oder einer Peakboard-Anwendung (entweder als Teil anderer Dashboards oder als eigenständiges Werkzeug).

Die Bilder holt die Anwendung aus einer SharePoint-Dokumentbibliothek.

## SharePoint konfigurieren

Das ist auf der SharePoint-Seite zu tun.

### Bilder ablegen

Im ersten Schritt legen wir eine Dokumentbibliothek an, in der die Bilder für unsere Nachrichtenartikel liegen. Eine Dokumentbibliothek ist wie eine normale SharePoint-Dateibibliothek - aber mit einer zusätzlichen Spalte: `Media ID`. Diese Spalte enthält einen String, der die Datei identifiziert (zum Beispiel einen Dateinamen). Wir brauchen diese Spalte, damit Admins ganz einfach ein Bild für ihren Nachrichtenartikel auswählen können.

![SharePoint-Dokumentbibliothek CompanyNewsMedia mit News-Bildern wie Logistics.jpg und ergänzter Spalte MediaID für Peakboard](/assets/2025-06-29/020.png)

### Nachrichtenartikel ablegen

Als Nächstes legen wir eine normale SharePoint-Liste für unsere Nachrichtenartikel an. Wir brauchen die folgenden Spalten:

| Spaltenname   | Spaltentyp             |
| ------------- | ---------------------- |
| `Title`       | Single line of text    |
| `Subtitle`    | Single line of text    |
| `ArticleText` | Multiple lines of text |
| `PublishDate` | Date and Time          |
| `Media`       | Lookup                 |

<!-- | `NewsType` | Choice | -->

![SharePoint-Einstellungen der Liste CompanyNews mit Spalten Title, Subtitle, ArticleText, PublishDate, Media für Peakboard](/assets/2025-06-29/030.png)

Beim Anlegen der Spalten sind zwei Dinge wichtig.

Erstens aktivieren wir für die Spalte `ArticleText` die Option [*Enhanced rich text* ](https://support.microsoft.com/en-us/office/edit-a-rich-text-list-column-6ba62e7e-ee63-4716-9f95-f626770c3fff). Damit unterstützen wir Artikel mit formatiertem Text, etwa Kursivschrift, Bilder oder Hyperlinks.

![SharePoint-Seite Edit Column für ArticleText, mehrzeiliger Text mit ausgewählter Option Enhanced rich text für Peakboard](/assets/2025-06-29/040.png)

Für die [Nachschlagespalte](https://support.microsoft.com/en-us/office/create-list-relationships-by-using-lookup-columns-80a3e0a6-8016-41fb-ad09-8bf16d490632) `Media` setzen wir als Quelle die Spalte `MediaID` unserer Bild-Dokumentbibliothek (`CompanyNewsMedia.MediaID`).

![SharePoint-Seite Edit Column für die Nachschlagespalte Media aus CompanyNewsMedia, Spalte MediaID, für Peakboard](/assets/2025-06-29/050.png)

Hier ist unsere Liste mit einigen Beispieldaten. Gut zu sehen ist der fett gedruckte Text, der möglich ist, weil wir *Enhanced rich text* aktiviert haben.

![SharePoint-Liste CompanyNews mit Beispielnachrichten, fettem Rich Text in ArticleText und Media-Links für Peakboard](/assets/2025-06-29/060.png)

## Die Peakboard-Anwendung bauen

Jetzt sehen wir uns die Peakboard-Seite an.

### Die Datenquelle für die Dokumentbibliothek anlegen

Zuerst legen wir eine SharePoint-Listen-Datenquelle an, die die Bilder aus unserer Dokumentbibliothek `CompanyNewsMedia` holt. Wir brauchen diese Datenquelle, um eine Lookup-ID in einen Dateinamen zu übersetzen.

![Peakboard-Dialog Edit SharePoint Lists data liest aus der SharePoint Library CompanyNewsMedia, Dateinamen in der Vorschau](/assets/2025-06-29/070.png)

### Die Datenquelle für die Nachrichtenartikel anlegen

Als Nächstes legen wir eine SharePoint-Listen-Datenquelle an, die die Nachrichtenartikel aus unserer SharePoint-Liste `CompanyNews` holt.

![Peakboard-Dialog Edit SharePoint Lists data für die Liste CompanyNews, Vorschau mit ArticleText-HTML und Media-Spalte mit IDs](/assets/2025-06-29/080.png)

Im Screenshot oben ist zu sehen, dass die Spalte `Media` die `ID` eines Bildes aus unserer Dokumentbibliothek enthält. Für sich allein ist das nicht brauchbar, denn es ist nur eine Ganzzahl. Deshalb müssen wir die `ID` in einen Dateinamen übersetzen.

Dafür legen wir einen Dataflow mit einem einzigen *Join*-Schritt an. Dieser Schritt verknüpft die Liste der Nachrichtenartikel mit der Liste der Bilder:

![Peakboard-Dataflow DF_CompanyNews mit LeftJoin auf CompanyNewsMedia, verknüpft wird die Spalte Media mit der Spalte id](/assets/2025-06-29/090.png)

Danach legen wir einen weiteren Dataflow an, der auf dem ersten aufbaut (die Ausgabe des ersten Dataflows ist also die Eingabe dieses Dataflows). Mit diesem Dataflow filtern wir die Liste so, dass nur der aktive Nachrichtenartikel übrig bleibt. Jedes Mal, wenn wir den aktiven Nachrichtenartikel brauchen, führen wir also diesen Dataflow aus.

![Peakboard-Dataflow DF_Selected_News auf Basis von DF_CompanyNews mit Filter-Schritt für Zeilen mit Selected gleich wahr](/assets/2025-06-29/100.png)

### Die Oberfläche bauen

Für die Liste der Nachrichtenartikel auf der linken Seite des Bildschirms fügen wir eine *Styled List* hinzu:

![Peakboard-Dialog Edit template der Styled List mit Datums- und Titeltextfeldern aus DF_CompanyNews und einem Button](/assets/2025-06-29/110.png)

Für das Bild zum aktiven Artikel auf der rechten Seite des Bildschirms fügen wir ein *Image-Control* hinzu. Dieses Image-Control bezieht sein Bild aus unserer Datenquelle für die Dokumentbibliothek. Außerdem legen wir ein Standardbild fest.

![Peakboard-Bild-Control ImageViewer mit der Office-365-Ressource Empty_jpg aus SharePoint als Standardbild rechts](/assets/2025-06-29/120.png)

### Den Artikelwechsel umsetzen

Zwei Bedingungen können dazu führen, dass der aktive Artikel wechselt:
1. Der 10-Sekunden-Timer läuft ab.
1. Der Benutzer tippt auf einen der Nachrichtenartikel.

Tritt eine der beiden ein, setzen wir die Variable `VarS_Selected_ID` auf die `ID` des neuen aktiven Artikels (des nächsten in der Liste oder desjenigen, auf den der Benutzer getippt hat). Außerdem laden wir die Datenquelle der Nachrichtenartikel neu, um den Dataflow auszulösen, der auf den aktiven Nachrichtenartikel filtert.

![Peakboard-Bausteine setzen die Variable VarS_Selected_ID auf die ID des angetippten Artikels und laden DF_CompanyNews neu](/assets/2025-06-29/130.png)

Das löst wiederum das Reload-Event des Dataflows aus. Um Nachrichtenartikel und Bild auf dem Bildschirm zu aktualisieren, legen wir deshalb ein Reload-Event für den Dataflow an.

Unser Reload-Event setzt den Text des Nachrichtenartikels und den Dateinamen des Bildes. Um die übrigen Elemente auf dem Bildschirm - Titel und Untertitel - müssen wir uns in diesem Reload-Event nicht kümmern. Titel und Untertitel aktualisieren sich nämlich per Datenbindung automatisch. Das manuelle Skript brauchen wir nur für den formatierten HTML-Text und die Bildquelle.

![Peakboard-Reload-Skript von DF_Selected_News setzt die ImageViewer-Quelle aus LinkFilename und den HTML-Artikeltext](/assets/2025-06-29/140.png)

## Ergebnis und Fazit

Einfache SharePoint-Listen und -Dokumente zu nutzen, ist leicht. In diesem Artikel haben wir aber einige raffiniertere Tricks gezeigt:
* Wie wir Listeneinträge mit Dateien kombinieren und diese Beziehung in Peakboard abbilden.
* Wie wir mit Rich-HTML-Text aus SharePoint umgehen.

![Peakboard-Nachrichtenkiosk wechselt durch SharePoint-News, hier Q2 Wellness Week mit formatiertem Text und einem Teamfoto](/assets/2025-06-29/result.gif)
