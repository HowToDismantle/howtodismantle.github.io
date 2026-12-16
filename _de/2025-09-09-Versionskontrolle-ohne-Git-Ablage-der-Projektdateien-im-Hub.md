---
title: "Versionskontrolle für Projektdateien im Peakboard Hub"
description: "Versionskontrolle ohne Git: Peakboard Hub speichert Anwendungen und Flows mit ihren Versionen. Wir speichern Projekte und verwalten Rechte und Deployment."
date: 2025-09-09 05:00:00 +0300
en_url: /administration/version-control/
tags: administration
image: /assets/2025-09-09/title.png
image_header: /assets/2025-09-09/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um Organisation & Administration
    url: /de/administration/
redirect_from:
  - /de/Versionskontrolle-ohne-Git-Ablage-der-Projektdateien-im-Hub.html
permalink: /de/administration/versionskontrolle/
---
Peakboard Hub bietet eine einfache Alternative zu Git für Peakboard-Anwendungen und Flows: Projekte werden im Hub gespeichert, jedes Speichern wird zu einer Version, und Berechtigungen legen fest, wer sie ändern und ausrollen darf. In diesem Artikel speichern und laden wir Projekte aus dem Designer, verwalten Projektdateien und Versionen im Hub und rollen von dort aus. Weitere Artikel liegen in unserem Ordner [Administration](/de/administration/).

Jede Peakboard-Anwendung und jeder Peakboard Flow ist ein Entwicklungsartefakt, das ordentlich verwaltet werden sollte. Dazu gehört, es zu dokumentieren und Änderungen mit einem Versionskontrollsystem nachzuverfolgen.

Was die Dokumentation angeht, bringt ein Peakboard-Projekt (eine Anwendung oder ein Flow) bereits eingebaute Möglichkeiten mit, etwa Beschreibungstexte und Kommentare, die sich an Controls und andere Teile des Projekts binden lassen.

Bei der Versionskontrolle ist die Sache dagegen etwas komplizierter...

## Was ist Versionskontrolle?

