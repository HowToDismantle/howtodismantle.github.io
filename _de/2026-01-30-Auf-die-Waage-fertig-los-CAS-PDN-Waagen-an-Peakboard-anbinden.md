---
title: "CAS-PDN-Waagen mit Peakboard verbinden"
description: "CAS-PDN-Waagen verbinden sich über die CAS-Erweiterung mit Peakboard. Wir wählen die Datenquelle, finden den COM-Port und zeigen das Gewicht in einer App."
date: 2026-01-30 00:00:00 +0000
en_url: /hardware/cas-pdn/
tags: hardware
image: /assets/2026-01-30/title.jpg
image_header: /assets/2026-01-30/title.jpg
bg_alternative: true
read_more_links:
  - name: CAS-PDN-Waagen (Englisch)
    url: https://cas-retail.com/pdn/
  - name: CAS-PDN-Handbuch (Englisch)
    url: https://www.cas-usa.com/amfile/file/download/file/390/
  - name: CAS-Extension im Extension-Portal (Englisch)
    url: https://templates.peakboard.com/extensions/CAS/index
  - name: CAS-Extension auf GitHub (Englisch)
    url: https://github.com/Peakboard/PeakboardExtensions/tree/master/CAS
  - name: Treiber für den USB-COM-Port (Englisch)
    url: https://ftdichip.com/drivers/vcp-drivers/
downloads:
  - name: CASPDNScales.pbmx
    url: /assets/2026-01-30/CASPDNScales.pbmx
  - name: scale_baking.pbmx
    url: /assets/2026-01-30/scale_baking.pbmx
redirect_from:
  - /de/Auf-die-Waage-fertig-los-CAS-PDN-Waagen-an-Peakboard-anbinden.html
permalink: /de/hardware/cas-pdn/
---
CAS-PDN-Waagen sind Industrie- und Ladenwaagen des koreanischen Herstellers CAS, die Peakboard mit der CAS-Erweiterung über einen virtuellen COM-Port am USB-Anschluss ausliest. In diesem Artikel installieren wir die Erweiterung, wählen die Datenquelle PDN ECR Typ 14, ermitteln den Port der Waage und zeigen das aktuelle Gewicht in einer Peakboard-Anwendung.

