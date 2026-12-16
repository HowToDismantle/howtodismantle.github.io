---
title: "Bilder mit OpenAI in einer Peakboard-Anwendung erzeugen"
description: "Peakboard ruft die Bild-API von OpenAI per POST-Request auf und zeigt das Ergebnis. Wir bauen einen Weihnachtsbild-Generator aus Stimmung, Farben und Tier."
date: 2023-12-16 00:00:00 +0200
en_url: /ai/openai-image-generator/
tags: api ai
image: /assets/2023-12-16/title.png
read_more_links:
  - name: Entwicklerleitfaden zur Bildgenerierung mit OpenAI (Englisch)
    url: https://platform.openai.com/docs/guides/images/usage?context=node&lang=curl
downloads:
  - name: ChristmasMomentGeneratorMachine.pbmx
    url: /assets/2023-12-16/ChristmasMomentGeneratorMachine.pbmx
redirect_from:
  - /de/Weihnachtsspecial-Michelles-einzigartige-Weihnachtsmoment-Generatormaschine-mit-verrueckter-KI.html
permalink: /de/ki/openai-bildgenerator/
---
Eine Peakboard-Anwendung kann mit OpenAI Bilder erzeugen, indem sie einen Prompt per HTTP-POST-Request an den Endpunkt für Bildgenerierung der OpenAI-API schickt und das zurückgegebene Bild anzeigt. In diesem Artikel bauen wir einen Weihnachtsmoment-Generator, der Stimmung, Farbschema und Tier zu einem Prompt für DALL-E verbindet, samt API-Token und Request-Body. Weitere Artikel zu KI liegen in unserem Ordner [KI](/de/ki/).

Mit diesem Artikel feiert dieser Blog seinen ersten Geburtstag!
Der erste Artikel erschien im Dezember 2022. Und 2023 war ganz klar das Jahr, in dem die künstliche Intelligenz (KI) durchgestartet ist. Deshalb widmen wir diesen Artikel der Frage, wie sich KI nutzen lässt.

