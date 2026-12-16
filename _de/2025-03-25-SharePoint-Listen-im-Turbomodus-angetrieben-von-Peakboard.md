---
title: "SharePoint-Listen mit der Office-365-Datenquelle nutzen"
description: "SharePoint-Listen als Datenspeicher für Peakboard: Wir lesen Listeneinträge mit der Office-365-SharePoint-Datenquelle und schreiben neue und geänderte zurück."
date: 2025-03-25 00:00:00 +0000
en_url: /microsoft-365/sharepoint/lists-office-365-data-source/
tags: office365
image: /assets/2025-03-25/title.png
image_header: /assets/2025-03-25/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um Office 365
    url: /de/microsoft-365/
  - name: Mehr Schwung im Arbeitsalltag - Ein Continuous-Improvement-Board der nächsten Generation mit Office 365 To Do
    url: /de/microsoft-365/microsoft-to-do/
downloads:
  - name: Office365Sharepointlist.pbmx
    url: /assets/2025-03-25/Office365Sharepointlist.pbmx
redirect_from:
  - /de/SharePoint-Listen-im-Turbomodus-angetrieben-von-Peakboard.html
permalink: /de/microsoft-365/sharepoint/listen-office-365-datenquelle/
---
Mit der Office-365-SharePoint-Datenquelle liest eine Peakboard-Anwendung die Einträge einer SharePoint-Liste und schreibt neue oder geänderte Einträge zurück, damit wird die SharePoint-Liste zum einfachen Datenspeicher, den auch Power Automate und andere Microsoft-365-Werkzeuge nutzen. In diesem Artikel binden wir eine Liste an, zeigen ihre Einträge und bauen das Zurückschreiben. Weitere Artikel liegen in unserem Ordner [SharePoint](/de/microsoft-365/sharepoint/).

Mit dem ersten großen Update des Jahres 2025 hat das Peakboard-Entwicklerteam eine ganze Reihe neuer Office-365-Datenquellen hinzugefügt. Office 365 ist für viele Unternehmen als Backend immer wichtiger geworden, mit vielen unterschiedlichen Anwendungsfällen. Im heutigen Artikel sehen wir uns an, wie SharePoint-Listen aus Peakboard-Anwendungen gelesen und beschrieben werden. Weitere Beiträge finden sich unter unseren [Office-365-Artikeln](/de/microsoft-365/).

SharePoint-Listen können eine gute Wahl für die Datenhaltung sein, vor allem wenn die Daten innerhalb des Office-365-Ökosystems verwendet oder weiterverarbeitet werden (z. B. in Power Automate).

Alle Office-365-Datenquellen handhaben die Authentifizierung auf die gleiche Weise. Wie die Authentifizierung gegenüber dem Office-365-Backend funktioniert, beschreibt unser [Leitfaden für den Einstieg](/de/microsoft-365/office-365-datenquellen/).

Als Beispiel verwenden wir in diesem Artikel eine Issue-Tracker-Liste in SharePoint. In dieser Liste kann jeder Probleme in der Fabrik erfassen und verfolgen. Sie hat einen Titel und eine Beschreibung sowie einige interessantere Spalten:
* `Assigned To` - ein Verweis auf einen SharePoint-Benutzer.
* `Date Reported` - das Datum, an dem die Meldung erfasst wurde.
* `Status` - ein Status-String, der in SharePoint in ein Symbol umgewandelt wird.

In diesem Artikel erklären wir, wie all diese besonderen Spalten gelesen, verarbeitet und beschrieben werden.

![SharePoint-Liste Issue tracker mit Issue, Beschreibung, Priority, Status wie Blocked, Assigned to, Datum für Peakboard](/assets/2025-03-25/010.png)

## Die Datenquelle konfigurieren

Nach erfolgreicher Authentifizierung am Office-365-Backend geben wir über die Auswahlfelder den Namen unserer SharePoint-Site und SharePoint-Liste an. Unter diesen Auswahlfeldern gibt es die Option **Show user display name**. Darauf gehen wir später ein.

Die erste Spalte jeder SharePoint-Liste ist immer `ID`. Sie enthält eine eindeutige Nummer, die die Zeile repräsentiert. Die `ID` brauchen wir, um Daten zu ändern oder zu löschen.

![Peakboard-Dialog Edit SharePoint Lists data mit Dismantle Project Site, Issue tracker list und Show user display name](/assets/2025-03-25/020.png)

## Datumswerte

Die erste besondere Spalte ist `DateReported`. Das ursprüngliche Datumsformat hängt von den Spracheinstellungen der Site und der Benutzer ab (z. B. `1/30/2025 8:00:00 AM`).

Um das Datum in einem Control sauber zu formatieren, verwenden wir den Standard-Formatter von Peakboard. Peakboard erkennt das Datumsformat automatisch und kommt problemlos damit zurecht. Der folgende Screenshot zeigt ein deutsches Datumsformat in der Tabelle:

