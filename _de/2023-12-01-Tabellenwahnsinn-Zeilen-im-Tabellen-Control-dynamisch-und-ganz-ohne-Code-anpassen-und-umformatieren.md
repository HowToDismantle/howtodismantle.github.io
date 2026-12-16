---
title: "Tabellenzeilen in Peakboard dynamisch formatieren"
description: "Tabellen-Controls in Peakboard formatieren Zeilen zur Laufzeit. Im Event Datarow loaded färben wir Zeilen nach Priorität und ergänzen Icons per Bausteinen."
date: 2023-12-01 12:00:00 +0200
en_url: /basics/table-rows-formatting/
tags: bestpractice
image: /assets/2023-12-01/title.png
read_more_links:
  - name: Zahlenformatierung zerlegt
    url: /de/grundlagen/zahlenformat/
downloads:
  - name: TableRowFormatting.pbmx
    url: /assets/2023-12-01/TableRowFormatting.pbmx
redirect_from:
  - /de/Tabellenwahnsinn-Zeilen-im-Tabellen-Control-dynamisch-und-ganz-ohne-Code-anpassen-und-umformatieren.html
permalink: /de/grundlagen/tabellenzeilen-formatieren/
---
Ein Tabellen-Control in Peakboard löst für jede gezeichnete Zeile das Event Datarow loaded aus, und Bausteine in diesem Event können Farben der Zeile und angezeigten Zellinhalt ändern, ohne Code zu schreiben, etwa einen roten Hintergrund für Auslieferungen mit hoher Priorität. In diesem Artikel bereiten wir eine Liste von Auslieferungen vor, richten das Tabellen-Control ein und versehen schwere Auslieferungen mit einem Icon. Weitere Grundlagen liegen in unserem Ordner [Grundlagen](/de/grundlagen/).

Tabellen-Controls sind die am häufigsten verwendeten Controls, um tabellarische Daten anzuzeigen. Trotzdem sehen wir oft, dass Designer ihr Potenzial nicht voll ausschöpfen.

Tabellen-Controls lassen sich so anpassen, dass Endanwender die gesuchten Informationen so leicht wie möglich finden. Dieser Artikel zeigt Best Practices, um eine Tabellenzeile zur Laufzeit zu verändern und ihren Inhalt anzupassen.

In [unserem Beispiel](/assets/2023-12-01/TableRowFormatting.pbmx) verwenden wir eine Liste von Auslieferungen. So wollen wir die Daten in der Tabelle verändern:

1. Wenn die Spalte `Priority` einer Auslieferung auf `High` steht, soll die Zeile einen roten Hintergrund bekommen.

2. Wenn das Gewicht einer Lieferung über 3 kg liegt, soll neben dem Gewicht ein Bizeps-Symbol erscheinen, um den Endanwender darauf hinzuweisen, dass diese Lieferung besonders schwer ist.

![Peakboard-Tabellen-Control Outbound Deliveries mit orangen Zeilen bei Priorität High und Bizeps-Icon bei Gewichten über 3 kg](/assets/2023-12-01/060.png)

## Die Daten vorbereiten

Das Beispiel basiert auf einer einfachen CSV-Datei. Sie ist in der Projektdatei enthalten und zeigt einige Auslieferungen, unter anderem mit Name des Empfängers, Gewicht der Lieferung, Priorität usw.

![Peakboard-Dialog Edit CSV data für OutboundDeliveries.txt mit Vorschau von Kunde, Stadt, Gewicht, Paketanzahl und Priorität](/assets/2023-12-01/010.png)

Damit sich die Daten später leichter verarbeiten lassen, fügen wir der Datenquelle einen Dataflow hinzu. Wie im Screenshot zu sehen, ändern wir den Datentyp der Spalten `Weight` und `NumberOfPackages` auf `Number`. Das müssen wir manuell erledigen, weil jede Spalte einer CSV-Datei standardmäßig als String behandelt wird.

![Peakboard-Dataflow-Schritt Change column data type setzt Weight_kg_ und NumberOfPackages von String auf Number, Standard 0](/assets/2023-12-01/020.png)

## Das Tabellen-Control einrichten

Um unser Tabellen-Control hinzuzufügen, ziehen wir den Dataflow per Drag-and-drop auf die Arbeitsfläche und wählen ein Tabellen-Control. Damit es etwas schöner aussieht, passen wir die Spaltenbeschriftungen, die Spaltenbreiten und den Titel des Controls an.

Der wichtigste Teil ist das *Datarow loaded*-Event. Es wird zur Laufzeit jedes Mal ausgelöst, wenn eine Zeile auf die Arbeitsfläche gezeichnet wird. Nehmen wir an, unser Datensatz hat 10 Zeilen. Dann wird das Event 10-mal ausgelöst, einmal für jede Datenzeile.

Sämtliche Manipulationen lassen sich in diesem Event erledigen. Sie können Attribute wie die Zellfarbe oder sogar die angezeigten Datenwerte verändern. Sehen wir uns diese Manipulationen genauer an.

![Peakboard-Tabellen-Control Outbound Deliveries im Designer, im Eigenschaftsbereich ist das DataRow loaded event markiert](/assets/2023-12-01/030.png)

Im Event-Editor stehen für das *Datarow loaded*-Event mehrere Bausteine zur Verfügung. Angenommen, wir möchten den Inhalt der Spalte `Priority` der Datenzeile kennen, die gerade gezeichnet wird. Dann verwenden wir einfach den Baustein *Row value*.

Dieses Skript zeigt, wie man den Wert einer Spalte ermittelt und in einer If-Anweisung verwendet. Es prüft, ob die Priorität der Lieferung hoch ist, und ändert in diesem Fall die Hintergrundfarbe auf Rot.

![Peakboard Building Blocks: Ist Priority gleich High, wird der Zeilenhintergrund orange, markiert ist die Liste This Event](/assets/2023-12-01/040.png)

Dieses Skript zeigt, wie man die in einer Zelle angezeigten Daten verändert. Hier prüfen wir, ob der Inhalt der Gewichtsspalte größer als 3 kg ist. Falls ja, fügen wir ein Unicode-Zeichen für den angespannten Bizeps hinzu: 💪.

In Peakboard sind diese Unicode-Zeichen immer einfarbig. Wichtig: Wir verändern den Inhalt der Zelle in der Tabelle, nicht die eigentlichen Daten. Deshalb verwenden wir den Baustein *Set table cell*, um unseren angepassten Inhalt zu zeichnen.

![Peakboard Building Blocks mit zweitem if: Ist Weight_kg_ größer 3, wird der Zelltext in Spalte 2 Gewicht plus Bizeps-Icon](/assets/2023-12-01/050.png)

Hier ist das Endergebnis mit den roten Zeilen hoher Priorität und dem Muskel-Symbol:

![Peakboard-Tabellen-Control Outbound Deliveries mit orangen Zeilen bei Priorität High und Bizeps-Icon bei Gewichten über 3 kg](/assets/2023-12-01/060.png)

## Fazit

Dieser Artikel zeigt, wie einfach sich die Ausgabe eines Tabellen-Controls mit wenigen Klicks verändern lässt. Manchmal sind aber komplexere Anpassungen nötig, für die das Tabellen-Control nicht die passenden Möglichkeiten bietet. In diesem Fall ist es besser, ein "Styled List"-Control zu verwenden, in dem man das Design einer Beispielzeile festlegt und Regeln definiert, die dann auf jede Zeile angewendet werden.
