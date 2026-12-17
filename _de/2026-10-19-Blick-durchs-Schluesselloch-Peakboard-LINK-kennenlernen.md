---
title: "Peakboard LINK im ersten Überblick"
description: "Peakboard LINK führt Peakboard-Anwendungen auf dem Hub-Server aus und zeigt sie in jedem Browser. Wir laden eine App in den Hub und erklären Instanzen."
date: 2026-10-19 00:00:00 +0200
en_url: /peakboard-hub/peakboard-link/
tags: link peakboardhub
image: /assets/2026-10-19/title.png
image_header: /assets/2026-10-19/title.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um Peakboard LINK (Englisch)
    url: /category/link
  - name: Artikel rund um Peakboard Hub
    url: /de/peakboard-hub/
  - name: Offizielle Dokumentation zu Peakboard LINK (Englisch)
    url: https://help.peakboard.com/hub/en-hub_peakboard-link.html
redirect_from:
  - /de/Blick-durchs-Schluesselloch-Peakboard-LINK-kennenlernen.html
permalink: /de/peakboard-hub/peakboard-link/
---
Peakboard LINK ist Teil von Peakboard Hub und führt eine Peakboard-Anwendung auf dem Hub-Server statt auf einer Box aus, während Benutzer sie in jedem Webbrowser öffnen und bedienen. Jede bestehende Anwendung läuft ohne Änderungen als LINK. In diesem Artikel laden wir eine Anwendung in den Hub, öffnen sie über LINK und erklären, wie sich Instanzen von einer normalen Webanwendung unterscheiden.

Bisher brauchte jede Peakboard-Anwendung einen Ort, an dem sie läuft: eine physische Peakboard Box, die neben einem Bildschirm montiert ist, oder eine BYOD-Instanz, die auf einem Windows-Rechner installiert ist. Mit Peakboard LINK ändert sich das. LINK ist ein neuer Bestandteil von Peakboard Hub, der eine Peakboard-Anwendung komplett im Web hostet und ausführt. Die Anwendung läuft nicht mehr auf einer Box, sondern auf dem Peakboard-Hub-Server, und die Clients verbinden sich einfach mit einem beliebigen Browser, um sie zu nutzen. Und das ist keine reine Ansicht: Die Benutzer können mit der Anwendung genauso interagieren, wie sie es an einem Touchscreen vor einer Box tun würden.

Das Beste daran ist, dass LINK voll kompatibel mit allem ist, was wir bereits kennen. Es gibt keine spezielle Art von Anwendung, die wir dafür bauen müssten. Jede Peakboard-Anwendung kann auf einer klassischen Box, auf einer Peakboard-BYOD-Instanz oder als LINK im Web laufen, ohne dass auch nur eine Zeile Skript oder eine einzige Datenquelle geändert werden muss.

