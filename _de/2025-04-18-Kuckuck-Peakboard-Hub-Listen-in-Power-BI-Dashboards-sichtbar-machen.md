---
title: "Peakboard-Hub-Listen in Power BI auswerten"
description: "Peakboard-Hub-Listen in Power BI: Wir tauschen den API-Schlüssel gegen ein Token, laden die Listen über die Hub-API und machen daraus eine Tabelle."
date: 2025-04-18 03:00:00 +0200
en_url: /microsoft-365/power-bi/hub-lists/
tags: api peakboardhub peakboardhubapi office365
image: /assets/2025-04-18/title.png
image_landscape: /assets/2025-04-18/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Swagger-Portal der Peakboard Hub API (Englisch)
    url: https://api.peakboard.com/public-api/index.html
  - name: YouTube - Einstieg in die Sprache M in Power Query, von den Grundlagen bis zu fortgeschrittenen Themen (Englisch)
    url: https://www.youtube.com/watch?v=N8qYRSqRz84&ab_channel=DhruvinShah
  - name: Cracking the code - Teil II - Funktionen per Peakboard Hub API aus der Ferne aufrufen
    url: /de/peakboard-hub/hub-api/funktionen-aufrufen/
downloads:
  - name: StockInfoPowerBI.pbix
    url: /assets/2025-04-18/StockInfoPowerBI.pbix
redirect_from:
  - /de/Kuckuck-Peakboard-Hub-Listen-in-Power-BI-Dashboards-sichtbar-machen.html
permalink: /de/microsoft-365/power-bi/hub-listen/
---
Power BI liest Daten aus Listen des Peakboard Hub über die Peakboard Hub API: Ein Power-Query-Skript tauscht den API-Schlüssel gegen ein Zugriffstoken, fordert die Listendaten als JSON an und wandelt sie in eine Tabelle um. In diesem Artikel bauen wir diese Abfrage Schritt für Schritt und nutzen das Ergebnis in einem Power-BI-Bericht. Die Grundlagen der API erklärt unser [Einstieg in die Peakboard Hub API](/de/peakboard-hub/hub-api/erste-schritte/).

Der Peakboard Hub ist nicht nur für die Verwaltung von Boxen da. Oft dient er auch als Datenspeicher. Und wo Daten gespeichert werden, ist die Datenanalyse nicht weit. Genau darum geht es heute: Wir zeigen, wie Power BI Daten verarbeiten kann, die im Peakboard Hub gespeichert sind.

Für diesen Artikel setzen wir die Grundlagen der Peakboard Hub API voraus, vor allem diese Punkte:
* Wie wir einen API-Key bekommen.
* Wie wir uns am API-Backend authentifizieren.
* Wie wir ein Access Token erhalten.
* Wie wir den eigentlichen API-Aufruf absetzen.

Diese Grundlagen erklären wir in unserem [Einstiegsartikel zum Peakboard Hub](/de/peakboard-hub/hub-api/erste-schritte/).

Die Beispielliste für den heutigen Artikel heißt StockInfo und ist im folgenden Screenshot zu sehen. Sie enthält drei nützliche Spalten: `MaterialNo`, `Quantity` und `Locked`.

Die Power-BI-Lösung, die wir bauen, ist generisch. Der fertige Befehl lässt sich übernehmen, und mit einem anderen Tabellennamen funktioniert er genauso mit jeder anderen Tabelle.

![Peakboard-Hub-Liste StockInfo mit den Spalten ID, MaterialNo, Quantity und einer Checkbox-Spalte Locked für vier Materialien](/assets/2025-04-18/010.png)

## Die Power-BI-Tabelle anlegen

In Power BI legen wir eine neue Tabelle mit einer leeren Abfrage an:

![Power-BI-Dialog Get Data in der Kategorie Other mit markiertem Connector Blank Query zum Lesen von Peakboard-Hub-Daten](/assets/2025-04-18/020.png)

