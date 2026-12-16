---
title: "Zugdaten der Deutschen Bahn per API in Peakboard anzeigen"
description: "Eine Abfahrtstafel in Peakboard: Wir laden Abfahrten der Deutschen Bahn aus der offenen DBF-API und formatieren sie mit Dataflows und bedingter Formatierung."
date: 2025-05-28 03:00:00 +0200
en_url: /data-integration/rest-api/deutsche-bahn-api/
tags: api
image: /assets/2025-05-28/title.png
image_landscape: /assets/2025-05-28/title_landscape.png
bg_alternative: true
read_more_links:
  - name: DBF
    url: https://dbf.finalrewind.org/
downloads:
  - name: DBDepartures.pbmx
    url: /assets/2025-05-28/DBDepartures.pbmx
redirect_from:
  - /de/Zug-um-Zug-durch-die-API-Peakboard-trifft-die-Deutsche-Bahn.html
permalink: /de/datenintegration/rest-api/deutsche-bahn-api/
---
Die DBF-API ist eine inoffizielle Open-Source-API, die Ankunfts- und Abfahrtszeiten der Züge der Deutschen Bahn für jeden Bahnhof in Deutschland liefert. In diesem Artikel bauen wir damit eine Abfahrtstafel in Peakboard und zeigen, wie die Antwort der API mit Dataflows verarbeitet und Verspätungen mit bedingter Formatierung hervorgehoben werden. Weitere APIs liegen in unserem Ordner [REST API](/de/datenintegration/rest-api/).

In diesem Blog haben wir schon viele verschiedene APIs vorgestellt und erklärt, wie man sie in Peakboard nutzt. Heute sehen wir uns die [DBF-API](https://dbf.finalrewind.org) an. Das ist eine inoffizielle API, die die Ankunfts- und Abfahrtszeiten von Zügen in Deutschland liefert. Das Backend der API ist Open Source; mehr darüber findet sich im [GitHub-Repository](https://github.com/derf/db-fakedisplay).

Mit dieser API bauen wir eine Anwendung, die alle Zugabfahrten einer deutschen Stadt anzeigt, genau wie eine Abfahrtstafel im Bahnhof. Das übergeordnete Ziel dieses Artikels ist es zu zeigen, wie wir die Antwort einer API verarbeiten und eine formatierte Version der Daten darstellen, mit Dataflows und bedingter Formatierung.

## Der API-Aufruf

Der API-Endpunkt sieht so aus:
```url
https://dbf.finalrewind.org/<xxx>.json
```
Wir ersetzen `<xxx>` durch den Namen des Bahnhofs. Den richtigen Bahnhofsnamen finden wir über die Suche auf der [DBF-Website](https://dbf.finalrewind.org/):

![DBF-Stationssuche mit eingegebenem stuttgart und ausgewähltem Stuttgart Hbf, um den Stationsnamen für Peakboard zu ermitteln](/assets/2025-05-28/010.png)

Enthält der Bahnhofsname ein Leerzeichen, ersetzen wir es im Endpunkt durch `%20`. Der Endpunkt für den Stuttgarter Hauptbahnhof, "Stuttgart Hbf", sieht also so aus:
```url
https://dbf.finalrewind.org/Stuttgart%20Hbf.json
```

In Peakboard legen wir für unseren Endpunkt eine neue JSON-Datenquelle an. Den Bahnhofsnamen setzen wir dynamisch über eine Variable:

![Peakboard-JSON-Datenquelle Departures auf dbf.finalrewind.org mit per Code definiertem URL-Pfad und Vorschau der Züge](/assets/2025-05-28/020.png)

## Die Daten verarbeiten

Um die Daten der API zu verarbeiten, verwenden wir einen Dataflow. Zuerst filtern wir alle ausgefallenen Züge heraus, indem wir prüfen, ob die Spalte `isCancelled` gleich 0 ist:

![Peakboard-Dataflow DF_Departures mit Filter-Schritt, der nur Züge mit isCancelled gleich 0 behält und Ausfälle entfernt](/assets/2025-05-28/030.png)

Dann entfernen wir alle Spalten, die wir nicht brauchen. Außerdem benennen wir die letzte Spalte von "Unknown" in "train" um, weil sie die Namen der Züge enthält.

![Peakboard-Dataflow DF_Departures nach Remove columns und Rename column mit Ziel, Gleis, Abfahrtszeit und Zugnamen in train](/assets/2025-05-28/040.png)

Zum Schluss filtern wir alle Züge heraus, die keine planmäßige Abfahrtszeit haben. Dazu prüfen wir, ob die Spalte `scheduleDeparture` ungleich dem leeren String ist.

![Peakboard-Dataflow DF_Departures mit zweitem Filter-Schritt, der Zeilen mit leerem Wert in scheduledDeparture entfernt](/assets/2025-05-28/050.png)

## Die Anzeige bauen

Für die eigentliche Anzeige verwenden wir eine Styled List mit einigen Textboxen und Bildern. Mehr Details stecken im [PBMX](/assets/2025-05-28/DBDepartures.pbmx) zum Download.

![Peakboard-Designer-Styled-List Departures Stuttgart Hbf mit Datenquelle DF_Departures und Dialog Edit template für eine Zeile](/assets/2025-05-28/060.png)

Der größte Teil der Logik steckt in der bedingten Formatierung. Dieser Screenshot zeigt, wie wir für Fernzüge und Nahverkehrszüge unterschiedliche Symbole verwenden:

![Peakboard-Regel S in der bedingten Formatierung des Zugsymbols setzt Data / Resource auf S_Bahn_png, wenn Type gleich S ist](/assets/2025-05-28/070.png)

## Ergebnis

Der folgende Screenshot zeigt das fertige Ergebnis mit all den verschiedenen Farben und weiteren Funktionen zur Darstellung der Informationen. Ein schönes Beispiel dafür, wie sich Daten formatieren lassen, ohne eine einzige Zeile Code zu schreiben!

![Fertige Peakboard-Abfahrtstafel Departures Stuttgart Hbf mit Zeiten, Verspätungen, S-Bahn-Linienfarben, Zugsymbolen, Gleisen](/assets/2025-05-28/080.png)
