---
title: "Peakboard auf dem Handheld SCORPION 6X V2 nutzen"
description: "Der SCORPION 6X V2 ist ein robuster Windows-Handheld mit 6-Zoll-Display. Wir installieren Peakboard BYOD und gestalten Apps für sein schmales Hochformat."
date: 2026-03-03 00:00:00 +0000
en_url: /hardware/scorpion-6x-handheld/
tags: hardware
image: /assets/2026-03-03/title.png
image_header: /assets/2026-03-03/title.png
bg_alternative: true
read_more_links:
  - name: Offizielle Website des SCORPION 6X V2
    url: https://www.scorpion-rugged.de/6-modelle/scorpion-6x-v2-windows/
  - name: Peakboard BYOD - Der Einsteigerleitfaden für die BYOD-Einrichtung
    url: /de/administration/byod/einrichtung/
  - name: Barcode Scanner Extension (Englisch)
    url: https://templates.peakboard.com/extensions/barcode-scanner/en
  - name: Treiber für den Barcode-Scanner (Englisch)
    url: https://sps-support.honeywell.com/s/article/Where-to-download-the-latest-HSM-USB-Serial-Driver?tabset-3dec3=2
  - name: Artikel rund um Hardware
    url: /de/hardware/
downloads:
  - name: PeakboardWorksMaintenance.pbmx
    url: /assets/2026-03-03/PeakboardWorksMaintenance.pbmx
redirect_from:
  - /de/Peakboard-im-Taschenformat-Den-robusten-Handheld-SCORPION-6X-V2-in-eine-mobile-Leitzentrale-verwandeln.html
permalink: /de/hardware/scorpion-6x-handheld/
---
Der SCORPION 6X V2 ist ein robuster Handheld für die Industrie, auf dem Windows läuft, sodass er Peakboard-Anwendungen ausführt, sobald die Peakboard-BYOD-Runtime installiert ist. In diesem Artikel richten wir das Gerät ein und zeigen, wie Anwendungen für sein schmales Hochformat-Display mit 700 x 1600 Pixeln gestaltet werden, damit es zur mobilen Leitstelle wird.

