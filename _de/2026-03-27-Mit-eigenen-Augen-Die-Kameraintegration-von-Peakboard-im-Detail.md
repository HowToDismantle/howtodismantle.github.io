---
title: "Kameras in Peakboard einbinden mit dem Video-Control"
description: "Seit Peakboard 4.2 zeigt das Video-Control jede Kamera, die Windows erkennt. Wir gehen seine Eigenschaften durch und verarbeiten aufgenommene Bilder weiter."
date: 2026-03-27 00:00:00 +0000
en_url: /hardware/cameras/camera-integration/
tags: peakboardhub image
image: /assets/2026-03-27/title.png
image_header: /assets/2026-03-27/title.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um Bildverarbeitung (Englisch)
    url: /category/image
downloads:
  - name: Camera.pbmx
    url: /assets/2026-03-27/Camera.pbmx
redirect_from:
  - /de/Mit-eigenen-Augen-Die-Kameraintegration-von-Peakboard-im-Detail.html
permalink: /de/hardware/kameras/kamera-einbinden/
---
Seit Version 4.2 nutzt das Video-Control von Peakboard jede Kamera, die Windows erkennt, als Quelle, von der USB-Webcam bis zur Front- und Rückkamera eines Tablets. In diesem Artikel gehen wir die Eigenschaften des Controls durch und zeigen, wie aufgenommene Bilder weiterverarbeitet werden, etwa per E-Mail verschickt oder in SharePoint, den Peakboard Hub oder eine externe API hochgeladen.

Mit Version 4.2 ist ein lang erwartetes Feature endlich Wirklichkeit geworden: Jede Kamera, die Windows erkennt, kann jetzt als Quelle für das Video-Control dienen, egal ob es eine per USB angeschlossene externe Kamera ist oder eine, die fest im Gerät verbaut ist. Das reine Anzeigen des Kamerabilds hat für sich genommen nur begrenzten Nutzen, aber es ist auch ganz einfach, das aufgenommene Bild weiterzuverarbeiten und viele spannende Dinge damit anzustellen: es per E-Mail verschicken, in SharePoint oder den Peakboard Hub hochladen oder sogar an eine externe API weiterreichen. In diesem Artikel sehen wir uns genauer an, wie das Video-Control im Zusammenspiel mit einer angeschlossenen Kamera funktioniert.

## Die Eigenschaften des Controls im Überblick

Um das Control mit einer Kamera zu verbinden, setzen wir den Typ auf `Capture Device`. Die Eigenschaft darunter ist der Index der Kamera, der dann wichtig wird, wenn mehr als eine Kamera angeschlossen ist, zum Beispiel bei einem Tablet mit Front- und Rückkamera. Kennen wir den genauen Index nicht, fangen wir bei `0` an und arbeiten uns nach oben. Dabei ist zu beachten, dass sich der Index unterscheiden kann, sobald die Anwendung vom Rechner mit dem Designer auf eine Peakboard Box übertragen wird; nach dem Deployment lohnt sich also ein kurzer Kontrollblick.

Die Auflösung der Kamera will mit Bedacht gewählt sein. Die höchste Auflösung ist nicht automatisch die beste Wahl, denn das Rendern eines hochaufgelösten Streams braucht ordentlich Rechenleistung. Geht es um ein flüssiges, ruckelfreies Bild, fangen wir besser mit einer niedrigeren Auflösung an, vor allem wenn das Control auf der Arbeitsfläche insgesamt nicht sehr groß ist. Für ein Standbild, das später weiterverarbeitet werden soll, lässt sich die Auflösung separat einstellen; dazu mehr im nächsten Abschnitt.

Mit der Option `Show camera settings` kann der Endanwender direkt auf dem Board zwischen mehreren Kameras wechseln. Je nach Anwendungsfall kann es sinnvoll sein, diese Option anzubieten. Zum Schluss braucht das Control noch einen Namen, damit wir es später aus Building Blocks heraus ansprechen können.

