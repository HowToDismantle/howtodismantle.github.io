---
title: "Wetterdaten von openweathermap.org in Peakboard anzeigen"
description: "openweathermap.org bietet kostenlose Wetter-Endpunkte. Wir zeigen Wetter und Vorhersage in Peakboard, rechnen Sonnenzeiten um und setzen Icons mit LUA."
date: 2025-05-20 01:00:00 +0200
en_url: /data-integration/weather/openweathermap/
tags: api lua
image: /assets/2025-05-20/title.png
image_landscape: /assets/2025-05-20/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Openweathermap.org-API für das aktuelle Wetter (Englisch)
    url: https://openweathermap.org/current
  - name: Openweathermap.org-API für die Vorhersage (Englisch)
    url: https://openweathermap.org/forecast16
  - name: Zeit- und Datumsformatierung in LUA (Englisch)
    url: https://www.lua.org/pil/22.1.html
downloads:
  - name: WeatherForecast.pbmx
    url: /assets/2025-05-20/WeatherForecast.pbmx
redirect_from:
  - /de/Bei-Wind-und-Wetter-Wetterdaten-mit-openweathermaporg-und-Peakboard-visualisieren.html
permalink: /de/datenintegration/wetter/openweathermap/
---
OpenWeatherMap bietet eine Wetter-API mit kostenlosen Endpunkten für das aktuelle Wetter und eine mehrtägige Vorhersage an jedem Ort der Erde, innerhalb eines Kontingents. In diesem Artikel legen wir ein Konto an, zeigen aktuelles Wetter und Vorhersage in Peakboard, rechnen Sonnenauf- und -untergang um und setzen die Wetter-Icons dynamisch mit LUA. Weitere Wetter-Artikel liegen in unserem Ordner [Wetter](/de/datenintegration/wetter/).

