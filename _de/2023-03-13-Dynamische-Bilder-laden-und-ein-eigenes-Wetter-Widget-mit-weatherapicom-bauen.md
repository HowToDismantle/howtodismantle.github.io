---
title: "Wetter-Widget mit weatherapi.com und dynamischen Bildern bauen"
seo_title: "Wetter-Widget mit weatherapi.com in Peakboard bauen"
description: "weatherapi.com liefert im kostenlosen Tarif das aktuelle Wetter für jeden Ort. Wir rufen die API aus Peakboard auf und bauen ein Widget mit Wetter-Icons."
date: 2023-03-13 12:00:00 +0200
en_url: /data-integration/weather/weatherapi/
tags: api basics
image: /assets/2023-03-13/title.png
redirect_from:
  - /de/Dynamische-Bilder-laden-und-ein-eigenes-Wetter-Widget-mit-weatherapicom-bauen.html
permalink: /de/datenintegration/wetter/weatherapi/
---
weatherapi.com ist ein Wetterdienst, dessen kostenloser Tarif die aktuellen Bedingungen für jeden Ort nach Name, Koordinaten oder Postleitzahl liefert, samt Link auf ein passendes Wetter-Icon. In diesem Artikel rufen wir die API aus Peakboard auf und bauen ein Wetter-Widget, das dieses Icon dynamisch als Bild lädt. Weitere Wetter-Artikel liegen in unserem Ordner [Wetter](/de/datenintegration/wetter/).

Im Internet gibt es unzählige Dienste, die Wetterinformationen liefern, entweder als Widget oder als API. In diesem Artikel sehen wir uns an, wie wir [weatherapi.com](http://weatherapi.com) nutzen. Der Dienst bietet einen kostenlosen Tarif, mit dem sich grundlegende Wetterinformationen für jeden Ort der Welt abrufen lassen. Wer dieses Tutorial Schritt für Schritt nachvollziehen möchte, braucht eine Anmeldung für den kostenlosen Tarif und einen eigenen API-Schlüssel.

Im [API Explorer](https://www.weatherapi.com/api-explorer.aspx) lässt sich der API-Aufruf, den wir verwenden, ausprobieren. Der einzige Parameter ist der Ort (das kann ein Name, ein Koordinatenpaar oder eine Postleitzahl sein). Der Aufruf, den wir verwenden, lautet

{% highlight url %}
http://api.weatherapi.com/v1/current.json?key=XXX&q=Taipei&aqi=no
{% endhighlight %}

wobei `XXX` der API-Schlüssel ist.

Wir legen ein neues Board an und fügen eine JSON-Datenquelle hinzu. Um Authentifizierung müssen wir uns nicht kümmern, denn der API-Schlüssel in der URL sagt dem Server, wer wir sind.

![Peakboard-JSON-Datenquelle MyWeather ruft current.json von api.weatherapi.com auf, Vorschau mit Standortdaten von Taipei](/assets/2023-03-13/010.png)

Die wichtigsten Parameter sind der Ort (Spalte _name_), die Temperatur (Spalte _temp_c_) und die Wetterbeschreibung (Spalte _text_). Diese lassen sich ganz einfach mit einem einzigen Textfeld mit Titel und Untertitel darstellen. Wie die Temperatur formatiert wird, zeigt der Screenshot. In diesem Fall verwenden wir ein benutzerdefiniertes Format mit der Einheit `°C`, um die Zahl zu verschönern.

![Peakboard-Designer-Textfeld mit den MyWeather-Spalten name, text und temp_c, Dialog Edit format mit eigenem Format ### °C](/assets/2023-03-13/020.png)

Weatherapi.com liefert dem Aufrufer einen Link zu einer Illustration der Wetterlage (z. B. Wolken oder Sonnenschein). Um diese Icons direkt in unserem Board zu verwenden, platzieren wir ein Bild-Control auf dem Canvas. Dann fügen wir einen Link zu einer Webressource hinzu, die das Bild-Control mit einem Standardbild versorgt. Dafür genügt ein beliebiges Bild wie [ein rotes Kreuz](https://upload.wikimedia.org/wikipedia/commons/thumb/5/5f/Red_X.svg/100px-Red_X.svg.png).
Welches Bild das ist, spielt keine Rolle, denn wir überschreiben es mit dem, was die API zurückliefert.

![Peakboard-Designer-Dialog Add web source legt die Ressource GenericWebImage mit einer Wikimedia-URL für das Bildelement an](/assets/2023-03-13/030.png)

Jedes Mal, wenn die Daten von der API abgefragt werden, können wir im _Refreshed_-Event alle nachfolgenden Aktionen anstoßen, etwa das Setzen der URL des Bild-Controls.

![Kontextmenü der JSON-Datenquelle MyWeather im Peakboard Designer, der Eintrag Edit refreshed script ist hervorgehoben](/assets/2023-03-13/040.png)

Hier ist der Baustein, mit dem wir die URL zusammensetzen. Der Wert aus der API enthält eine URL, aber es muss noch `http:` vorangestellt werden, damit die URL gültig ist. Das ergänzen wir einfach und setzen den resultierenden Wert als _Source_-Eigenschaft des Bild-Controls. Das war's!

![Peakboard-Refreshed-Skript setzt Source von MyImageControl auf http: plus die Spalte icon der ersten MyWeather-Zeile](/assets/2023-03-13/050.png)

Und hier ist das Ergebnis:

![Fertiges Peakboard-Wetter-Widget mit Taipei, Partly cloudy, 25 °C und einem dynamisch geladenen Symbol aus Wolke und Mond](/assets/2023-03-13/title.png)

* Download [WeatherAPI.pbmx](/assets/2023-03-13/WeatherAPI.pbmx)
