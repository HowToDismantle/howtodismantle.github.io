---
title: "Zahlen in Peakboard richtig formatieren"
description: "Zahlenformate in Peakboard jenseits der Auswahlliste: Wir bauen eigene Formatmuster mit # und 0, setzen das Gebietsschema und ergänzen Einheiten wie Grad."
date: 2023-04-10 12:00:00 +0200
en_url: /basics/number-formatting/
tags: bestpractice basics
image: /assets/2023-04-10/title.png
outdated: true
redirect_from:
  - /de/Zahlenformatierung-zerlegt.html
permalink: /de/grundlagen/zahlenformat/
---
Wenn die Format-Auswahlliste in Peakboard das gewünschte Zahlenformat nicht bietet, hilft ein eigenes Formatmuster: Zeichen wie # und 0 legen die Stellen fest, das Gebietsschema bestimmt das Dezimaltrennzeichen, und Einheiten wie ein Gradzeichen können Teil des Musters sein. In diesem Artikel bauen wir solche Muster Schritt für Schritt. Der Artikel beschreibt den Stand von Peakboard im März 2023. Weitere Grundlagen liegen in unserem Ordner [Grundlagen](/de/grundlagen/).

**Hinweis: Der Inhalt dieses Artikels entspricht möglicherweise nicht mehr der aktuellen Version von Peakboard Designer oder Runtime, sondern bezieht sich auf eine ältere Version.**

Zahlen im richtigen Format anzuzeigen, gehört zu den grundlegenden Aufgaben beim Bau eines Boards. Die Grundfunktionen der Zahlenformatierung in Peakboard sind recht einfach und gut dokumentiert. Wer das Formatierungs-Kombinationsfeld, das überall auftaucht, noch nicht kennt, findet alles Nötige in der [Dokumentation](https://help.peakboard.com/misc/en-formating-values.html).
Dieser Artikel geht etwas tiefer und zeigt, wie wir eine Zahl formatieren, wenn die Optionen im Kombinationsfeld nicht ausreichen.

*Hinweis: Auf der Roadmap für 2023 steht eine Überarbeitung des gesamten Systems zur Zahlenformatierung in Peakboard. Dieser Artikel verwendet die Version von Peakboard vom März 2023.*

Neben der Standardformatierung aus dem Kombinationsfeld gibt es die Möglichkeit, ein eigenes Formatierungsmuster zu bauen. Ein Formatierungsmuster besteht aus dem eigentlichen Muster (dargestellt durch Zeichen wie `#`, `0` usw.) und dem _Gebietsschema_ (Locale). Das _Gebietsschema_ steht für den kulturellen Hintergrund des Formats; Deutsche verwenden zum Beispiel ein `,` als Dezimaltrennzeichen, Amerikaner dagegen einen `.`.

Beginnen wir mit einem einfachen Beispiel. Das Muster `##.##` besagt, dass wir zwei Stellen vor und zwei Stellen nach dem Dezimaltrennzeichen haben wollen.

![Peakboard-Dialog Edit format mit Custom Number Format, Ausgabeformat ##.## und Ausgabe-Locale en-US für eine Temperatur](/assets/2023-04-10/010.png)

Ist das Gebietsschema `de-DE` für Deutschland, ergibt sich also `12,34`. Ist es `en-US` für die USA, ergibt sich `12.34`.

Das nächste Formatierungszeichen, das wir verstehen sollten, ist `0`. `0` verhält sich fast wie `#`, gibt aber eine `0` aus, wenn die ursprüngliche Zahl nicht genug Stellen hat. Die Zahl `12` wird mit `###` zu `12`, mit `000` dagegen zu `012`. So lassen sich ganz einfach führende Nullen erzeugen, wenn sie gebraucht werden.

![Peakboard-Board zeigt 56.25 mit ##.## und en-US, 56,25 mit de-DE sowie 056.25 mit dem Muster 000.## für führende Nullen](/assets/2023-04-10/020.png)

In vielen Fällen muss zusammen mit der Zahl auch eine Einheit angezeigt werden. Die kann einfach mit ins Muster geschrieben werden. Das funktioniert sogar mit Unicode-Zeichen wie dem Gradzeichen.

![Peakboard-Dialog Edit format mit Ausgabeformat ##.## °F, das Text-Control zeigt die Temperatur als 56.25 °F mit Einheit](/assets/2023-04-10/030.png)

Hier ist unser Beispiel in Aktion. Übrigens: Die Quelle ist ein öffentlicher OPC-UA-Server; die Beispiel-pbmx eignet sich also gut, um selbst ein wenig damit herumzuspielen...

![Peakboard-Board Format like a Pro zeigt eine OPC-UA-Temperatur von 21.85 in fünf Formaten, von en-US und de-DE bis °F](/assets/2023-04-10/title.png)

## Gibt es noch mehr Formatierungswahnsinn?

Ja, es gibt noch viel mehr Möglichkeiten, Zahlen so perfekt wie möglich zu formatieren.
Die Formatzeichenfolgen aus diesem Artikel sind nur ein kleiner Ausschnitt dessen, was möglich ist. Mehr dazu steht in der [offiziellen Dokumentation von Microsoft](https://learn.microsoft.com/en-us/dotnet/standard/base-types/custom-numeric-format-strings). Alle dort beschriebenen Optionen sind auch in Peakboard verfügbar.