[OpenWeatherMap](https://openweathermap.org) bietet eine einfache, leicht zu nutzende API, die Wetterdaten für jeden Ort der Erde liefert. Diese API läuft im Hintergrund vieler Websites und Anwendungen. Und das Beste daran: Einige der API-Endpunkte sind kostenlos nutzbar, solange ein bestimmtes Kontingent nicht überschritten wird.

In diesem Artikel zeigen wir, wie wir die OpenWeatherMap-API für das aktuelle Wetter nutzen und wie wir eine Wettervorhersage für die nächsten Tage bauen. Außerdem geht es darum, wie wir mit LUA Zeitangaben formatieren und ein Bild dynamisch setzen. Hier schon einmal eine Vorschau auf das fertige Ergebnis:

![Peakboard-Wetter-Dashboard mit heutigem klarem Himmel, Tiefst- und Höchstwert, Wind, Sonnenauf- und -untergang und Vorhersage](/assets/2025-05-20/010.png)

## Account einrichten

Zuerst legen wir einen Account auf [openweathermap.org](https://openweathermap.org) an. Dann klicken wir bei den gewünschten APIs auf die **Subscribe**-Buttons:
* **Current Weather Data**
* **Daily Forecast 16 days**

![OpenWeatherMap-API-Seite mit Subscribe-Buttons für Current Weather Data und Daily Forecast 16 days zur Nutzung in Peakboard](/assets/2025-05-20/015.png)

Als Nächstes wechseln wir zum Reiter **API Keys**. Dort erzeugen wir einen neuen API-Schlüssel und notieren ihn uns.

![OpenWeatherMap-Konto, Reiter Services mit dem kostenlosen Weather-Plan für aktuelles Wetter und Vorhersage für Peakboard](/assets/2025-05-20/020.png)

![OpenWeatherMap-Reiter API keys mit verdecktem aktivem Schlüssel und Formular Create key mit dem Button Generate für Peakboard](/assets/2025-05-20/030.png)

## Die Datenquelle für das aktuelle Wetter vorbereiten

Im Peakboard Designer legen wir eine neue JSON-Datenquelle an. Sie dient für unseren API-Aufruf zum aktuellen Wetter.

Das ist die Basis-URL:
```url
https://api.openweathermap.org
```

Das ist der URL-Pfad:
```url
/data/2.5/weather?q={city}&units=metric&appid={APIKey}
```
Wir ersetzen `{city}` durch den Namen der gewünschten Stadt und `{APIKey}` durch den API-Schlüssel von vorhin.
Außerdem wollen wir metrische Einheiten, also setzen wir das Feld `units` auf `metric`. Die API unterstützt auch geografische Koordinaten und weitere Funktionen. Mehr dazu steht in der [API-Dokumentation](https://openweathermap.org/current).

Hier ist unser API-Aufruf. Er erzeugt eine Tabelle mit genau einer Zeile, die die Wetterdaten für die angegebene Stadt enthält.
```url
http://api.openweathermap.org/data/2.5/weather?q=Taipei&units=metric&appid=59067774c1363255
```

![Peakboard-JSON-Datenquelle WeatherActual ruft den OpenWeatherMap-Endpunkt weather für Taipei auf, Vorschau mit einer Zeile](/assets/2025-05-20/040.png)

## Sonnenauf- und Sonnenuntergangszeit umwandeln

Die Zeiten für Sonnenaufgang und Sonnenuntergang müssen in einen sauber formatierten String mit Ortszeit umgewandelt werden. Die API liefert aber nur Unix-Zeitstempel. Deshalb legen wir unterhalb der ursprünglichen Quelle einen Dataflow an und fügen einen Schritt hinzu, der die Zeit umrechnet und passend formatiert:

{% highlight lua %}
return os.date('%H:%M', item.sunrise + item.timezone)
{% endhighlight %}

Das ist eine einzige Zeile LUA-Code. Wir rechnen die Sonnenaufgangszeit in die gewünschte Zeitzone um und formatieren sie als `HH:MM`. Dasselbe machen wir dann für die Sonnenuntergangszeit.

![Peakboard-Dataflow WeatherActualWithTime mit Update-column-Schritten, die sunrise und sunset per os.date in HH:MM umwandeln](/assets/2025-05-20/050.png)

## Controls hinzufügen

Um die Wetterdaten anzuzeigen, fügen wir Symbole und Textboxen hinzu. Außerdem setzen wir passende Suffixe, etwa das Grad-Celsius-Zeichen für Temperaturen.

![Peakboard-Designer-Wetterbildschirm mit Textfeld für die Tiefsttemperatur und Dialog Custom format mit dem Suffix °C](/assets/2025-05-20/060.png)

Zum Schluss fügen wir mit einem Image-Control die dynamischen Wettersymbole hinzu. Die API liefert ein Feld namens `icon`, das einen [Symbolcode](https://openweathermap.org/weather-conditions) enthält. Mit diesem Code holen wir uns das passende Symbol, indem wir ihn in diese URL einsetzen:
```url
https://openweathermap.org/img/wn/{code}@2x.png
```

Diese URL liefert zum Beispiel das Symbol für "Regen" (Code `10d`):
```url
https://openweathermap.org/img/wn/10d@2x.png
```

Für das Refreshed-Event der Datenquelle legen wir Building Blocks an. Sie erzeugen die URL des Symbols und setzen anschließend die Quelle des Image-Controls auf diese URL:

![Peakboard-Refreshed-Skript von WeatherActual setzt Source von imgCurrentWeather auf die OpenWeatherMap-Symbol-URL mit @2x.png](/assets/2025-05-20/080.png)

Hier die LUA-Variante:

{% highlight lua %}
screens['Screen1'].imgCurrentWeather.source = table.concat({'http://openweathermap.org/img/wn/', data.WeatherActual[0].icon, '@2x.png'})
{% endhighlight %}

## Die Wettervorhersage vorbereiten

Für die tägliche Vorhersage ändern wir den Aufruf leicht: Im Endpunkt verwenden wir `forecast` statt `weather`. Der Rest der Logik bleibt gleich. Dieses Beispiel zeigt, wie wir statt des Stadtnamens geografische Koordinaten verwenden:

```url
http://api.openweathermap.org/data/2.5/forecast/daily?lat=25.0375198&lon=121.5636796&units=metric&appid=59067774c13632559
```

![Peakboard-JSON-Datenquelle WeatherForecast ruft forecast/daily mit Breiten- und Längengrad auf, Pfad list und Zeilen pro Tag](/assets/2025-05-20/070.png)

Die tägliche Vorhersage wollen wir als Liste darstellen. Dazu wandeln wir den Unix-Zeitstempel in einen Wochentag um und zeigen diesen an. Genau wie beim aktuellen Wetter erledigen wir das für die Spalte `dt` in einem Dataflow und aktualisieren die Spalte mit `return os.date('%a', item.dt )`. Das Zeichen `%a` steht für den Wochentag.

![Peakboard-Dataflow ForecastWithDate mit Update-column-Schritt, der den Zeitstempel dt per os.date zum Wochentag macht](/assets/2025-05-20/090.png)

Als Nächstes fügen wir eine Styled List hinzu, die für jede Zeile einen Eintrag erzeugt. Das Prinzip ist dasselbe wie bei der ersten Datenquelle. Wir fügen mehrere formatierte Werte sowie ein Image-Control hinzu.

![Peakboard-Styled-List mit Datenquelle ForecastWithDate, der Vorlageneditor zeigt die Vorhersagezeile und das Bild imgForecast](/assets/2025-05-20/100.png)

Die URL eines Bildes lässt sich nicht an ein Image-Control binden, so wie wir es mit den anderen Spalten der Datenquelle tun. Um den Bildinhalt auf die dynamisch erzeugte URL zu setzen, verwenden wir deshalb das Refreshed-Skript des Dataflows.

![Peakboard-Refreshed-Skript von ForecastWithDate durchläuft alle Zeilen und setzt die Quelle von imgForecast in listForecast](/assets/2025-05-20/110.png)

Hier der LUA-Code. Wir durchlaufen die Tabelle und setzen die URL für jeden vorhergesagten Tag.

{% highlight lua %}
local i = 0

for index = 0, data.ForecastWithDate.count - 1 do
	Screens['Screen1'].listForecast[index].imgForecast.source = "http://openweathermap.org/img/wn/" .. data.ForecastWithDate[index].icon .. "@2x.png"
end
{% endhighlight %}

## Ergebnis und Erweiterungen

Wie wir sehen, ist die OpenWeatherMap-API leicht zu nutzen. Es gibt noch viele weitere Funktionen, die wir hier nicht erwähnt haben, zum Beispiel verschiedene Symbolstile, Wind, Böen, andere Wetterphänomene und Temperaturkurven. Außerdem führt die API-Dokumentation noch viele weitere API-Endpunkte auf.

![Peakboard-Wetter-Dashboard mit heutigem klarem Himmel, Tiefst- und Höchstwert, Wind, Sonnenauf- und -untergang und Vorhersage](/assets/2025-05-20/010.png)