Wir bauen eine einzigartige Weihnachtsmoment-Generatormaschine. Die aktuelle Stimmung, ein Farbschema und ein Tier werden ausgewählt, und [DALL-E](https://en.wikipedia.org/wiki/DALL-E) erzeugt daraus ein einzigartiges Bild, das diese Stichworte widerspiegelt. In diesem Artikel werfen wir einen Blick hinter die Kulissen und sehen uns an, wie sich Peakboard mit dem Large Language Model (LLM) von OpenAI verbinden lässt, um Bilder zu generieren.

![Peakboard-App als Weihnachtsmoment-Generator mit Dropdowns für Mood, Color und Animal sowie Button Generate für ein KI-Bild](/assets/2023-12-16/result.gif)

## Die OpenAI API

Um die OpenAI API zu nutzen, brauchen wir ein API-Token. Für ein Token ist ein OpenAI-Account mit einem kostenpflichtigen Plan nötig.

![OpenAI-Seite API keys mit dem Schlüssel Dismantle und dem Button Create new secret key für das Token der Peakboard-App](/assets/2023-12-16/010.png)

Wir verwenden den API-Endpunkt `https://api.openai.com/v1/images/generations`. Er erwartet einen HTTP-POST-Request mit einem bestimmten Body. Im Body beschreibt der `prompt` die Szene. In unserem Beispiel-Request bitten wir um eine Weihnachtsszene mit einem Farbschema (dunkel), einem Tier (Terrier) und einer Stimmung (fröhlich).

{% highlight json %}
{
    "model": "dall-e-3",
    "prompt": "Create a typical christmas scenery and please use the following keywords to characterize the image: christmas tree, dark, sealyham terrier, happy",
    "n": 1,
    "size": "1024x1024"
}
{% endhighlight %}

Schicken wir unseren Beispiel-Request ab, erhalten wir die folgende Antwort. Der wichtigste Teil ist die URL. Unter dieser URL ist das generierte Bild eine gewisse Zeit lang gespeichert. Mehr API-Wissen brauchen wir für die nächsten Schritte nicht.

![JSON-Antwort der OpenAI-Bild-API für Peakboard mit created-Zeitstempel, revised_prompt und der url des generierten Bildes](/assets/2023-12-16/020.png)

## Die Peakboard-App bauen

Die Peakboard-App ist relativ einfach. Zuerst brauchen wir drei Variablenlisten. Sie enthalten die möglichen Werte für die drei Comboboxen: Stimmung, Farbschema und Tier. Die Listen binden wir an die jeweilige Combobox.

Außerdem legen wir eine einzelne String-Variable namens JsonResponse an. Die brauchen wir später.

![Peakboard Designer mit Listenvariablen Animals, Colors, Moods, String JsonResponse und an Moods Mood gebundenem Dropdown](/assets/2023-12-16/030.png)

Das Bild-Control zeigt das generierte Bild an. Wir verwenden eine Dummy-Webressource mit einem Link auf ein schwarzes Quadrat. Im Ausgangszustand (bevor das erste Bild dynamisch erzeugt und angezeigt wird) zeigt das Bild-Control also nur das schwarze Quadrat.

![Peakboard Designer mit Dialog Add web source für die Ressource placeholder, verweist auf ein schwarzes SVG bei Wikimedia](/assets/2023-12-16/035.png)

## Den API-Aufruf bauen

Der eigentliche API-Aufruf steckt im Code hinter dem Button "Generate". Er macht Folgendes:

1. Den Prompt erzeugen. Die drei variablen Bestandteile kommen aus den Comboboxen, sodass der Prompt so klingt wie der im Beispiel.
2. Den Prompt an der richtigen Stelle in den JSON-String einsetzen, sodass der resultierende JSON-String wohlgeformt ist und wie das Beispiel aussieht.
3. Das ist der eigentliche Aufruf des API-Endpunkts. Wir fügen zwei Header hinzu: den Authorization/Bearer-Header mit dem API-Token und den Content-Type-Header, der der API mitteilt, dass wir unseren Request im JSON-Format schicken.
4. Das Ergebnis in die Variable JsonResponse schreiben.

![Peakboard-Bausteine bauen den DALL-E-Prompt aus den Dropdowns und senden einen POST an die OpenAI-API mit Headern](/assets/2023-12-16/040.png)

Sehen wir uns nun das "Refreshed"-Skript des Strings JsonResponse an. Jedes Mal, wenn das Skript mit dem API-Aufruf JsonResponse ändert, wird das folgende Lua-Skript ausgeführt. Es liest die Bild-URL aus dem JSON-String und setzt sie als Quelle des Bild-Controls. So erscheint das neue Bild auf dem Bildschirm.

Warum dieser Umweg? Wäre es nicht besser, die JSON-Verarbeitung ans Ende des Skripts mit dem API-Aufruf zu setzen? Das wäre deutlich besser und einfacher, aber die Peakboard Building Blocks bieten keinen Block zum Parsen von JSON. Deshalb brauchen wir ein Lua-Skript, um die Funktion `json.parse` nutzen zu können.

{% highlight lua %}
local jsonContent = json.parse(data.JsonResponse)
local url = jsonContent["data"][1]["url"]
screens['Screen1'].MainImage.source = url
{% endhighlight %}

![Peakboard-Skripteditor mit Refresh-Skript von JsonResponse, das das JSON parst und MainImage.source auf die Bild-URL setzt](/assets/2023-12-16/050.png)

## Fazit

Abgesehen vom schönen Weihnachtsthema zeigt dieses Beispiel, wie einfach sich ein Large Language Model aus einer Peakboard-App heraus nutzen lässt. Kreativität ist vor allem beim Aufbau des Prompts gefragt: Strukturierte Attribute (in diesem Fall die Comboboxen) müssen so in einen Prompt verwandelt werden, dass das richtige Ergebnis herauskommt.

Zu guter Letzt: Allen, die es feiern, frohe Weihnachten! Und allen anderen schöne Feiertage und erholsame letzte Tage des Jahres! Wir sehen uns 2024!

Alles Liebe, Michelle