Ein [Versionskontrollsystem](https://about.gitlab.com/topics/version-control/) verfolgt sämtliche Änderungen an den Entwicklungsartefakten nach - vom Projektstart bis zur aktuellsten Version. Das bekannteste Versionskontrollsystem ist [Git](https://git-scm.com/). Git ist allerdings komplex und nicht ganz einfach zu bedienen. Zum Glück bietet Peakboard Hub eine einfache Alternative zu Git.

[Peakboard Hub](https://www.peakboard.com/en/product/peakboard-hub) ermöglicht eine schlanke und unkomplizierte Versionskontrolle für Peakboard-Projekte (sowohl Anwendungen als auch Flows). Den Hub gibt es online und on-prem. In diesem Artikel zeigen wir, wie wir Peakboard Hub für die Versionskontrolle unserer Peakboard-Projekte nutzen.

## Projekte im Peakboard Hub speichern

Normalerweise speichern wir unser Projekt im Peakboard Designer lokal auf dem eigenen Rechner. Um die Projekte mit Peakboard Hub zu versionieren, müssen wir sie lediglich stattdessen im Peakboard Hub speichern:

![Peakboard-Designer-Toolbar mit geöffnetem Speichern-Menü mit Save, Save as und der markierten Option Save to Peakboard Hub](/assets/2025-09-09/020.png)

Wir wählen einen Ordner im Peakboard Hub aus, in dem die Projektdatei abgelegt werden soll, und klicken auf *OK*:

![Peakboard-Designer-Dialog Select file mit ausgewähltem Hub-Ordner Misc Projects, seinen PBMX-Dateien und Dateiname My Project](/assets/2025-09-09/025.png)

Dadurch wird die Projektdatei (PBMX für Anwendungen, PFX für Flows) in den gewählten Ordner im Peakboard Hub hochgeladen und dort automatisch versioniert.

## Projekte aus dem Peakboard Hub laden

Um ein Projekt aus dem Peakboard Hub zu laden, klicken wir auf *Open from Peakboard Hub*:

![Peakboard-Designer-Toolbar mit aufgeklapptem Öffnen-Menü mit Open und der markierten Option Open from Peakboard Hub](/assets/2025-09-09/027.png)

## Projektdateien im Peakboard Hub verwalten

Um alle Projektdateien zu sehen, die wir in den Peakboard Hub hochgeladen haben, öffnen wir den Peakboard Hub und wechseln auf den Tab *Files*. Wir verwenden hier Peakboard Hub Online, mit der On-Prem-Version funktioniert es aber genauso.

![Reiter Files in Peakboard Hub Online mit geöffnetem Ordner Misc Projects und PBMX- und PBFX-Dateien samt Datum und Größe](/assets/2025-09-09/010.png)

Die Dateien lassen sich über Ordner beliebig organisieren. Denkbar ist zum Beispiel ein Ordner für Peakboard-Anwendungen, die in der Werkshalle laufen, und ein Ordner für Peakboard-Anwendungen, die im Büro laufen. Innerhalb dieser Ordner kann es weitere Unterordner geben, zum Beispiel `/office/sap/` für Peakboard-Apps mit SAP-Anbindung.


## Versionierung

Alle im Peakboard Hub gespeicherten Dateien werden automatisch versioniert. Um zu einer früheren Version einer Datei zurückzukehren, klicken wir mit der rechten Maustaste auf die Datei und wählen *Manage Versions*:

![Dateiliste im Peakboard Hub mit geöffnetem Kontextmenü von TemperatureFlow.pbfx und Mauszeiger auf Manage versions](/assets/2025-09-09/030.png)

Jede frühere Version der Datei lässt sich wiederherstellen:
![Peakboard-Hub-Dialog Manage versions für TemperatureFlow.pbfx mit datierten Versionen, Größen und Button Set active version](/assets/2025-09-09/040.png)

## Berechtigungen

Aus Sicherheitsgründen empfiehlt es sich, den Zugriff - vor allem den Schreibzugriff - auf möglichst wenige Benutzer zu beschränken. Die Berechtigungen lassen sich für einzelne Ordner und Benutzergruppen festlegen.

Im folgenden Screenshot konfigurieren wir die Berechtigungen für den Ordner `Misc Projects`. Alle dürfen die Dateien lesen und herunterladen, aber nur Entwickler dürfen in das Verzeichnis schreiben und Dateien ändern.

![Peakboard-Hub-Dialog Manage permissions für den Ordner Misc Projects, Default darf lesen, Developers lesen und schreiben](/assets/2025-09-09/050.png)

## Deployment

Eine Anwendung lässt sich direkt aus dem Peakboard Hub auf eine Peakboard Box deployen. Dazu klicken wir mit der rechten Maustaste auf die PBMX-Datei und wählen *Upload to box*. Voraussetzung ist, dass die Ziel-Box [mit dem Peakboard Hub verbunden](/de/peakboard-hub/peakboard-hub-online-boxen/) ist.

![Dateiliste im Peakboard Hub mit geöffnetem Kontextmenü von BeckhoffBoiler.pbmx und Mauszeiger auf dem Eintrag Upload to box](/assets/2025-09-09/060.png)

Der klassische Weg, Projekte aus dem Peakboard Designer auf die Box oder eine BYOD-Instanz zu deployen, steht aber natürlich weiterhin zur Verfügung.

## Fazit

Wir haben gesehen, wie sich die Dateiverwaltung von Peakboard Hub nutzen lässt, um Peakboard-Projektdateien zu speichern, zu organisieren und zu versionieren. Für Teams, die noch keinen Git-Workflow etabliert haben, ist das eine hervorragende, schlanke Option.

Git bietet allerdings auch Funktionen, die der Hub nicht nachbilden kann, etwa Pull Requests und weitere Entwicklungswerkzeuge, die über reines Speichern und Versionieren hinausgehen. Die Dateiverwaltung von Peakboard Hub eignet sich daher vor allem für kleine Teams, die die komplexeren Funktionen von Git nicht brauchen und einfach nur ihre Peakboard-Dateien unkompliziert ablegen und versionieren möchten.
