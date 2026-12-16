---
title: "Power-BI-Berichte in Peakboard dynamisch filtern"
description: "Power-BI-Berichte in Peakboard lassen sich zur Laufzeit filtern. Wir bauen die JSON-Filter des Power-BI-Controls und ändern sie aus Peakboard-Skripten."
date: 2024-09-07 12:00:00 +0200
en_url: /microsoft-365/power-bi/filters/
tags: office365 
image: /assets/2024-09-07/title.png
read_more_links:
  - name: Best Practice - Power BI für die Integration von Karten nutzen
    url: /de/microsoft-365/power-bi/karten/
  - name: Power BI Filter-API
    url: https://learn.microsoft.com/de-de/power-bi/developer/visuals/filter-api
  - name: Gute Filterbeispiele auf GitHub (in der readme.md) (Englisch)
    url: https://github.com/Microsoft/powerbi-models
downloads:
  - name: PowerBISalesReport.pbmx
    url: /assets/2024-09-07/PowerBISalesReport.pbmx
  - name: SalesReport.pbix
    url: /assets/2024-09-07/SalesReport.pbix
redirect_from:
  - /de/Der-grosse-Daten-Tango-Power-BI-und-Peakboard-mit-Filtern-meisterhaft-integrieren.html
permalink: /de/microsoft-365/power-bi/filter/
---
Ein mit dem Power-BI-Control von Peakboard eingebetteter Bericht lässt sich über ein JSON-Array von Filtern einschränken, und seit dem dritten Quartal 2024 können diese Filter zur Laufzeit dynamisch gesetzt werden. In diesem Artikel betten wir einen Beispiel-Vertriebsbericht ein, erklären den Aufbau des Filter-JSON und ändern die Filter aus einer Peakboard-Anwendung. Weitere Artikel liegen in unserem Ordner [Power BI](/de/microsoft-365/power-bi/).

Vor langer Zeit haben wir gezeigt, wie sich [Power-BI-Karten in Peakboard-Anwendungen](/de/microsoft-365/power-bi/karten/) nutzen lassen. In diesem Artikel geht es um einen weiteren Aspekt der Power-BI-Integration: Filter.

Seit Q3 2024 können Peakboard-Benutzer dynamische Filter setzen.

## Anforderungen und Voraussetzungen

Das Power-BI-Blatt, das wir verwenden, ist nur ein Demo-Board auf Basis von Verkaufstransaktionen, mit Diagrammen, Tabellen und einigen Filtern. Das [Power-BI-Blatt](/assets/2024-09-07/SalesReport.pbix) steht zum Download bereit, um die Schritte nachzuvollziehen.

