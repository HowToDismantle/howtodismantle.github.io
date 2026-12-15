---
title: "Peakboard 4.2 im Überblick"
description: "Peakboard 4.2 bringt parametrisierte Dataflows, verschachtelte Styled Lists, Kameraeinbindung, OPC-UA-Funktionen und komplexe Knoten sowie mehr Leistung."
date: 2026-02-23 01:00:00 +0200
en_url: /administration/releases/peakboard-4-2/
tags: administration
image: /assets/2026-02-23/title.png
image_header: /assets/2026-02-23/title.png
bg_alternative: true
read_more_links:
  - name: Offizielle Versionshistorie (Englisch)
    url: https://help.peakboard.com/misc/en-version-history.html
  - name: Unendliche Präzision - Hochwertige UIs mit parametrisierten Dataflows und verschachtelten Styled Lists
    url: /de/Unendliche-Praezision-Hochwertige-UIs-mit-parametrisierten-Dataflows-und-verschachtelten-Styled-Lists.html
redirect_from:
  - /de/Das-Leben-das-Universum-und-der-ganze-Low-Code-Peakboard-4.2-ausgepackt.html
permalink: /de/administration/releases/peakboard-4-2/
---
Peakboard 4.2 bringt fünf wichtige Neuerungen: parametrisierte Dataflows, verschachtelte Styled Lists, die [Kameraeinbindung](/de/hardware/kameras/kamera-einbinden/) mit dem Video-Control, Leistungsverbesserungen sowie [OPC-UA](/de/opc-ua/)-Funktionen und komplexe Knoten. In diesem Artikel sehen wir uns an, wie sie funktionieren. Weitere Releases liegen in unserem Ordner [Releases](/de/administration/releases/).

Die lang erwartete [Peakboard Version 4.2](https://help.peakboard.com/misc/en-version-history.html) ist endlich da!

Werfen wir einen Blick auf die wichtigsten Neuerungen:

1. Parametrisierte Dataflows
1. Verschachtelte Styled Lists
1. Kameraintegration
1. Performance-Verbesserungen
1. OPC-UA-Funktionen und komplexe Nodes

Sehen wir uns an, wie diese Funktionen arbeiten!

## Parametrisierte Dataflows

Seit ihrer Einführung vor mehr als drei Jahren sind Dataflows das Werkzeug Nummer eins, um Daten aus ihrer ursprünglichen Form in die Form zu bringen, die für die Visualisierung oder Weiterverarbeitung gebraucht wird. Mit der neuen Version können wir parametrisierte Dataflows verwenden. Die Idee dahinter: Derselbe Dataflow wird immer wieder für unterschiedliche Aufgaben genutzt, solange sich die Abläufe ähneln und nur durch einen oder mehrere Parameter unterscheiden. [In diesem Artikel](/de/Unendliche-Praezision-Hochwertige-UIs-mit-parametrisierten-Dataflows-und-verschachtelten-Styled-Lists.html) haben wir ein schönes Beispiel besprochen, wie sich dieselbe Quelle mit nur einem einzigen Dataflow nach unterschiedlichen Parametern filtern lässt.

![Parametrisierter Dataflow im Peakboard Designer](/assets/2026-02-23/010.png)

## Verschachtelte Styled Lists

Viele treue Peakboard-Anwender haben sich eine bessere Möglichkeit gewünscht, Oberflächen für mehrdimensionale Daten zu bauen. Mit Version 4.2 sind verschachtelte Styled Lists jetzt Wirklichkeit. Wir können eine Styled List in die Vorlage einer anderen Styled List setzen und so vollständig dynamische Anwendungen im Stil eines Kanban-Boards erstellen. Die Daten für beide Dimensionen müssen also zur Designzeit noch nicht bekannt sein. Das funktioniert hervorragend im Zusammenspiel mit [parametrisierten Dataflows](/de/Unendliche-Praezision-Hochwertige-UIs-mit-parametrisierten-Dataflows-und-verschachtelten-Styled-Lists.html).

![Verschachtelte Styled Lists im Peakboard Designer](/assets/2026-02-23/020.png)

## Kameraintegration

Peakboard läuft immer häufiger auf gewöhnlichen Tablets statt auf fest montierten Touchscreens. Passend zu dieser Art der Nutzung können wir jetzt aus der Peakboard-Anwendung heraus auf die Kamera zugreifen. Die Einsatzmöglichkeiten sind vielfältig, etwa das Dokumentieren von Qualitätsproblemen. Selbst anspruchsvollere Szenarien wie Bilderkennung in Verbindung mit KI sind möglich. Die ersten Schritte, wie wir Kamerabilder abrufen, handhaben und verarbeiten, besprechen wir in [Mit eigenen Augen - Die Kameraintegration von Peakboard im Detail](/de/hardware/kameras/kamera-einbinden/).

## Performance-Verbesserungen

Gute Performance und eine ausgezeichnete Reaktionsfähigkeit gehören zu den wichtigsten Voraussetzungen für zufriedene Endanwender. Version 4.2 bringt zahlreiche Performance-Verbesserungen, sowohl für Anwender des Designers als auch für Endanwender. Das gilt besonders für große Anwendungen mit vielen verschiedenen Datenquellen und/oder einer hohen Aktualisierungsfrequenz. Die wichtigste Verbesserung ist, dass sich Aktualisierungen nicht mehr in einer Warteschlange stauen. Eine Aktualisierung wird also automatisch verworfen, wenn die Datenquelle bereits aktualisiert wird und schon eine weitere Aktualisierung in der Warteschlange steht. Die Runtime verhindert so automatisch, dass sich Aktualisierungen ansammeln und die Anwendung unnötig ausbremsen.

## OPC-UA-Funktionen und komplexe Nodes

In der OPC-UA-Welt haben wir es mit immer mehr komplexen Nodes zu tun, die eine Menge dynamischer Informationen transportieren können. Die neue Version bringt eine verbesserte Behandlung von Nodes, die auch komplexe und verschachtelte Nodes erlaubt. Daneben gibt es neue Building Blocks zum Aufrufen von OPC-UA-Funktionen, sodass dafür kein natives LUA-Coding mehr nötig ist. Beide fortgeschrittenen Techniken sind in den Artikeln [OPC UA für Fortgeschrittene - Funktionsaufrufe in Peakboard](/de/opc-ua/opc-ua-methoden/) und [OPC UA für Fortgeschrittene - Komplexe Nodes orchestrieren und verarbeiten](/de/opc-ua/opc-ua-datentypen/) zusammengefasst.