![Peakboard-Tabellenspalte DateReported zeigt die SharePoint-Datumswerte im deutschen Format, etwa 20.01.2025 und 08.01.2025](/assets/2025-03-25/030.png)

![Peakboard-Spalteneditor der Tabelle, im Format-Dropdown der Spalte DateReported ist Date dd.MM.yyyy ausgewählt](/assets/2025-03-25/035.png)

Dasselbe funktioniert beim Setzen eines Datums während der Anlage eines Datensatzes mit Building Blocks. Im folgenden Beispiel verwenden wir ein eher technisches Format (`YYYY-MM-DD`):

![Peakboard-Baustein add row für MyIssueTrackerList, bei dem DateReported auf den String 2025-02-28 gesetzt wird](/assets/2025-03-25/036.png)

## Verweise auf Benutzer

Spalten mit Verweisen auf SharePoint-Benutzer liefern standardmäßig einen großen JSON-String, der den Benutzer beschreibt. Dieser String enthält den Namen des Benutzers, seine E-Mail-Adresse und vieles mehr.

Wenn wir nur den Namen brauchen, können wir in unserer Datenquelle die Einstellung **Show user display name** aktivieren. Um weitere Attribute des Benutzers zu erhalten, deaktivieren wir die Einstellung. So sieht ein vollständiger JSON-String aus:

{% highlight json %}
{
  "@odata.etag": "\"e8212151-de65-49b5-a2b5-073d4963d2f0,6\"",
  "Title": "Walter White",
  "Name": "i:0#.f|membership|X@X.com",
  "EMail": "o365_test@peakboard.com",
  "SipAddress": "dismantlebot@XX.com",
  "IsSiteAdmin": false,
  "Deleted": false,
  "UserInfoHidden": false,
  "Picture": {
    "Description": "https://XX-my.sharepoint.com:443/User%20Photos/Profilbilder/5afad2cc-c72b-491a-8515-a062b91d514e_MThumb.jpg?t=63838484300",
    "Url": "https://XX-my.sharepoint.com:443/User%20Photos/Profilbilder/5afad2cc-c72b-491a-8515-a062b91d514e_MThumb.jpg?t=63838484300"
  },
  "JobTitle": "X",
  "FirstName": "Walter",
[...]
  "ContentTypeDisp": "Walter White"
}
{% endhighlight %}

Um an die gewünschten Informationen zu kommen, fügen wir in einem Dataflow den Transformationsschritt "Parse table data from JSON" hinzu. Der folgende Screenshot zeigt, wie der `FirstName` aus dem JSON-String extrahiert und in eine eigene Spalte geschrieben wird.

![Peakboard-Dataflow-Schritt Parse table from JSON auf Spalte Assignedto0 mit Pfad FirstName, der den Vornamen extrahiert](/assets/2025-03-25/040.png)

Um den Wert in einer SharePoint-Liste zu setzen, können wir die E-Mail-Adresse, den Anzeigenamen oder die interne ID der Person verwenden. In den meisten Fällen ist die E-Mail-Adresse der einfachste Weg:

![Peakboard-Baustein add row für MyIssueTrackerList, bei dem Assignedto0 auf die E-Mail-Adresse eines Benutzers gesetzt wird](/assets/2025-03-25/045.png)

## Spalten mit Symbolen und Funktionen

In unserer Beispielliste gibt es Spalten, die in Symbole umgewandelt werden oder andere Funktionen haben. Der Status-Wert `Blocked` färbt die Zeile in SharePoint rot.

![SharePoint-Liste mit Spalten Priority und Status, der Status Blocked färbt die Zeile rot, Beispiel für Peakboard](/assets/2025-03-25/050.png)

Intern sind diese Spalten einfache Strings, und die Peakboard-Datenquelle behandelt sie auch so. In der Tabellenausgabe von Peakboard haben sie daher keine Farbe und keine Formatierung:

![Peakboard-Datenquellenvorschau mit Priority und Status als einfache String-Spalten, etwa Normal, High, New, Blocked](/assets/2025-03-25/051.png)

Dasselbe Prinzip gilt beim Setzen des Inhalts. Der Wert muss exakt passen, damit auf der SharePoint-Seite die Umwandlung in Symbole oder andere Effekte ausgelöst werden.

![Peakboard-Bausteinparameter für add row mit Priority auf High, Status auf New und Title auf My Task für die SharePoint-Liste](/assets/2025-03-25/055.png)

## Fazit

Mit den neuen Datenquellen lassen sich SharePoint-Listen jetzt einfach lesen und ändern. Bei bestimmten Spaltentypen müssen wir die internen Prinzipien verstehen und richtig anwenden.
