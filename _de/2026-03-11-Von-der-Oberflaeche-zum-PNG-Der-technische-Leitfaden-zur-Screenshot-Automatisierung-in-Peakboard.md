---
title: "Screenshots in Peakboard automatisch erstellen"
description: "Peakboard kann einen Screen oder ein einzelnes Control als PNG festhalten. Wir erstellen sie per Skript und speichern, versenden oder übergeben sie an eine API."
date: 2026-03-11 00:00:00 +0000
en_url: /ui-design/screenshot-automation/
tags: peakboardhub image
image: /assets/2026-03-11/title.png
image_header: /assets/2026-03-11/title.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um Bildverarbeitung (Englisch)
    url: /category/image
downloads:
  - name: ScreenshotDemo.pbmx
    url: /assets/2026-03-11/ScreenshotDemo.pbmx
redirect_from:
  - /de/Von-der-Oberflaeche-zum-PNG-Der-technische-Leitfaden-zur-Screenshot-Automatisierung-in-Peakboard.html
permalink: /de/ui-design/screenshots-automatisieren/
---
Eine Peakboard-Anwendung kann per Skript einen Screenshot des ganzen Screens oder eines einzelnen Controls erstellen und daraus ein PNG machen, etwa um den aktuellen Stand eines Diagramms per E-Mail zu versenden oder für die nächste Schichtbesprechung zu archivieren. In diesem Artikel bereiten wir die UI-Elemente vor, halten sie fest und speichern, versenden oder übergeben das Bild an einen API-Endpunkt. Weitere Artikel liegen in unserem Ordner [UI-Design](/de/ui-design/).

Peakboard ist dafür gemacht, dass Anwendungen vollständig auf einem physischen Bildschirm laufen, am besten auf einem Touchscreen. So arbeitet eine typische industrielle Anwendung auf Basis von Peakboard. Es kann aber Situationen geben, in denen der Bildschirm oder Teile davon über die aktuelle Anzeige hinaus festgehalten oder geteilt werden sollen. Typische Anwendungsfälle sind, jemanden per E-Mail zu benachrichtigen oder den aktuellen Stand eines Diagramms zu archivieren, um ihn am nächsten Tag zu besprechen, etwa in Shopfloor-Management-Prozessen. In diesem Artikel sehen wir uns an, wie wir aus der aktuellen Visualisierung einen Screenshot erzeugen und etwas damit anfangen - ihn speichern, versenden oder an einen API-Endpunkt schicken.

## Die UI-Elemente vorbereiten

Grundlage für unser Beispiel ist eines der offiziellen Templates: [Your dashboard for strategic warehouse management](https://templates.peakboard.com/Strategic-Logistics-Board/en). Die für diesen Artikel angepasste Version steht [hier](/assets/2026-03-11/ScreenshotDemo.pbmx) zum Download bereit. Wir haben ein paar kleine Änderungen vorgenommen, um zu zeigen, was mit Screenshots alles möglich ist. Sehen wir uns die Kachel in der Mitte des oberen Dashboard-Bereichs an, die die Reklamationsgründe anzeigt. Aus UI-Sicht besteht sie aus einem Diagramm und mehreren Textfeldern, die die Legende und die Beschriftungen des Diagramms bilden. Alle diese Elemente sind in einem einzigen Container namens `ComplaintReasonGroup` gruppiert. Normalerweise werden Gruppen verwendet, um Controls auf dem Bildschirm zu ordnen und sie gemeinsam zu sperren oder ein- und auszublenden. Diese Gruppe können wir später für unseren Screenshot nutzen. Außerdem brauchen wir ein Druckersymbol, das den Screenshot auslöst.

![Peakboard-Dashboard Warehouse Overview mit Tortendiagramm Complaint Reasons und der ComplaintReasonGroup im Explorer](/assets/2026-03-11/peakboard-dashboard-complaint-reasons.png)

## Licht - Kamera - Action

Sehen wir uns den Code hinter dem Button an. Auf der rechten Seite, im Baum der Bildschirmelemente, finden sich Blöcke für den Umgang mit Bildschirmgruppen. Wir verwenden den Block `Send Screenshot via Email`, um eine E-Mail zusammenzustellen und zu versenden. Der Screenshot wird zusammen mit dem angegebenen Text in den E-Mail-Text eingebettet.

![Peakboard-Block Send screenshot of ComplaintReasonGroup mit Empfänger, Betreff und Inhalt neben den Blöcken unter Groups](/assets/2026-03-11/peakboard-screenshot-email-block.png)

Und so sieht die versendete E-Mail am Ende aus.

![Empfangene E-Mail Latest Complaint Reasons mit dem Tortendiagramm aus Peakboard als eingebettetem Screenshot](/assets/2026-03-11/peakboard-email-screenshot-result.png)

## Was wir mit einem Screenshot anfangen können

Wie im Screenshot oben zu sehen, gibt es mehrere Möglichkeiten, Screenshots weiterzuverarbeiten:

- Den Screenshot per E-Mail versenden, entweder im E-Mail-Text oder als Anhang.
- Den Screenshot in der Dateiverwaltung des Peakboard Hub speichern.
- Den Screenshot in einer SharePoint-Dokumentbibliothek oder auf OneDrive speichern.
- Den Screenshot in einen Base64-String umwandeln, was nützlich ist, um ihn an einen API-Endpunkt zu übermitteln oder Workflows in externen Tools auszulösen.