[CAS](http://www.globalcas.com/) ist ein koreanisches Unternehmen, das Waagen für Industrie und Handel herstellt. In diesem Artikel zeigen wir, wie wir uns mit Peakboard mit diesen Waagen verbinden. (Kleiner Spoiler: Es ist einfach!)

## Die CAS-Extension installieren

Der erste Schritt ist die Installation der [CAS-Extension](https://templates.peakboard.com/extensions/CAS/index). Das erledigen wir direkt im Peakboard Designer:

![Peakboard-Dialog Add data source, Bereich Extensions, mit Add-Menü von CAS Scale: PDN ECR Typ 12, Typ 14 und PB2-Typen](/assets/2026-01-30/cas-extension-scale-setup.png)

Die Dokumentation und den Quellcode der Extension gibt es im [GitHub-Repository der CAS-Extension](https://github.com/Peakboard/PeakboardExtensions/tree/master/CAS).

## Eine CAS-Datenquelle einrichten

Sehen wir uns an, wie eine CAS-Datenquelle eingerichtet wird.

### Die richtige Datenquelle wählen

Stand Anfang 2026 unterstützt die CAS-Extension vier verschiedene CAS-Datenquellen - sie deckt zwei Serien von CAS-Waagen ab (PDN und PB2) und jeweils zwei Protokolle pro Serie:
* PDN ECR Typ 12
* PDN ECR Typ 14
* PB2-Serial
* PB2-BLE (Bluetooth)

Für unsere Demo wählen wir die Datenquelle PDN ECR Typ 14.
  
![Peakboard-Dialog Add data source, Bereich Extensions, mit Add-Menü von CAS Scale: PDN ECR Typ 12, Typ 14 und PB2-Typen](/assets/2026-01-30/cas-extension-scale-setup.png)

### Die Port-ID der Waage ermitteln

Wenn wir die Waage an einen USB-Port anschließen, emuliert sie automatisch einen virtuellen COM-Port. Damit sich unsere Datenquelle mit der Waage verbinden kann, müssen wir die ID dieses COM-Ports ermitteln.

Dazu öffnen wir den Windows-Geräte-Manager und suchen den virtuellen COM-Port, den die Waage angelegt hat. Es kann weitere virtuelle oder physische COM-Ports geben, die richtige COM-Port-ID hängt also vom jeweiligen System ab. 

![Windows-Geräte-Manager, Ports COM und LPT, mit der CAS-Waage als USB Serial Port COM9, dem Port für die Peakboard-Datenquelle](/assets/2026-01-30/windows-device-manager-cas-com-port.png)

Anschließend tragen wir die Port-ID im Dialog der Datenquelle ein und klicken auf den Vorschau-Button.

Hinweis: Die Waage sendet das aktuelle Gewicht fortlaufend an die Datenquelle. Deshalb steht der Reload-Status auf *Push Only*.

![Peakboard-Dialog Custom list PdnEcr14 für MyPDNScale mit SerialPort COM9, Baudrate 9600, Parity Odd und Push Only](/assets/2026-01-30/cas-extension-com-port-settings.png)

Hinweis: Die Waage lässt sich auch an einen physischen COM-Port anschließen, sofern die Peakboard-Anwendung auf einem Rechner mit physischem COM-Port läuft.

### Verschiedene Protokolle: ECR 12 und ECR 14

Der Datenaustausch über den COM-Port ist nicht standardisiert. Deshalb unterstützt die PDN-Waage viele verschiedene Protokolle (typischerweise solche, die von Kassensystemen verwendet werden). Wie sich das Protokoll der PDN-Waage einstellen lässt, steht im [PDN-Handbuch](https://www.cas-usa.com/amfile/file/download/file/390/).

Für unsere Demo verwenden wir ECR 14. ECR 14 ist ein einfaches Protokoll, bei dem die Waage das gemessene Gewicht fortlaufend an das Host-Gerät streamt (in unserem Fall ist die Peakboard Box bzw. das BYOD-System das Host-Gerät).

Das ausgefeiltere Protokoll ECR 12 (das die CAS-Extension ebenfalls unterstützt) streamt das Gewicht nicht fortlaufend. Stattdessen muss das Host-Gerät die Waage aktiv nach dem aktuellen Gewicht fragen. Im Peakboard Designer geht das mit der Funktion `GetData`. (Noch einmal: Das gilt nur für ECR 12. Bei ECR 14 ist das **nicht** nötig.) Mit der Funktion `SetZero` lässt sich die Waage außerdem auf null stellen.

![Peakboard Building Block run function auf der Datenquelle MyECR12Scale mit Dropdown für die Funktionen SetZero und GetData](/assets/2026-01-30/cas-scale-ecr-protocol-selection.png)

## Eine einfache Demo-Anwendung

Jetzt bauen wir eine einfache Demo-Anwendung, die das von der Waage gemessene Gewicht anzeigt. Dafür müssen wir nur die Datenquelle an ein Textfeld binden und die Zahl passend formatieren:

![Peakboard-Textcontrol unter Scale Weight zeigt 0 Kg und ist über Data Text an MyPDNScale, Weight, Zeile 0 gebunden](/assets/2026-01-30/peakboard-weight-data-binding.png)

Das folgende Video zeigt unsere Anwendung in Aktion. Wie zu sehen ist, erfolgt die Datenübertragung ohne Verzögerung.

{% include youtube.html id="DXPHLvzxVkM" %}

## Vorlage für eine Backwaagen-Anwendung

Zum Schluss sehen wir uns eine Backwaagen-Anwendung an. Mit dieser Anwendung wiegt der Benutzer die Zutaten für verschiedene Dessertrezepte ab. Das Schöne daran ist, dass sie sich leicht anpassen lässt und sich damit als Vorlage eignet, um schnell eine produktionsreife Anwendung aufzusetzen. [Die Vorlage steht hier zum Download bereit.](/assets/2026-01-30/scale_baking.pbmx)

Sehen wir uns an, wie die Anwendung funktioniert. **Zuerst wählt der Benutzer ein Rezept aus.** Standardmäßig sind das Rezepte für österreichische Desserts. Es ist aber leicht vorstellbar, dass sich die "Rezepte" durch alles Mögliche ersetzen lassen. Ein Rezept könnte zum Beispiel 2 kg Schrauben und 0,5 kg O-Ringe verlangen.

![Peakboard-Backwaagen-App, Ansicht Today's Orders mit Kaiserschmarrn, Apfelstrudel, Marillenknödel und Start weighing](/assets/2026-01-30/peakboard-recipe-selection-interface.png)

**Nachdem der Benutzer ein Rezept ausgewählt hat,** zeigt die Anwendung die erste Zutat und das dafür benötigte Gewicht an. Die Waage auf dem Bildschirm zeigt das aktuell von der Waage gemessene Gewicht. Der Benutzer legt nun die passende Menge der Zutat auf die Waage. Ist er fertig, bestätigt er und geht zur nächsten Zutat über. Das wiederholt sich, bis alle Zutaten abgewogen sind.

![Peakboard-Backwaagen-App beim Abwiegen für Kaiserschmarrn: Eggs mit 20 g von 40 g auf der Waage samt Fortschrittsbalken](/assets/2026-01-30/cas-scale-ingredient-weighing-recipe.png)

## Fazit

Wie zu sehen ist, lässt sich eine Peakboard-Anwendung für eine CAS-Waage ganz einfach bauen. Die CAS-Extension ist vielseitig genug, um mehrere Waagen und Protokolle zu unterstützen. Und die Vorlage der Backwaagen-Anwendung ist ein hervorragender Ausgangspunkt für jede Anwendung, die nach dem Rezeptprinzip funktioniert.
