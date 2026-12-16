---
title: "Zeichenfläche für Unterschriften in Peakboard nutzen"
description: "Das Control Drawing Area aus Peakboard 4.1 lässt auf dem Touchscreen zeichnen oder unterschreiben. Wir bauen den Screen und speichern die Zeichnung als Bild."
date: 2026-01-22 00:00:00 +0000
en_url: /ui-design/drawing-area/
tags: peakboardhub image
image: /assets/2026-01-22/title.jpg
image_header: /assets/2026-01-22/title.jpg
bg_alternative: true
read_more_links:
  - name: Artikel rund um Bildverarbeitung (Englisch)
    url: /category/image
  - name: Digitale Kontrollrundgänge Teil I - Eine Audit-App bauen
    url: /de/grundlagen/audit-app/teil-1/
downloads:
  - name: SignBoard.pbmx
    url: /assets/2026-01-22/SignBoard.pbmx
redirect_from:
  - /de/Zeichnen-unterschreiben-freigeben-Ein-neuer-interaktiver-Zeichenbereich-fuer-Peakboard.html
permalink: /de/ui-design/zeichenflaeche/
---
Das Control Drawing Area, eingeführt mit [Peakboard 4.1](/de/administration/releases/peakboard-4-1/), lässt Anwender mit Finger oder Stift auf dem Touchscreen zeichnen, meist um ein Dokument wie ein Audit-Ergebnis zu unterschreiben. In diesem Artikel sehen wir uns die Einstellungen des Controls an, bauen einen Screen damit und verarbeiten die Zeichnung, sodass sie als Bild gespeichert werden kann. Weitere Controls liegen in unserem Ordner [UI-Design](/de/ui-design/).

Mit der neuen Version 4.1, die Ende 2025 erschienen ist, hat das Peakboard-Team ein neues visuelles Control eingeführt: die Drawing Area. Mit diesem Control können Endanwender auf einem Touchscreen zeichnen, je nach Gerät mit dem Finger oder mit einem Stift. Es eignet sich zum Unterschreiben von Dokumenten, zum Anfertigen von Skizzen oder für ähnliche Aufgaben. Die Unterschrift dürfte dabei der häufigste Anwendungsfall sein. Manche Leser erinnern sich vielleicht an den [Audit-Anwendungsfall](/de/grundlagen/audit-app/teil-1/), der perfekt dazu passen würde: Mit dem Zeichenbereich könnten die Benutzer dort die Endergebnisse des Audits unterschreiben.

## Das Drawing-Area-Control

Das Control bringt eine Reihe von Einstellungen mit. Über eingebaute Buttons können Endanwender Farbe und Stärke der Zeichenlinie wählen. Außerdem gibt es einen Button, der den Bereich leert, sowie einen, der das Zeichnen aktiviert oder deaktiviert. Ob diese Optionen dem Endanwender angezeigt oder ausgeblendet werden, wird über die jeweilige Eigenschaft festgelegt.

In unserem Beispiel blenden wir alle diese Buttons aus und bieten dem Endanwender für seine Unterschrift nur eine schwarze Zeichenlinie an.

![Peakboard Designer mit Zeichenbereich für Auftrag 47110815 und hervorgehobenen Optionen für Farbe, Strichstärke und Toolbar](/assets/2026-01-22/010.png)

## Den Bildschirm vorbereiten

Für unser Beispiel nehmen wir an, dass der Benutzer einen Auftrag unterschreiben muss. Die Auftragsnummer ist in einer Variablen gespeichert. Um die Unterschrift weiterverarbeiten zu können, müssen wir das Drawing-Area-Control in eine Gruppe legen und diese Gruppe `SignGroup` nennen. 

![Peakboard-Designer-Explorer mit Variable OrderNo und der Gruppe SignGroup, die den Zeichenbereich MySignatureBoard enthält](/assets/2026-01-22/020.png)

## Die Zeichnung verarbeiten

Zum Verarbeiten einer Zeichnung verwenden wir eine Universal Function. Peakboard bietet mehrere Building Blocks, um einen Screenshot einer Gruppe weiterzuverarbeiten. Unsere Gruppe `SignGroup` besteht nur aus einem einzigen Control: dem Drawing-Area-Control. Zum Hochladen der Unterschrift nutzen wir das Dateisystem des Peakboard Hub als Ablage. Genauso gut könnten wir andere Ziele wie SharePoint oder E-Mail wählen (siehe rechter Bereich des Screenshots). Bei Bedarf können wir die Unterschrift auch Base64-kodiert an eine externe, generische API übergeben, um das Bild dort verarbeiten zu lassen.

In unserem Beispiel wird die Unterschrift in einem eigenen Ordner im Dateisystem des Hub gespeichert, mit einem Zeitstempel und der Auftragsnummer im Dateinamen. Danach wird der Bereich für die nächste Unterschrift geleert.

![Peakboard-Bausteine speichern einen Screenshot von SignGroup im Ordner OrderSignatures, benannt nach Auftrag und Zeitstempel](/assets/2026-01-22/030.png)

## Ergebnis

Für unseren Test unterschreiben wir den Auftrag ...

![Peakboard-App für Auftrag 47110815 mit handschriftlicher Unterschrift im Zeichenbereich und Button Confirm and Submit to Hub](/assets/2026-01-22/040.png)

... und prüfen im Dateisystem des Peakboard Hub, ob die Unterschrift erfolgreich gespeichert wurde.

![Peakboard-Hub-Dateiansicht mit dem Ordner OrderSignatures, einer Liste von Unterschrift-PNGs und Vorschau der neuesten](/assets/2026-01-22/050.png)



