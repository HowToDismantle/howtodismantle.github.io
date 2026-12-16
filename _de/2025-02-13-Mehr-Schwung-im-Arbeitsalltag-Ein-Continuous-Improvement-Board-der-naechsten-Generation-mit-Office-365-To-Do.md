---
title: "Microsoft To Do für eine KVP-Anwendung in Peakboard nutzen"
description: "Ein KVP-Board auf Basis von Microsoft To Do: Mit der Office-365-To-Do-Datenquelle legen Werker Verbesserungsaufgaben in Peakboard an und schließen sie ab."
date: 2025-02-13 03:00:00 +0200
en_url: /microsoft-365/microsoft-to-do/
tags: office365
image: /assets/2025-02-13/title.png
image_header: /assets/2025-02-13/title_landscape.png
read_more_links:
  - name: Artikel rund um Office 365
    url: /de/microsoft-365/
downloads:
  - name: FactoryCITaskTracking.pbmx
    url: /assets/2025-02-13/FactoryCITaskTracking.pbmx
redirect_from:
  - /de/Mehr-Schwung-im-Arbeitsalltag-Ein-Continuous-Improvement-Board-der-naechsten-Generation-mit-Office-365-To-Do.html
permalink: /de/microsoft-365/microsoft-to-do/
---
Microsoft To Do kann als Datenbasis für ein KVP-Board dienen, denn die Office-365-To-Do-Datenquelle in Peakboard liest und schreibt die Aufgaben einer To-Do-Liste mit wenigen Klicks. In diesem Artikel richten wir die Datenquelle ein und bauen ein Board, in dem Werker neue Verbesserungsaufgaben anlegen und bestehende als erledigt markieren. Die Authentifizierung erklärt unser [Überblick über die Office-365-Datenquellen](/de/microsoft-365/office-365-datenquellen/).

Mit den neuen Office-365-Datenquellen, die das Peakboard-Entwicklerteam Anfang 2025 eingeführt hat, lässt sich Microsoft To Do mit wenigen Klicks anbinden. In diesem Artikel richten wir die Office-365-To-Do-Datenquelle ein. Wir bauen ein typisches Board, auf dem Werker ihre täglichen Aufgaben rund um die Verbesserung der Produktionsprozesse verfolgen können - ein "Continuous Improvement (CI) Board".

In unserer Beispielanwendung kann der Anwender neue Aufgaben anlegen oder bestehende Aufgaben auf "erledigt" setzen. Als Daten-Backend dient eine To-Do-Liste in unserer Office-365-Umgebung.

Wie die Authentifizierung gegenüber dem Office-365-Backend funktioniert, ist im Artikel [Erste Schritte mit den neuen Office-365-Datenquellen](/de/microsoft-365/office-365-datenquellen/) beschrieben.

## Das Backend einrichten

Die Office-365-To-Do-Anwendung erreichen wir über [diesen Link](https://to-do.office.com/). Für unser CI-Board legen wir eine eigene CI-Liste an:

![Microsoft To Do mit der neuen Liste Factory CI voller Verbesserungsaufgaben mit Fälligkeitsdatum als Backend für Peakboard](/assets/2025-02-13/010.png)

## Die Datenquelle einrichten

Nachdem wir eine neue Instanz der To-Do-Datenquelle angelegt haben, [authentifizieren wir uns gegenüber dem Office-365-Konto](/de/microsoft-365/office-365-datenquellen/). Alle zugänglichen To-Do-Listen erscheinen dann in der Combobox.

Die To-Do-Liste selbst ist eine einfache Tabelle mit allen üblichen Attributen wie Titel, Beschreibung, Fälligkeitsdatum, Priorität, Status usw.

![Peakboard-Dialog Edit To Do data für MyTodoList mit autorisierter Multi-Tenant-Verbindung, Aufgabenliste Factory CI, Vorschau](/assets/2025-02-13/020.png)

Später wollen wir dem Anwender alle offenen Aufgaben unserer Liste anzeigen. Dazu legen wir einen einfachen Dataflow an, der nach Aufgaben mit dem Status `notStarted` filtert.

![Peakboard-Dataflow OpenTasks mit Filter-Schritt, dessen erweiterter Filter nur Aufgaben mit Status gleich notStarted behält](/assets/2025-02-13/030.png)

## Den Hauptbildschirm bauen

Für den Hauptbildschirm verwenden wir eine Styled List, um die Aufgaben darzustellen. Wir binden diese Liste an den Dataflow `OpenTasks`.

![Peakboard-Styled-List mit Datenquelle OpenTasks auf dem Los Pollos Hermanos Continuous Improvement Board mit Done-Buttons](/assets/2025-02-13/040.png)

Im Editor für die Listeneinträge wählen wir die Attribute aus, die angezeigt werden sollen. In unserem Fall fügen wir nur den Titel und das Fälligkeitsdatum hinzu. Außerdem platzieren wir einen Button auf dem Eintrag, mit dem der Anwender einen Listeneintrag auf "Done" setzen kann.

![Peakboard-Vorlageneditor der Styled List mit Textfeldern für Aufgabentitel, Due by und Fälligkeit sowie Done-Button](/assets/2025-02-13/050.png)

Sehen wir uns an, was hinter dem Button **Done** steckt. In den Building Blocks gibt es mehrere Blöcke, die Einträge einer To-Do-Liste bearbeiten. In unserem Fall setzen wir "task completed" auf true. Die ID der Aufgabe ist über das Menü erreichbar; sie bezieht sich auf die aktuelle Instanz des Styled-List-Eintrags. Wir verbinden also diese beiden Blöcke und fassen sie zu einem einzigen Befehl zusammen, gefolgt von einer Aktualisierung der Liste.

![Peakboard-Bausteine für den Done-Button setzen die To-Do-Aufgabe per Id des Styled-List-Eintrags auf erledigt, dann Reload](/assets/2025-02-13/060.png)

## Eine neue Aufgabe anlegen

Damit der Anwender eine neue Aufgabe anlegen kann, bauen wir einen neuen Bildschirm und lassen den Anwender zu diesem Bildschirm springen.

![Peakboard-Tapped-Skript des Buttons Create new Task öffnet mit dem Baustein show screen den Bildschirm NewTask](/assets/2025-02-13/070.png)

Der Bildschirm enthält Textboxen für Titel, Beschreibung und Fälligkeitsdatum der neuen Aufgabe.

![Peakboard-Bildschirm NewTask des Continuous-Improvement-Boards mit Go Back, Feldern Title, Description und Create Task](/assets/2025-02-13/080.png)

Werfen wir einen Blick auf die Building Blocks des Buttons **Create Task**. Der Button ruft eine Funktion auf, die von der To-Do-Datenquelle bereitgestellt wird. Nachdem die Aufgabe angelegt ist, aktualisieren wir die Datenquelle und springen zurück zum Übersichtsbildschirm.

![Peakboard-Bausteine legen aus txtTitle und txtDescription eine To-Do-Aufgabe an, laden MyTodoList neu und zeigen Overview](/assets/2025-02-13/090.png)

## Ergebnis

Dieses kurze Video zeigt das Endergebnis. Wir legen eine neue Aufgabe an und setzen sie anschließend auf erledigt.

![Peakboard-Continuous-Improvement-Board mit offenen To-Do-Aufgaben, eine neue Aufgabe wird angelegt und erledigt](/assets/2025-02-13/result.gif)
