---
title: "Matomo Reporting API mit XML in Peakboard auswerten"
description: "Die Matomo Reporting API liefert Webanalyse-Daten in mehreren Verdichtungsstufen. Wir erzeugen ein Token und lesen die Berichte mit der XML-Datenquelle."
date: 2023-08-29 12:00:00 +0200
en_url: /data-integration/rest-api/matomo-reporting-api/
tags: api basics
image: /assets/2023-08-29/title.png
read_more_links:
  - name: Referenz der Reporting API (Englisch)
    url: https://developer.matomo.org/api-reference/reporting-api
downloads:
  - name: MatomoBoard.pbmx (API Token is removed)
    url: /assets/2023-08-29/MatomoBoard.pbmx
redirect_from:
  - /de/Die-Matomo-Reporting-API-mit-XML-Verarbeitung-nutzen.html
permalink: /de/datenintegration/rest-api/matomo-reporting-api/
---
Die Matomo Reporting API gibt Zugriff auf die Besucherstatistiken einer Matomo-Webanalyse in mehreren Verdichtungsstufen, abgesichert mit einem API-Token, das ein Matomo-Administrator ausstellt. In diesem Artikel erzeugen wir das Token, rufen die API auf und verarbeiten ihre XML-Antwort mit der XML-Datenquelle von Peakboard. Weitere APIs liegen in unserem Ordner [REST API](/de/datenintegration/rest-api/).

Neben Google Analytics ist Matomo der Goldstandard, wenn es darum geht, das Besucherverhalten auf einer Website zu erfassen und auszuwerten. Dieser Artikel gibt eine kurze Einführung in die Matomo Reporting API. Diese API bietet Zugriff auf die Analysedaten in verschiedenen Aggregationsstufen.

Am besten greifen wir auf diese Daten über die XML-Datenquelle in Peakboard zu. Deshalb behandeln wir auch dazu ein paar Grundlagen.

## Matomo-Backend

Für die API-Aufrufe brauchen wir ein API-Token. Um eines auszustellen, sind Administratorrechte in Matomo nötig.

Im Matomo-Backend navigieren wir zu *Administration* -> *Personal* -> *Security* und scrollen ganz nach unten. Hier lässt sich mit einer kurzen Beschreibung ein neues Token ausstellen. Das Token heben wir für später auf.

![Matomo-Seite Auth tokens in den Sicherheitseinstellungen mit dem Button Create New Token für die Peakboard-API-Verbindung](/assets/2023-08-29/010.png)

Am einfachsten verschaffen wir uns einen Überblick über die API-Seite im Administrations-Backend: *Platform* -> *API*. Dort sind mehrere Module installiert, die jeweils unterschiedliche Themen in Matomo abdecken (z. B. Ziele, Formulare, Seiten).


### Live

Zum Einstieg sehen wir uns ein sehr einfaches API-Modul an. Es heißt **Live** und liefert die Zahl der Besucher und Seiten der letzten `X` Minuten. Damit lassen sich grundlegende Echtzeit-Informationen zum Traffic der Website abrufen.

![Matomo-API-Übersicht zu Module Live, die Methode Live.getCounters ist als erster Aufruf für das Peakboard-Board markiert](/assets/2023-08-29/020.png)

Hier ist der Aufruf für die Zähler der letzten 30 Minuten. Zur Authentifizierung übergeben wir das API-Token aus dem vorherigen Schritt (`MyToken` wird durch das eigene Token ersetzt). Weitere Authentifizierung ist nicht nötig, was sehr bequem ist. Über die Links auf der API-Übersichtsseite lässt sich mit den API-Aufrufen gut experimentieren.

{% highlight url %}
https://matomo.mywebsite.com/index.php?module=API&
  method=Live.getCounters&idSite=2&lastMinutes=30&
  format=xml&token_auth=MyToken
{% endhighlight %}

Das zurückgegebene XML sieht so aus:

{% highlight xml %}
<result>
	<row>
		<visits>18</visits>
		<actions>40</actions>
		<visitors>16</visitors>
		<visitsConverted>0</visitsConverted>
	</row>
</result>
{% endhighlight %}


### VisitsSummary

Als Nächstes sehen wir uns das Modul `VisitsSummary` und seine Methode `getVisits` an. Mit `getVisits` lassen sich klassische Website-Reports abrufen, etwa die Zahl der täglichen Besucher in den letzten 60 Tagen. Diese Daten können wir später in ein schönes Liniendiagramm verwandeln. Hier ist der Aufruf:

{% highlight url %}
https://matomo.mywebsite.com/index.php?module=API&
  method=VisitsSummary.getVisits&idSite=2&period=day&
  date=last60&format=xml&token_auth=MyToken
{% endhighlight %}

Und hier das zurückgegebene XML:

{% highlight xml %}
<results>
	<result date="2023-06-16">16</result>
	<result date="2023-06-17"/>
	<result date="2023-06-18">1</result>
	<result date="2023-06-19">30</result>
	<result date="2023-06-20">32</result>
    </more data>....
</results>
{% endhighlight %}

## Die Datenquelle im Peakboard Designer anlegen

Im Peakboard Designer verarbeiten wir die Daten mit einer einfachen XML-Datenquelle.

Der folgende Screenshot zeigt den ersten Aufruf. Der Trick besteht darin, im XML den Pfad zu finden, der die gewünschten Daten angibt. Dazu genügt ein Klick auf den Wertehilfe-Button beim Pfad. Dort lässt sich die XML-Hierarchie durchsuchen und der gewünschte Zweig samt Werten auswählen.

![Peakboard-XML-Datenquelle ruft Live.getCounters auf, Dialog Select XML element mit Pfad ./result/row und vier Spalten](/assets/2023-08-29/030.png)

Damit erhalten wir eine Tabelle mit einer einzigen Zeile:

![Vorschau der Peakboard-XML-Datenquelle mit einer Zeile Matomo-Zähler: visits 5, actions 9, visitors 5, visitsConverted 0](/assets/2023-08-29/040.png)

Dasselbe machen wir für den zweiten Aufruf:

![Peakboard-XML-Datenquelle für VisitsSummary.getVisits mit Pfad ./results/result, Attribut date und Element result als Spalten](/assets/2023-08-29/050.png)

Das XML ist hier allerdings etwas anders aufgebaut, deshalb bekommen wir eine Tabelle zurück. Wichtig ist, dass wir den Datentyp der Besucherzahl von *String* (der Standardeinstellung) auf *Number* ändern. Später verwenden wir diese Tabelle direkt in einem Diagramm, und für die y-Achse sind nur Zahlen zulässig.

![Vorschau der Peakboard-XML-Datenquelle mit täglichen Matomo-Besuchen, Spalte result von String auf Number umgestellt](/assets/2023-08-29/060.png)

Das Canvas ist schnell vorbereitet. Die Zahl der Echtzeit-Besucher zeigt ein einfaches Textfeld mit Titel und Untertitel (oben links). Das Diagramm ist ein einfaches Spline-Diagramm, das direkt an die zweite Datenquelle gebunden ist. Wer sich für weitere Details interessiert, kann die PBMX-Datei herunterladen (siehe unten auf der Seite).

![Peakboard-Designer-Dialog Edit chart series bindet eine Spline-Reihe an DailyVisits mit X-Achse date und Y-Achse result](/assets/2023-08-29/070.png)

Und so sieht das Endergebnis aus:

![Fertiges Peakboard-Matomo-Dashboard mit Besuchern der letzten 60 Minuten und Spline-Diagramm der täglichen Besuche](/assets/2023-08-29/080.png)
