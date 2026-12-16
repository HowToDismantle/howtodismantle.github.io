---
title: "CSV-Dateien dynamisch laden ohne festen Dateinamen"
description: "CSV-Dateien mit wechselnden Namen lassen sich in Peakboard dynamisch laden. Wir listen die Dateien, laden sie, verbinden die Daten und sichern die Reihenfolge."
date: 2024-02-21 12:00:00 +0200
en_url: /basics/dynamic-csv-loading/
tags: tutorial basics
image: /assets/2024-02-21/title.png
read_more_links:
  - name: Network-Files-Extension (Englisch)
    url: https://templates.peakboard.com/extensions/Network-Files/index
downloads:
  - name: ReadMultipleFilesFromUNCPath.pbmx
    url: /assets/2024-02-21/ReadMultipleFilesFromUNCPath.pbmx
redirect_from:
  - /de/Dynamisches-Laden-von-Dateien-gemeistert-CSV-Dateien-laden-ohne-ihre-Namen-zu-kennen.html
permalink: /de/grundlagen/csv-dynamisch-laden/
---
Wenn ein Gerät jede Stunde eine neue CSV-Datei mit Datum und Uhrzeit im Namen schreibt, kann Peakboard die Daten trotzdem laden: Es listet zuerst die Dateien im Ordner auf, lädt dann jede einzelne und verbindet sie zu einer Tabelle. In diesem Artikel bauen wir das für die Logs einer Klimaanlage und sorgen mit einem Dataflow zum Neuladen für die richtige Reihenfolge. Weitere Grundlagen liegen in unserem Ordner [Grundlagen](/de/grundlagen/).

Eine CSV-Datei mit Peakboard zu laden, ist einfach - dafür braucht es keinen eigenen Artikel. Was aber, wenn wir nicht genau wissen, welche Dateien geladen werden sollen, oder wenn die gesuchten Daten über mehrere Dateien verteilt sind? Genau dieses Problem lösen wir heute.

## Das Szenario

Angenommen, eine Klimaanlage schreibt alle paar Sekunden einen Log-Eintrag in eine CSV-Datei in einem freigegebenen Verzeichnis. Jeder Eintrag enthält einen Zeitstempel, die Temperatur und den Stromverbrauch.

So sieht der Inhalt der Log-Dateien aus:

![Klimaanlagen-Log ACLog 2023-09-16 1700.csv im Texteditor mit den Spalten TS, Temperature und Power für Peakboard](/assets/2024-02-21/020.png)

Der Haken: Die Klimaanlage beginnt jede Stunde eine neue Log-Datei und gibt ihr einen dynamischen Namen, der das aktuelle Datum und die Uhrzeit enthält. Im Lauf des Tages liegen also mehrere Log-Dateien im Verzeichnis, etwa so:

![Netzwerkordner ACLogs mit stündlichen CSV-Dateien ACLog 2023-09-16 1200 bis 1700, die Peakboard dynamisch laden soll](/assets/2024-02-21/010.png)

Nehmen wir nun an, wir möchten eine Liste aller Log-Einträge der letzten 60 Minuten erhalten. Diese Einträge verteilen sich fast immer auf zwei Log-Dateien. (Die einzige Ausnahme ist, wenn die Uhrzeit genau `XX:00:00` ist.)

Wir müssen also aus zwei Log-Dateien lesen: der aktuellen und der vorherigen.

## Der Plan

Wir gehen in folgenden Schritten vor:

1. Alle Log-Dateien im freigegebenen Verzeichnis auflisten und absteigend nach Namen sortieren, sodass die aktuelle Log-Datei an erster und die vorherige an zweiter Stelle steht.
2. Alle Log-Einträge aus der aktuellen Log-Datei laden.
3. Alle Log-Einträge aus der vorherigen Log-Datei laden.
4. Die Daten der beiden Log-Dateien zusammenführen und das Ergebnis absteigend nach Zeitstempel sortieren.

## Die verfügbaren Dateien laden