Um diesen PBI-Bericht in Peakboard einzubinden, sind folgende Schritte nötig:
1. Den Bericht ins Microsoft Fabric Portal hochladen.
2. Die Schritte aus der [Power-BI-Hilfe](https://help.peakboard.com/controls/Extended/en-power-bi.html) durchgehen:
    1. Anwendungs-ID, Mandanten-ID und Benutzer-Zugangsdaten besorgen.
    2. Mit den IDs und Zugangsdaten aus dem Peakboard Designer heraus auf den gehosteten Power-BI-Bericht zugreifen.
3. Arbeitsbereich und Bericht auswählen.

![Einstellungen des Peakboard-Power-BI-Controls mit Shared Workspace DismantleWorkspace und Bericht SalesReport](/assets/2024-09-07/010.png)

Im Tab **Report settings** können wir Filter auf den Bericht anwenden. Die Filter werden als JSON-Strings aufgebaut.

![Reiter Report settings des Peakboard-Power-BI-Controls mit JSON-Filter auf financials, Country In Canada und India](/assets/2024-09-07/020.png)

## Filter

Die Filter sind eigentlich ein Array von Filtern in eckigen Klammern. Hier die Grundform des JSON, das in der Filter-Eigenschaft des PBI-Controls verwendet werden kann:

{% highlight json %}
[
      Filter 1 ...
    ,
      Filter 2 ...
]
{% endhighlight %}

Es gibt zwei Arten von Filtern:
* **Einfacher Filter**, der bestimmte Einzelwerte auswählt.
* **Komplexer Filter**, der mehrere Bedingungen hat.

Das folgende Beispiel zeigt einen einfachen Filter mit zwei Einzelwerten, "Canada" und "India". Das Target beschreibt Tabelle und Spalte im PBI-Datenmodell.

{% highlight json %}
{
    "target": {
        "table": "financials",
        "column": "Country"
    },
    "operator": "In",
    "values": ["Canada", "India"]
}
{% endhighlight %}

Die komplexen Filter sind etwas aufwendiger, weil wir mehrere Bedingungen angeben können, die mit einem logischen Operator verknüpft sind:

{% highlight json %}
{
    "target": {
        "table": "financials",
        "column": "Units Sold"
    },
    "logicalOperator": "And",
    "conditions": [
        {
            "operator": "GreaterThan",
            "value": "150"
        },
        {
            "operator": "LessThan",
            "value": "201"
        }
    ]
}
{% endhighlight %}

Ein letztes Beispiel zeigt, wie Datumsfelder in einem komplexen Filter verwendet werden:

{% highlight json %}
{
  "target": {
    "table": "Time",
    "column": "Date"
  },
  "logicalOperator": "And",
  "conditions": [
    {
      "operator": "GreaterThan",
      "value": "2014-06-01T07:00:00.000Z"
    }
  ]
}
{% endhighlight %}

Einfache und komplexe Filter werden ganz ähnlich erstellt und miteinander kombiniert, wie ein menschlicher Benutzer eines PBI-Dashboards Filter anwenden würde. Wenn wir das im Hinterkopf behalten, ist das passende JSON für den eigenen PBI-Bericht schnell gefunden.

## Filter dynamisch machen

In den meisten Fällen brauchen wir einen dynamischen Filter statt eines festen JSON-Strings. In der Filter-Eigenschaft des Power-BI-Controls von Peakboard lassen sich dynamische Platzhalter verwenden. Die [beigefügte PBMX](/assets/2024-09-07/PowerBISalesReport.pbmx) enthält die folgenden Beispiele zum Ausprobieren.

Im ersten Beispiel machen wir das Land dynamisch:

{% highlight json %}
[
{ "target": { "table": "financials", "column": "Country" },
"operator": "In", "values": ["#[CountryFilter]#"]}
]
{% endhighlight %}

![Peakboard-Power-BI-Filter als JSON mit dem Platzhalter der Variable CountryFilter für die Spalte Country](/assets/2024-09-07/030.png)

Um den Filter zur Laufzeit zu setzen und zu aktivieren, setzen wir den Inhalt der Variable und rufen dann `UpdateFilters` auf, um das Control zu aktualisieren:

![Peakboard-Bausteine und Lua setzen CountryFilter auf Canada und rufen UpdateFilters am Power-BI-Control MyPBI auf](/assets/2024-09-07/040.png)

Wird es anspruchsvoller als das bloße Austauschen einzelner Werte, können wir den ganzen JSON-String dynamisch machen:

![Peakboard-Power-BI-Control, Report settings, das gesamte Filterfeld enthält nur den Platzhalter der Variable ComplexFilter](/assets/2024-09-07/050.png)

Den ganzen JSON-String bauen wir dann mit Building Blocks oder LUA zusammen:

![Peakboard-Skript des Buttons 2013 und 2014 setzt ComplexFilter auf einen JSON-Jahresfilter mit Or, dann UpdateFilters](/assets/2024-09-07/060.png)

## Fazit

Dynamische Filter über JSON-Strings zu setzen, ist ein idealer Weg, Power-BI-Dashboards vollständig und dynamisch in Peakboard-Anwendungen zu integrieren. Den richtigen dynamischen JSON-String zu bauen, kann eine Herausforderung sein, vor allem weil die Filter-Engine von Power BI keinerlei Hinweise gibt, wenn das JSON fehlerhaft ist oder von der Engine nicht verstanden wird.

![Peakboard-App mit eingebettetem Power-BI-Bericht My Sales Report und Filter-Buttons Canada, France, Germany](/assets/2024-09-07/result.gif)