In diesem Artikel werfen wir einen ersten Blick auf Peakboard LINK und gehen durch, wie es sich verwenden lässt. Alle Details finden sich in der [offiziellen Dokumentation zu Peakboard LINK](https://help.peakboard.com/hub/en-hub_peakboard-link.html).

## Die Anwendung in den Hub bringen

Alles beginnt mit dem Dateisystem, das Peakboard Hub bereitstellt. Hier liegen unsere pbmx-Dateien. Es gibt zwei Wege, sie dorthin zu bringen: Wir können eine pbmx-Datei manuell über den Button "Upload application" im Bereich Files des Hubs hochladen, oder wir speichern die pbmx-Datei direkt aus dem Peakboard Designer in das Dateisystem des Hubs.

Sobald die pbmx-Datei im Hub liegt, lässt sich jede einzelne davon in eine LINK-Anwendung verwandeln. Wir öffnen einfach das Aktionsmenü neben der Datei und wählen "Run as Peakboard LINK".

![Bereich Files von Peakboard Hub mit dem Aktionsmenü einer pbmx-Datei und dem Eintrag Run as Peakboard LINK](/assets/2026-10-19/peakboard-hub-files-run-as-peakboard-link.png)

## Auf die LINK-Anwendung zugreifen

Nach dem Aktivieren von LINK erscheint die Anwendung im Bereich "Peakboard LINK" des Hubs. Hier sehen wir die laufende Instanz zusammen mit ihrer URL. Wer die Anwendung nutzen will, öffnet diesen Link einfach in einem Browser. Für den mobilen Zugriff gibt es zusätzlich einen QR-Code, sodass ein kurzer Scan mit einem Smartphone oder Tablet genügt, um dorthin zu gelangen.

![Bereich Peakboard LINK des Hubs mit der laufenden Instanz AGV Monitoring, ihrem QR-Code und ihrer URL](/assets/2026-10-19/peakboard-link-instance-url-qr-code.png)

Wenn wir den Link zum ersten Mal öffnen, erscheint die Anwendung allerdings nicht sofort. Stattdessen sehen wir einen Bildschirm, der uns mitteilt, dass dieser Bildschirm nicht lizenziert ist. Jeder Client, der eine Peakboard-LINK-Anwendung anzeigt, braucht eine Lizenz, und es gibt zwei Wege, eine zu bekommen: Entweder ist das Gerät selbst lizenziert, oder der Benutzer meldet sich mit einem Hub-Konto an, das eine Peakboard-LINK-Benutzerlizenz besitzt. Für die Gerätelizenzierung zeigt die Seite einen kurzen Screen-Code an, der das Gerät identifiziert.

![Peakboard-LINK-Seite This screen is not licensed mit Anleitung und Screen-Code links und Anmeldeformular für den Hub rechts](/assets/2026-10-19/peakboard-link-screen-not-licensed.png)

Um das Gerät zu lizenzieren, gehen wir zurück in den Bereich Peakboard LINK im Hub und klicken oben rechts auf die verfügbaren Gerätelizenzen. Der Dialog listet alle Geräte auf, die versucht haben, eine LINK-Anwendung zu öffnen. Wir finden unser Gerät anhand seines Screen-Codes und schalten seine Lizenz ein. Die Seite im Browser aktualisiert sich von selbst, und sobald die Lizenz zugewiesen ist, erscheint die Anwendung.

![Dialog Peakboard LINK devices im Hub mit 9 von 10 verfügbaren Gerätelizenzen und aktivierter License-Checkbox für Device 1](/assets/2026-10-19/peakboard-link-device-license-assignment.png)

Auch wenn unsere Hub-Instanz noch nicht lizenziert ist, können wir das sofort ausprobieren: Jeder Peakboard Hub bringt eine eingebaute LINK-Lizenz mit.

## Instanzen: Keine gewöhnliche Webanwendung

Eine Sache ist sehr wichtig zu verstehen: Eine LINK-Anwendung lässt sich nicht direkt mit einer gewöhnlichen Webanwendung vergleichen. In einer typischen Web-App führt jeder Browser seine eigene Kopie des Frontends aus, und jeder Benutzer hat seinen eigenen Zustand. LINK funktioniert anders. Die Peakboard-Anwendung läuft als Prozess auf dem Hub-Server, genau so, wie sie auf einer Box laufen würde, und der Browser zeigt nur an, was dieser Prozess rendert.

Das bedeutet: Wenn zwei Benutzer dieselbe Instanz öffnen, sehen sie immer exakt dasselbe Frontend. Interagiert ein Benutzer mit der Anwendung, wechselt er zum Beispiel den Bildschirm, tippt etwas in ein Textfeld oder wählt einen Eintrag in einer Liste aus, sieht der andere Benutzer diese Änderung sofort auch in seinem Browser. Beide schauen auf ein und dieselbe laufende Anwendung und arbeiten mit ihr.

Deshalb ist es notwendig, mehrere Instanzen derselben Anwendung zu starten, zum Beispiel eine Instanz pro Benutzer oder eine pro Gerät, das die App verwendet. Eine neue Instanz wird mit einem Klick auf "New Instance" neben der Anwendung angelegt. Jede Instanz läuft als eigener Prozess, bekommt ihre eigene URL und ihren eigenen QR-Code und kann unabhängig von allen anderen verwendet werden.

Der Screenshot unten zeigt zwei Anwendungen. Die erste, "AGV Monitoring", hat eine einzige Instanz. Bei der zweiten, "Daily Huddle Meetings", laufen zwei Instanzen. Für jede Anwendung und jede Instanz zeigt der Hub außerdem an, wie viele Clients gerade verbunden sind, sodass wir auf einen Blick sehen, ob jemand eine Instanz gerade benutzt.

![Bereich Peakboard LINK mit zwei Anwendungen, von denen eine zwei Instanzen ausführt, jede mit einem verbundenen Client](/assets/2026-10-19/peakboard-link-multiple-instances-connected-clients.png)

## Das Ergebnis

Der Screenshot unten zeigt die Anwendung "Daily Huddle Meetings" in einem gewöhnlichen Browser. Es ist eine echte Webanwendung: vollständig interaktiv, mit exakt demselben Look and Feel wie eine normale Peakboard-Anwendung auf einer Box.

![Dashboard Daily Huddle Meeting Inpatient Unit für Oktober 2026 als Peakboard LINK in Chrome, mit KPI-Kalendern und Diagrammen](/assets/2026-10-19/peakboard-link-application-in-browser.png)

Da wir nur einen Browser brauchen, können wir LINK-Anwendungen auf nahezu jedem Gerät nutzen, auch auf Geräten ohne Windows-Betriebssystem. iPads, Raspberry Pis, jede Art von günstigem Tablet oder sogar deutlich kleinere Geräte können jetzt eine Peakboard-Anwendung anzeigen und mit ihr interagieren.

## Fazit

Eine Sache müssen wir beim Bauen von Anwendungen für LINK immer im Hinterkopf behalten: Alle Anwendungsprozesse laufen auf dem Hub-Server. Jede Datenquelle muss also vom Server aus erreichbar sein, nicht unbedingt vom Client. Eine Datenbank, ein OPC UA Server oder ein SAP-System muss von der Maschine aus erreichbar sein, auf der Peakboard Hub läuft; ob das Gerät mit dem Browser sie erreichen kann, spielt überhaupt keine Rolle.

Das ist eine enorme Veränderung gegenüber der gewohnten Denkweise bei Peakboard-Anwendungen, die immer vollständig lokal auf der Box laufen. Mit LINK wandert die Box auf den Server, und der Bildschirm kann alles sein, was einen Browser hat.
