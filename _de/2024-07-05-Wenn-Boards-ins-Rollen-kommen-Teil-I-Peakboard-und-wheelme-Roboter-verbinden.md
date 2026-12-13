---
title: "wheel.me-Roboter mit Peakboard verbinden"
description: "wheel.me macht Paletten mit vier intelligenten Rädern zu autonomen Robotern. Wir verbinden Peakboard mit wheel.me und zeigen Etagen, Positionen und Roboter."
date: 2024-07-05 12:00:00 +0200
en_url: /hardware/robots/wheel-me/
tags: hardware
image: /assets/2024-07-05/title.png
read_more_links:
  - name: Wenn Boards ins Rollen kommen - Teil II - wheel.me-Roboter mit Peakboard navigieren
    url: /de/hardware/roboter/wheel-me-navigation/
  - name: Website von wheel.me (Englisch)
    url: https://www.wheel.me/
  - name: Peakboard-Extension für wheel.me (Englisch)
    url: https://templates.peakboard.com/extensions/Wheel-Me/en
downloads:
  - name: WheelMePlayground.pbmx
    url: /assets/2024-07-29/WheelMePlayground.pbmx
redirect_from:
  - /de/Wenn-Boards-ins-Rollen-kommen-Teil-I-Peakboard-und-wheelme-Roboter-verbinden.html
permalink: /de/hardware/roboter/wheel-me/
---
wheel.me baut autonome mobile Roboter aus vier intelligenten Rädern, die unter Paletten oder Trays montiert und von einer Software in der Cloud oder vor Ort gesteuert werden. In diesem Artikel verbinden wir Peakboard mit der wheel.me-Erweiterung mit dieser Software und lesen Etagen, Positionen und Roboter einer wheel.me-Umgebung aus.

[Wheel.me](https://www.wheel.me/) ist ein norwegisches Unternehmen mit einem revolutionären Konzept für den Bau autonomer Fahrzeuge. Verkauft wird eigentlich gar kein komplettes Fahrzeug, sondern vier intelligente Räder, die sich an alle möglichen Paletten oder andere Ladungsträger montieren lassen, um diese innerhalb einer Fabrik zu transportieren. Die Räder sind mit dem lokalen WLAN verbunden und kommunizieren mit einem Software-Backbone, der entweder auf AWS oder On-Premises gehostet wird.

Dieser Artikel zeigt, wie wir mit Peakboard eine Schnittstelle zum wheel.me-Backbone bauen. Wir sehen uns an, wie wir Informationen über die Umgebung abrufen, etwa die Stockwerke, Positionen und Roboter. Im [zweiten Teil zu diesem Thema](/de/hardware/roboter/wheel-me-navigation/) geht es dann darum, den Robotern Fahrbefehle zu bestimmten Positionen zu geben und eine interaktive Logik für die wheel.me-Umgebung zu bauen.

## Die Extension einrichten

Die wheel.me-API ist nicht allzu kompliziert und lässt sich direkt in Peakboard verwenden. Um uns das Leben leichter zu machen, nutzen wir aber die wheel.me-Extension, die im Extension-Menü zur Verfügung steht. Wie eine Extension installiert wird, erklärt die Dokumentation [Manage extensions](https://help.peakboard.com/data_sources/Extension/en-ManageExtension.html).

![Bild](/assets/2024-07-05/010.png)

Nach der Installation stehen drei Listen zur Verfügung:
* Eine für die Stockwerke
* Eine für die Positionen auf einem bestimmten Stockwerk
* Eine für die Roboter auf einem bestimmten Stockwerk

![Bild](/assets/2024-07-05/020.png)

Wir benötigen ein normales Benutzerkonto mit ausreichenden Berechtigungen für den Zugriff auf die API des wheel.me-Backbones. Alle drei Listen der Extension brauchen die Zugangsdaten (Benutzername und Passwort) sowie die Basis-URL, die üblicherweise die Form `https://XXX.wheelme-web.com/` hat. Wichtig: Die Basis-URL muss mit `/` enden.

Der folgende Screenshot zeigt die Liste "floors". Nachdem die Grunddaten eingetragen sind, können wir alle verfügbaren Stockwerke auflisten. Die ID des Stockwerks sollten wir uns merken, denn wir brauchen sie später für die Roboter.

![Bild](/assets/2024-07-05/030.png)

## Die Positionen abfragen

In unserer Beispielumgebung gibt es insgesamt sechs Positionen. Neben den fünf regulären Punkten gibt es noch einen Punkt zum Laden. Auf unserem Stockwerk befindet sich ein Roboter, und wie wir auf der Karte sehen, steht er auf der Position `WH1` und ist nach Norden ausgerichtet.

![Bild](/assets/2024-07-05/040.png)

Sehen wir uns die Ausgabe der Datenquelle "position" an. Wir müssen die ID des Stockwerks angeben, um festzulegen, welches Stockwerk wir abfragen wollen. In der Liste sehen wir alle Positionen aus dem Screenshot oben, zusammen mit Metadaten wie den physischen Koordinaten und dem aktuellen Zustand. Der Zustand ist entweder `Free` oder `Reserved`. Außerdem sehen wir, dass die Position `WH1` von einem Roboter belegt ist.

![Bild](/assets/2024-07-05/050.png)

## Die Roboter abfragen

Die Roboter-Datenquelle zeigt die dynamischen Aspekte des Geschehens. Wie im folgenden Screenshot zu sehen, müssen wir auch hier wieder die ID des Stockwerks angeben.

Zusätzlich können wir einen Filter auf den Namen setzen. Das kann wichtig sein, wenn sich mehrere Roboter auf dem Stockwerk befinden. Mit diesem Filter können wir dann sicherstellen, dass es für jede Datenquelle immer genau einen festen Roboter gibt. So kommen wir viel leichter an die Daten des gewünschten Roboters, weil wir ihn nicht erst in einer Liste suchen müssen, sondern einfach immer die erste Zeile der Datenquelle nehmen können.

Das gilt aber, wie gesagt, nur, wenn mehr als ein Roboter auf dem Stockwerk unterwegs ist.
Neben den physischen Koordinaten sehen wir auch den Zustand (etwa `Navigating` oder `Idle`) und den Modus (etwa `Autonmous` oder `manual`). Am wichtigsten sind die Ortsinformationen: die Position, zu der der Roboter gerade navigiert, und die Position, an der er sich aktuell befindet (jeweils mit ID und Namen der Position).

![Bild](/assets/2024-07-05/060.png)

## Ergebnis und Fazit

Die nötigen Metadaten und die Positionsdaten der Roboter abzurufen, ist nicht besonders kompliziert. Mit diesen Datenquellen lassen sich ganz einfach Peakboard-Anwendungen bauen, die Standort und Status von wheel.me-Robotern anzeigen.

Im [zweiten Teil dieses Artikels](/de/hardware/roboter/wheel-me-navigation/) lernen wir, wie wir dem Roboter Fahrbefehle zu bestimmten Positionen geben und eine Logik rund um Missionen aufbauen.