In der Abfrage wechseln wir in den erweiterten Editor, um den zugrunde liegenden Befehl zu bearbeiten. Dieses Skript enthält genau einen Befehl, den wir für den API-Aufruf anpassen müssen. Wer mit diesen M-Abfragen in Power BI noch nicht vertraut ist, findet in diesem [Video über M-Abfragen](https://www.youtube.com/watch?v=N8qYRSqRz84&ab_channel=DhruvinShah) eine Einführung.

![Power-Query-Reiter View mit dem Button Advanced Editor, der Query1 mit leerer Source öffnet, vor dem Peakboard-Hub-Aufruf](/assets/2025-04-18/030.png)

Der Befehl, den wir bauen, besteht aus 3 Schritten:

1. Den API-Key in ein Access Token umwandeln.
2. Die Daten der Liste als JSON-String abrufen.
3. Den JSON-String in eine Tabelle umwandeln.

Wir sehen uns jeden der 3 Teile einzeln an.

![Power-Query-Advanced-Editor mit dem M-Skript StockInfo in drei Teilen für Token, Peakboard-Hub-Abruf und Tabelle](/assets/2025-04-18/040.png)

## Den API-Key in ein Access Token umwandeln

{% highlight text %}
url = "https://api.peakboard.com/public-api/v1/auth/token",
headers = [ apiKey = "3302004a473aa8a1caade971b74089a3012f54e4" ],
options = [ Headers = headers ],
response = Json.Document(Web.Contents(url, options)),
AccessToken = response[accessToken],
{% endhighlight %}

1. Wir geben den API-Endpunkt an, über den wir ein Token bekommen.
2. Wir bauen eine Liste von Headern mit einem einzigen Eintrag: dem API-Key.
3. Wir packen die Liste der Header in eine Liste von Optionen.
4. Wir rufen den Endpunkt mit der Liste der Optionen auf.
5. Die Antwort bildet den Objektbaum des JSON-Antwortstrings ab. Über eckige Klammern holen wir das Access Token aus der Antwort.

## Die Daten der Liste als JSON-String abrufen

{% highlight text %}
listurl = "https://api.peakboard.com/public-api/v1/lists/list?Name=stockinfo",
listheaders = [ Authorization  = "Bearer " & AccessToken ],
listoptions = [ Headers = listheaders ],
listresponse = Json.Document(Web.Contents(listurl, listoptions)),
{% endhighlight %}

Das Abrufen der Daten läuft ähnlich ab wie das Abrufen des Access Tokens. Diesmal müssen wir aber statt des API-Keys einen `Authorization`-Header mitgeben. Ist die Anfrage erfolgreich, enthält `listresponse` den JSON-String mit den Daten der Liste.

## Den JSON-String in eine Tabelle umwandeln

So sieht der JSON-String aus. Die Metadaten und die Tabelle sind auf zwei Arrays verteilt. Die Tabellendaten liegen als Schlüssel-Wert-Paare vor.

{% highlight json %}
{
  "columns": [
    {
      "name": "ID",
      "elementName": "ID",
      "type": "Number"
    },
    {
      "name": "MaterialNo",
      "elementName": "MaterialNo",
      "type": "String"
    },
    {
      "name": "Quantity",
      "elementName": "Quantity",
      "type": "Number"
    },
    {
      "name": "Locked",
      "elementName": "Locked",
      "type": "Boolean"
    }
  ],
  "items": [
    [
      {
        "column": "ID",
        "value": 4
      },
      {
        "column": "MaterialNo",
        "value": "4716"
      },
      {
        "column": "Quantity",
        "value": 810
      },
      {
        "column": "Locked",
        "value": true
      }
    ]
  ]
}
{% endhighlight %}

Und so sieht der Code aus, der den String in eine Tabelle umwandelt:

{% highlight text %}
Columns = listresponse[columns],
Items = listresponse[items],
ColumnNames = List.Transform(Columns, each [name]),
RecordsList = List.Transform(Items, each 
    Record.FromList(
        List.Transform(_, (item) => item[value]), 
        ColumnNames
    )
),
ResultTable = Table.FromRecords(RecordsList)
{% endhighlight %}

1. Wir wandeln die beiden Arrays in zwei Listen um, die die Spaltenköpfe und die Einträge enthalten.
2. Beide Listen bearbeiten wir mit der Funktion `List.Transform`, die eine Funktion auf jedes Element der Liste anwendet.
  * Bei den Spalten holen wir den `name` heraus.
  * Bei den Daten ist ein Schritt mehr nötig. Den Wert einer Tabellenzelle bekommen wir über `item[value]`. Damit haben wir eine Liste von Werten. Mit `Record.FromList` machen wir aus dieser Liste von Werten einen einzelnen Datensatz.
3. Mit einem weiteren `List.Transform` fügen wir alle einzelnen Datensätze zu einer neuen Tabelle zusammen.

## Ergebnis

Der Befehl lässt sich leicht für jede beliebige Tabelle anpassen, indem wir den API-Key und den Namen der Tabelle ändern.

Hier der vollständige Befehl als Referenz und zum Kopieren:

{% highlight text %}
let
    url = "https://api.peakboard.com/public-api/v1/auth/token",
    headers = [ apiKey = "3302004a473aa8a1caade971b74089a3012f54e4" ],
    options = [ Headers = headers ],
    response = Json.Document(Web.Contents(url, options)),
    AccessToken = response[accessToken],
    listurl = "https://api.peakboard.com/public-api/v1/lists/list?Name=stockinfo",
    listheaders = [ Authorization  = "Bearer " & AccessToken ],
    listoptions = [ Headers = listheaders ],
    listresponse = Json.Document(Web.Contents(listurl, listoptions)),
    Columns = listresponse[columns],
    Items = listresponse[items],
    ColumnNames = List.Transform(Columns, each [name]),
    RecordsList = List.Transform(Items, each 
        Record.FromList(
            List.Transform(_, (item) => item[value]), 
            ColumnNames
        )
    ),
    ResultTable = Table.FromRecords(RecordsList)
in
    ResultTable
{% endhighlight %}

Und so sieht das Endergebnis in der Vorschau von Power BI aus:

![Power-Query-Vorschau der Tabelle StockInfo aus dem Peakboard Hub mit ID, MaterialNo, Quantity, Locked und allen Applied Steps](/assets/2025-04-18/050.png)