![Peakboard-Video-Control mit Typ Capture device, Kameraindex 0, Auflösung 800 x 600 und dem Control-Namen CamControl](/assets/2026-03-27/peakboard-video-control-camera-properties.png)

## Das Bild weiterverarbeiten

Das Kamerabild nur als Teil der Anwendung anzuzeigen, ist erst dann wirklich nützlich, wenn wir mit dem aufgenommenen Bild auch etwas anfangen. Peakboard bringt mehrere eingebaute Building Blocks mit, mit denen sich Workflows zur Bildverarbeitung ganz ohne eigenen Code bauen lassen. In jedem dieser Building Blocks lässt sich außerdem die Auflösung des versendeten oder hochgeladenen Bilds anpassen, sodass die Dateigrößen im Rahmen bleiben, ohne dort an Qualität einzubüßen, wo es darauf ankommt.

Die einfachste Möglichkeit ist eine E-Mail. Von Haus aus wird das Versenden einer E-Mail unterstützt, bei der das aufgenommene Bild direkt im Text der E-Mail eingebettet ist, wie im Screenshot unten zu sehen. Das Bild als Anhang zu verschicken, geht ebenfalls; was besser passt, hängt vom Anwendungsfall und von den Bedürfnissen des Empfängers ab.

![Peakboard Building Block Send screenshot of CamControl per E-Mail mit Betreff Problem Report und Auflösung 1280 x 720](/assets/2026-03-27/peakboard-camera-send-image-email-building-block.png)

Das Bild lässt sich auch direkt in eine SharePoint-Dokumentbibliothek oder einen OneDrive-Ordner hochladen. In Unternehmensumgebungen dürfte SharePoint die häufigere Wahl sein, weil es sich nahtlos in bestehende Abläufe der Dokumentenverwaltung einfügt. Bevor der passende Building Block aus dem Screenshot unten verwendet werden kann, muss eine gültige Office-365-SharePoint-Verbindung eingerichtet sein, wie [in diesem Artikel](/de/microsoft-365/office-365-datenquellen/) beschrieben.

![Peakboard Building Block lädt einen Screenshot von CamControl per SharePoint Library mit Zeitstempel als .png-Namen hoch](/assets/2026-03-27/peakboard-camera-upload-image-sharepoint-building-block.png)

Wer die Dateiverwaltung des Peakboard Hub nutzt, findet einen eigenen Building Block, der das aufgenommene Bild direkt in den Hub-Speicher hochlädt:

![Peakboard Building Block speichert einen Screenshot von CamControl im Hub-Ordner mit Zeitstempel als .jpg-Dateinamen](/assets/2026-03-27/peakboard-camera-upload-image-hub-building-block.png)

Die letzte Möglichkeit besteht darin, das Bild in einen Base64-codierten String umzuwandeln, damit es an externe APIs übergeben werden kann, meistens an KI-gestützte Backends. Praktisch jedes KI-Vision-System akzeptiert Base64-codierte Bilddaten und weiß, wie es sie für die Analyse decodiert. Das eröffnet eine breite Palette an Möglichkeiten, etwa Fehlererkennung, OCR, Objekterkennung oder Qualitätskontrolle, alles direkt aus der Peakboard-Anwendung mit einem einzigen Building-Block-Aufruf ausgelöst.

![Peakboard Building Block wandelt einen Screenshot von CamControl mit 800 x 600 in Base64 um und schreibt ihn in txtBase64](/assets/2026-03-27/peakboard-camera-image-base64-api-building-block.png)

## Fazit

Eine Kamera in eine Peakboard-Anwendung einzubinden, ist mit dem Video-Control unkompliziert, egal ob sie per USB angeschlossen oder im Gerät verbaut ist. Die verfügbaren Building Blocks zur Verarbeitung des aufgenommenen Bilds decken mit minimaler Konfiguration und einem einzigen Aufruf den Großteil der Anwendungsfälle aus der Praxis ab, ob das Bild nun geteilt, abgelegt oder zur weiteren Analyse an ein intelligentes Backend geschickt werden soll.