Der [SCORPION 6X V2](https://www.scorpion-rugged.de/6-modelle/scorpion-6x-v2-windows/) ist ein robuster Handheld für industrielle Umgebungen. Das kompakte und doch leistungsstarke Gerät hat ein 6-Zoll-Display, eine widerstandsfähige Bauweise, die Stürze und raue Bedingungen wegsteckt, und eine beeindruckende Akkulaufzeit. Besonders interessant für Peakboard ist, dass er unter Windows läuft und sich damit hervorragend für Peakboard-Anwendungen eignet. Peakboard ist allerdings nicht vorinstalliert. Damit der SCORPION 6X V2 mit Peakboard läuft, installieren wir [Peakboard BYOD](/de/administration/byod/einrichtung/) (Bring Your Own Device). So wird der Handheld zu einer leistungsfähigen mobilen Leitzentrale.

## Bildschirmauflösung und Layout

Beim Entwurf von Peakboard-Anwendungen für den SCORPION 6X V2 ist die Bildschirmauflösung ein entscheidender Faktor. Das Display des Geräts hat eine Auflösung von **700x1600 Pixeln**. Dieses schmale Hochformat unterscheidet sich deutlich von klassischen Dashboard-Bildschirmen, die Anwendungen müssen also entsprechend gestaltet werden. Die folgenden Bilder zeigen, wie Inhalte angeordnet werden sollten, um die vertikale Bildschirmfläche bestmöglich zu nutzen:

![Kontextmenü Screens im Peakboard Designer mit den Optionen Add screen, Edit screen size und Paste zum Anpassen der Auflösung](/assets/2026-03-03/screen-resolution-landscape.png)

![Peakboard-Dialog Edit screen resolution mit Breite 700 und Höhe 1600, passend zum Hochformat-Display des SCORPION 6X V2](/assets/2026-03-03/screen-resolution-portrait.png)

![Peakboard Designer im Designmodus mit schmalem Hochformat-Screen Wartungsprotokoll und blauen Buttons für den SCORPION 6X V2](/assets/2026-03-03/peakboard-designer-design-mode.png)

Der Screenshot oben zeigt den Bildschirm des SCORPION 6X V2 im Designmodus des Peakboard Designer. Diese Ansicht hilft dabei, das Layout der Anwendung auf die besondere Auflösung und Ausrichtung des Geräts abzustimmen.

Wenn wir diese Abmessungen schon beim Entwurf berücksichtigen, entstehen Anwendungen, die auf dem Handheld sauber aussehen und sich leicht bedienen lassen.

## Den integrierten Barcode-Scanner nutzen

Eine der stärksten Funktionen des SCORPION 6X V2 ist sein integrierter Barcode-Scanner. Er eröffnet spannende Anwendungsfälle in Lagerverwaltung, Bestandsführung und Qualitätskontrolle.


Bevor wir den Scanner nutzen können, müssen wir ihn aktivieren und den Treiber installieren, der [hier](https://sps-support.honeywell.com/s/article/Where-to-download-the-latest-HSM-USB-Serial-Driver?tabset-3dec3=2) zu finden ist. Nach der Einrichtung im Admin-Modus scannen wir den folgenden Barcode, um die Konfiguration abzuschließen. Nach einem Neustart des Geräts ist der Scanner einsatzbereit.

![Konfigurations-Barcode für den Scanner des SCORPION 6X V2, der die Einrichtung für Peakboard-Anwendungen abschließt](/assets/2026-03-03/barcode.png)

Um diese Hardware zu nutzen, gibt es für Peakboard die [Barcode Scanner Extension](https://templates.peakboard.com/extensions/barcode-scanner/en). Die Extension bindet den Scanner des Geräts nahtlos in die Anwendung ein, sodass Benutzer Barcodes mit einem einzigen Klick erfassen können.

![Peakboard-Dialog Add data source unter Extensions mit markierter Kachel Barcode Scanner und geöffneter Option Scanner Data](/assets/2026-03-03/barcode-extension-setup.png)

![Peakboard-Datendialog des Barcode-Scanners mit seriellem Port COM8, Baudrate 9600 sowie Parität und Stoppbits](/assets/2026-03-03/barcode-scanning-workflow.png)

Ist die Extension installiert und der Anwendung hinzugefügt, ist das Erfassen von Barcode-Daten ganz einfach. Benutzer lösen den Scanner aus, und das Ergebnis landet automatisch in der Logik der Anwendung. Das ermöglicht schnelle Dateneingabe und Entscheidungen in Echtzeit direkt auf dem Shopfloor.

Bei jedem Scan wird der gescannte Wert im Refreshed-Event verarbeitet. Danach steht er für die Building Blocks zur Verfügung, sodass wir abhängig vom gescannten Wert Abläufe anstoßen, Datenquellen aktualisieren oder die Oberfläche anpassen können:

![Refreshed-Skript der Scanner-Datenquelle in Peakboard: Ein if-Block prüft den Scanwert und zeigt den Screen InfoCockpit](/assets/2026-03-03/barcode-refreshed-event-handler.png)

## Anwendungsfall Maschineninstandhaltung

Sehen wir uns an einem praktischen Beispiel an, wie der SCORPION 6X V2 die Arbeit vor Ort verändern kann. Einer der wirkungsvollsten Anwendungsfälle ist die mobile Maschineninstandhaltung. Stellen wir uns einen Techniker in der Werkshalle vor, der mit dem Handheld auf wichtige Maschinendaten zugreift, Wartungsarbeiten protokolliert und den Status von Reparaturen in Echtzeit aktualisiert. Keine Papier-Checklisten mehr und kein Weg zurück ins Büro, um Daten einzutippen - alles passiert direkt an der Maschine.

Die Beispiel-PBMX-Datei unten zeigt dieses Konzept in der Praxis. Sie demonstriert, wie sich eine einfache App zur Verfolgung von Instandhaltungsarbeiten bauen lässt, die Technikern hilft, den Überblick zu behalten und die Maschinen am Laufen zu halten:

[PeakboardWorksMaintenance.pbmx herunterladen](/assets/2026-03-03/PeakboardWorksMaintenance.pbmx)

Einen kurzen visuellen Rundgang durch diesen Anwendungsfall zeigt dieses Video:

{% include youtube.html id="U6HrCCTTbbk" %}

Der SCORPION 6X V2 mit Peakboard BYOD ist damit im Grunde ein leistungsfähiges Terminal, um Echtzeit-Dashboards und Datenverarbeitungsabläufe auf Industriehardware auszuführen. Die Kombination aus integriertem Barcode-Scanner, der Displayauflösung von 700x1600 und der Building-Block-Architektur von Peakboard macht ihn zu einer technisch soliden Plattform für Edge-Anwendungen, die minimale Latenz und Offline-Fähigkeit erfordern.




