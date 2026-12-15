---
title: "Enterprise-Template für Peakboard-Anwendungen aufbauen"
description: "Ein Enterprise-Template hält Peakboard-Apps im Corporate Design: Wir legen Projektfarben und Schriften, einen Master-Screen, UI-Komponenten und ein Raster an."
date: 2024-10-01 12:00:00 +0200
en_url: /administration/enterprise-template/
tags: administration bestpractice
image: /assets/2024-10-01/title.png
read_more_links:
  - name: Teamzugriff auf Peakboard Boxen in großen Organisationen verwalten und organisieren
    url: /de/administration/teamzugriff/
downloads:
  - name: CorporateDesignTemplate.pbmx
    url: /assets/2024-10-01/CorporateDesignTemplate.pbmx
redirect_from:
  - /de/Der-ultimative-Leitfaden-fuer-Enterprise-Templates-in-Peakboard-Anwendungen.html
permalink: /de/administration/enterprise-template/
---
Ein Enterprise-Template ist ein Peakboard-Projekt, von dem jede neue Anwendung ausgeht, sodass Farben, Schriften, Master-Screen und UI-Komponenten dem Corporate Design folgen, auch wenn keine Designer am Werk sind. In diesem Artikel legen wir Projektfarben und Schriften fest, bauen einen Master-Screen und ergänzen wiederverwendbare UI-Komponenten und ein Raster, nach Erfahrungen aus Hunderten Kundenprojekten. Weitere Artikel liegen in unserem Ordner [Administration](/de/administration/).

Eine Peakboard-Anwendung zu bauen, ist einfach und unkompliziert. Sobald der Umfang wächst, kommen aber meist Leute aus verschiedenen Teilen des Unternehmens dazu - aus unterschiedlichen Abteilungen und Standorten. In diesem Fall gibt es einige [Best Practices und Muster für Unternehmen](/de/administration/teamzugriff/), die man beachten sollte.

In diesem Artikel geht es darum, wie wir ein unternehmensweites Peakboard-Template bauen, das die Vorgaben des Corporate Designs durchsetzt und dafür sorgt, dass auch Leute ohne Design- oder Marketinghintergrund Dashboards und Anwendungen bauen können, die diesen Vorgaben entsprechen. Die folgenden Schritte haben sich in Hunderten von Kundenprojekten als Best Practices bewährt.

## Farben

**Project Colors** speichert die Farben, die in der aktuellen Anwendung verwendet werden. Jedes neue Control greift auf diesen Farbsatz zurück. Die Hintergrundfarben bestimmen den Gesamteindruck - also ob es ein helles oder ein dunkles Theme ist. Die Primär-, Hervorhebungs- und Signalfarben wirken sich auf alles andere aus und werden in der Regel aus den Vorgaben des Corporate Designs übernommen.

![Dialog Project Colors mit den Farben des Projekts](/assets/2024-10-01/010.png)

## Schriftarten

Corporate-Design-Richtlinien legen meist eine oder zwei Schriftarten fest. Alle schriftbezogenen Definitionen für die verschiedenen Schriftstile (etwa Überschrift, Button und Standard) lassen sich im entsprechenden Dialog festlegen.

Was aber, wenn die Schriftart des Unternehmens in Peakboard standardmäßig nicht verfügbar ist? Dann muss eine eigene Schriftart als Ressource (TTF-Datei) zum Projekt hinzugefügt werden. So wird die TTF-Datei als Teil des Projekts auf die Peakboard Box übertragen.

![Dialog mit den Schriftdefinitionen und einer eigenen Schriftart als Ressource](/assets/2024-10-01/020.png)

## Den Master-Bildschirm bauen

Um einen oder mehrere Master-Bildschirme festzulegen, fügen wir zuerst das Firmenlogo als Ressource hinzu und bauen dann das eigentliche Template. Eine Kopfzeile mit dem Logo und einem Textfeld mit der aktuellen Uhrzeit und einer Überschrift ist meist ein guter Anfang.

Nachdem diese Elemente platziert sind, gruppieren wir sie und sperren sie mit einem Klick auf das Schloss-Symbol. So werden sie nicht versehentlich verändert.

Wenn wir einen neuen Bildschirm anlegen wollen, klicken wir mit der rechten Maustaste auf den Template-Bildschirm und wählen **Duplicate (only locked controls)**. Der neue Bildschirm enthält dann nur die gesperrten Template-Controls.

![Kontextmenü mit der Option Duplicate (only locked controls)](/assets/2024-10-01/030.png)

## UI-Komponenten

UI-Komponenten werden vor allem über die Standardfarben und Standardschriftarten bestimmt, die wir bereits behandelt haben. Für weitere Anpassungen können wir auf einem separaten Bildschirm Vorlagen für UI-Controls bauen, wie im folgenden Screenshot zu sehen.

Anschließend kann sich der Benutzer ein UI-Control aus dem Template aussuchen und per Kopieren und Einfügen auf den Bildschirm übernehmen, an dem er gerade arbeitet. Das kopierte Control bringt alle nötigen Stile mit und ist sofort einsatzbereit.

Das Template dient außerdem als Leitfaden für die richtigen Abstände. Es zeigt Abstände von 20px und 40px und erklärt, wann welcher verwendet wird. Natürlich lassen sich bei Bedarf weitere Erklärungen und Hinweise ergänzen.

![Template-Bildschirm mit vorgefertigten UI-Controls und Abstandsregeln](/assets/2024-10-01/040.png)

## Raster

Ein häufig genutztes Muster ist, Controls in eigene Bereiche zu gruppieren. Der folgende Screenshot zeigt, wie sich diese Rasterbereiche vorbereiten lassen. Wir können das Raster per Kopieren und Einfügen auf einen neuen Bildschirm übernehmen, seine Höhe anpassen und es sofort verwenden.

Ein solches Raster lässt das Endergebnis professioneller aussehen und vermittelt den Benutzern des Boards außerdem ein Gefühl dafür, welche Controls zusammengehören. Das macht das ganze Board einfacher zu bedienen.

![Vorbereitete Rasterbereiche zum Gruppieren von Controls](/assets/2024-10-01/050.png)

## Endergebnis

Der folgende Screenshot zeigt einen Bildschirm, der alle besprochenen Techniken nutzt. Wir verwenden vordefinierte Farben und Schriftarten sowie das Master-Template mit seiner Kopfzeile. Die UI-Controls sind vom Template-Bildschirm kopiert und auf einem vordefinierten Raster platziert.

![Fertiger Bildschirm auf Basis des Enterprise-Templates](/assets/2024-10-01/060.png)