Damit Peakboard alle Log-Dateien im freigegebenen Verzeichnis abfragen kann, installieren wir die [Network-Files-Extension](https://templates.peakboard.com/extensions/Network-Files/index).

![Peakboard-Dialog Manage extensions, markiert ist die installierte Erweiterung Network Files neben Microsoft Graph API](/assets/2024-02-21/030.png)

Die Konfiguration der Netzwerk-Dateiliste benötigt die Zugangsdaten für den Ordner (Domäne, Benutzername und Passwort) sowie den eigentlichen UNC-Pfad.

Wir lösen das Laden der Daten aus, um zu prüfen, ob alles funktioniert.

![Peakboard-Custom-List MyFileList aus Network Files mit Domain, User, Password, UNCFolder und Vorschau von sechs ACLog-Dateien](/assets/2024-02-21/040.png)

Jetzt müssen wir dafür sorgen, dass die Dateiliste richtig sortiert ist. Dazu fügen wir der Datenquelle einen Dataflow hinzu. Der Dataflow hat nur einen einzigen Schritt, der die Liste absteigend sortiert.

![Peakboard-Dataflow ReorderFiles mit Sort-Schritt, der die Spalte Name absteigend sortiert, ACLog 1700.csv steht ganz oben](/assets/2024-02-21/050.png)

## Die Datenquellen einrichten

Wir brauchen zwei CSV-Datenquellen, die sich sehr ähnlich sehen. Die erste, `ACListCurrent`, verwendet dieselben Zugangsdaten wie die Netzwerk-Dateiliste.

Der Trick besteht darin, keinen statischen Dateinamen zu verwenden, sondern ein einzeiliges LUA-Skript. Dieses Skript holt den Dateinamen von Position 0 aus dem Dataflow `ReorderFiles`, den wir im letzten Schritt angelegt haben.

![Peakboard-Dialog Edit CSV data für ACListCurrent im lokalen Netzwerk, das Pfad-Skript liefert Path aus ReorderFiles Zeile 0](/assets/2024-02-21/060.png)

Für die Datenquelle `ACListLast` machen wir dasselbe, verweisen aber auf Position 1, also den zweiten Eintrag der Dateiliste.

![Peakboard-CSV-Datenquelle ACListLast, der Skripteditor liefert Path aus Zeile 1 von ReorderFiles für die Datei der Vorstunde](/assets/2024-02-21/070.png)

## Die Datenquellen zusammenführen

Im nächsten Schritt führen wir die Datenquellen aus den letzten beiden Schritten zusammen.
Das erledigen wir mit einem Dataflow unterhalb der Datenquelle `ACListLast`. Der erste Schritt verbindet `ACListLast` mit `ACListCurrent`. In der Datenbank-Terminologie würde man das einen "Union Join" nennen.

![Peakboard-Dataflow JoinACLists unter ACListLast mit Union-Schritt, im Union-Dialog ist ACListCurrent als Other list gewählt](/assets/2024-02-21/080.png)

Nach dem Zusammenführen sortieren wir die Daten absteigend nach der Zeitstempel-Spalte `TS`. So stehen die neuesten Einträge oben.

![Peakboard-Dialog Sort Columns im Dataflow JoinACLists sortiert die Zeitstempelspalte TS nach dem Union absteigend](/assets/2024-02-21/090.png)

## Die richtige Reihenfolge mit einem Reload Flow sicherstellen

Für das korrekte Endergebnis müssen wir sicherstellen, dass die oben beschriebenen Schritte in der richtigen Reihenfolge ablaufen. Es ergibt zum Beispiel keinen Sinn, eine Datei zu laden, bevor wir über die Netzwerk-Dateiliste wissen, welche Datei geladen werden soll.

Um die richtige Reihenfolge zu garantieren, verwenden wir einen Reload Flow. So werden die Dataflows nicht unabhängig voneinander ausgelöst, sondern über den Reload Flow. Dazu setzen wir den **Reload state** auf **On reload flow**.

![Reload-Bereich einer Peakboard-Datenquelle mit Reload state On Reload Flow und MasterFlow als ausgelöstem Reload-Flow](/assets/2024-02-21/095.png)

Im Design des Reload Flows (nennen wir ihn `MasterFlow`) legen wir fest, dass alles in dieser Reihenfolge passiert:

1. Die Dateiliste wird ausgeführt.
2. Die Datenquellen, die die Dateien lesen, werden neu geladen.

Die Dataflows unterhalb einer Datenquelle werden automatisch als Teil der ursprünglichen Datenquelle ausgelöst. Deshalb ist nur die Datenquelle Teil von `MasterFlow`, nicht aber die Dataflows.

![Peakboard-Dialog Manage reload flows für MasterFlow, ausgelöst von MyFileList alle 90 s, lädt ACListCurrent und ACListLast](/assets/2024-02-21/100.png)

## Ergebnis und Fazit

Der folgende Screenshot zeigt das Ergebnis des beschriebenen Ablaufs. Die erste Tabelle oben links zeigt die Liste der Log-Dateien, absteigend nach Datum sortiert. Darunter steht der Inhalt der beiden ausgewählten Log-Dateien (der aktuellen und der vorherigen).

Rechts ist das endgültige Ergebnis zu sehen, das Einträge aus beiden Stunden enthält - ab 17:00 Uhr (aus der aktuellen Log-Datei) und ab 16:00 Uhr (aus der vorherigen Log-Datei).

![Peakboard-Board mit den Tabellen Sorted File List, Current ACList und ACListLast sowie Final List von 17:01 bis 16:58](/assets/2024-02-21/110.png)
