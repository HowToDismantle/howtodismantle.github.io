---
layout: post
title: "Weather widget built with weatherapi.com and dynamic images"
description: "weatherapi.com delivers current weather for any location on a free plan. We call its API from Peakboard and build a weather widget with dynamic condition icons."
date: 2023-03-13 12:00:00 +0200
tags: api basics
image: /assets/2023-03-13/title.png
redirect_from:
  - /Load-dynamic-images-and-build-your-own-weather-widget-with-weatherapi.com.html
permalink: /data-integration/weather/weatherapi/
---
weatherapi.com is a weather service whose free plan returns the current conditions for any location by name, coordinates or zip code, including a link to a matching condition icon. In this article, we call the API from Peakboard and build a weather widget that loads that icon dynamically as an image. More weather articles are in our [weather](/data-integration/weather/) folder.

There are countless services on the internet that provide weather information, either as a widget or as an API. In this article, we will learn how to use [weatherapi.com](http://weatherapi.com). They offer a free plan to get basic weather information from any location in the world. If you want to follow this tutorial step-by-step, make sure to sign up for the free plan and get your own API key.

The [API explorer](https://www.weatherapi.com/api-explorer.aspx) lets you play around with the API call we will use. The only parameter is the name of the location (it can be a name, a set of coordinates, or a zip code). The call we're using is

{% highlight url %}
http://api.weatherapi.com/v1/current.json?key=XXX&q=Taipei&aqi=no
{% endhighlight %}

where `XXX` is the API key.

Let's create a new board and add a JSON data source. We don't have to deal with authentication, as the API key in the URL tells the server who we are.

![Peakboard JSON data source MyWeather calling current.json on api.weatherapi.com with a preview of Taipei location data](/assets/2023-03-13/010.png)

The most important parameters are location (column _name_), temperature (column _temp_c_), and the weather description (column _text_). We can easily visualize these with a single text box with a title and subtitle. Please check the screenshot for how to format the temperature. In this case, we use a custom format with the unit `°C` to beautify the number.

![Peakboard Designer text box bound to MyWeather name, text and temp_c with Edit format dialog using custom format ### °C](/assets/2023-03-13/020.png)

Weatherapi.com provides the caller with a link to an illustration of the weather condition (e.g. clouds or sunshine). To use these icons directly in our board, we place an image control on the canvas. Then, we add a link to a web resource that will feed the image control with a default image. Just use a generic picture like [a red cross](https://upload.wikimedia.org/wikipedia/commons/thumb/5/5f/Red_X.svg/100px-Red_X.svg.png).
The actual image is unimportant, as we will override it with what the API returns to us.

![Peakboard Designer Add web source dialog creating the GenericWebImage resource from a Wikimedia URL for the image control](/assets/2023-03-13/030.png)

Every time the data is queried from the API, we can use the _Refreshed_-event to arrange all proceeding actions, like setting the URL of the image control. 

![Peakboard Designer Explorer context menu of the MyWeather JSON data source with the Edit refreshed script entry highlighted](/assets/2023-03-13/040.png)

Here's the block we're using to build the URL. The value of the API comes with a URL, but `http:` needs to be added to make the URL valid. So we just add it and set the resulting value as the _Source_ proerty of the image control. That's it!

![Peakboard refreshed script block setting Source of MyImageControl to http: joined with the icon column of MyWeather](/assets/2023-03-13/050.png)

And here's the result:

![Finished Peakboard weather widget showing Taipei, Partly cloudy, 25 °C and a dynamically loaded cloud and moon icon](/assets/2023-03-13/title.png)

* Download [WeatherAPI.pbmx](/assets/2023-03-13/WeatherAPI.pbmx)

