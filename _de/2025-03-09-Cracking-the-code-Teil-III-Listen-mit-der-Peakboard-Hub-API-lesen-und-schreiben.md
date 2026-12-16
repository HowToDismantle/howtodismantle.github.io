---
title: "Listen mit der Peakboard Hub API lesen und schreiben"
description: "Die Listen-Endpunkte der Peakboard Hub API: Wir lesen Hub-Listen, fragen sie per SQL ab, legen neue Datensätze an, ändern bestehende und löschen sie von außen."
date: 2025-03-09 03:00:00 +0200
en_url: /peakboard-hub/hub-api/lists/
tags: api peakboardhub peakboardhubapi
image: /assets/2025-03-09/title.png
read_more_links:
  - name: Swagger-Portal der Peakboard Hub API (Englisch)
    url: https://api.peakboard.com/public-api/index.html
  - name: Cracking the code - Teil I - Erste Schritte mit der Peakboard Hub API
    url: /de/peakboard-hub/hub-api/erste-schritte/
  - name: Cracking the code - Teil II - Funktionen per Peakboard Hub API aus der Ferne aufrufen
    url: /de/peakboard-hub/hub-api/funktionen-aufrufen/
redirect_from:
  - /de/Cracking-the-code-Teil-III-Listen-mit-der-Peakboard-Hub-API-lesen-und-schreiben.html
permalink: /de/peakboard-hub/hub-api/listen/
---
Die Peakboard Hub API hat Endpunkte, um Hub-Listen zu lesen, per SQL abzufragen und ihre Datensätze anzulegen, zu ändern und zu löschen, sodass andere Systeme Hub-Listen als gemeinsamen Datenspeicher nutzen. Im dritten Teil unserer Reihe zur [Hub API](/de/peakboard-hub/hub-api/) gehen wir jeden Endpunkt mit einer Beispielanfrage durch.

Willkommen zum dritten Teil unserer Serie über die Peakboard Hub API. Die Grundlagen, etwa wie wir einen API-Key und ein Access Token bekommen, behandeln wir in unserem [Einstiegsartikel](/de/peakboard-hub/hub-api/erste-schritte/).

Ein häufiger Anwendungsfall für den Peakboard Hub ist seine Nutzung als Datenspeicher. Deshalb bietet die Hub API Endpunkte, mit denen sich Daten in einer Hub-Liste lesen und schreiben lassen. Um genau diese Endpunkte geht es in diesem Artikel.

| Endpunkt          | Methode  | Beschreibung                                 |
| ----------------- | -------- | -------------------------------------------- |
| `/v1/lists`       | `GET`    | Liefert eine Liste aller Listen im Hub.      |
| `/v1/lists/list`  | `GET`    | Liefert eine Hub-Liste.                      |
| `/v1/lists/list`  | `POST`   | Liefert Daten einer Hub-Liste über ein SQL-Statement.|
| `/v1/lists/items` | `POST`   | Fügt einer Hub-Liste einen neuen Datensatz hinzu. |
| `/v1/lists/items` | `PUT`    | Ändert die Daten eines Datensatzes in einer Hub-Liste. |
| `/v1/lists/items` | `DELETE` | Löscht einen Datensatz aus einer Hub-Liste.  |

In diesem Artikel verwenden wir die Liste `StockInfo` als Beispiel.

![Peakboard-Hub-Liste StockInfo mit den Spalten ID, MaterialNo, Quantity und Locked und vier absteigend sortierten Zeilen](/assets/2025-03-09/010.png)

Das richtige URL-Präfix (Origin) hängt von der eingesetzten Version des Peakboard Hub ab. Für den Peakboard Hub Online lautet das richtige Präfix:

{% highlight url %}
https://api.peakboard.com
{% endhighlight %}

Die verschiedenen Endpunkte lassen sich auch im [Swagger-Portal](https://api.peakboard.com/public-api/index.html) ausprobieren.

## Alle Listen auflisten mit `GET /v1/lists`

Dieser Endpunkt liefert eine Liste aller verfügbaren Listen, die im Scope des aktuellen API-Key-Kontexts liegen. Hier eine Beispielantwort:

{% highlight json %}
[
  {
    "id": 1085,
    "name": "Booking"
  },
  {
    "id": 1084,
    "name": "StockInfo"
  }
]
{% endhighlight %}

## Die Daten abrufen mit `GET /lists/list`

`GET /lists/list` ist der einfachste Weg, an den Inhalt einer Liste zu kommen. Das sind die Query-Parameter:

| Parameter    | Beschreibung                                        |
| ------------ | --------------------------------------------------- |
| `Name`       | Der Name der Liste.                                 |
| `SortColumn` | Der Name der Spalte, nach der sortiert wird.        |
| `SortOrder`  | Entweder `Asc` für aufsteigend oder `Desc` für absteigend. |
| `SkipRows`   | Überspringt eine bestimmte Anzahl von Zeilen, um Paginierung zu ermöglichen. |
| `MaxRows`    | Die maximale Anzahl der zurückgelieferten Zeilen.   |

Bauen wir einen Beispielaufruf, der per `HTTP GET`-Request die Zeile mit der höchsten Materialnummer abruft:

{% highlight url %}
/v1/lists/list?Name=Stockinfo&SortColumn=MaterialNo&SortOrder=Desc&MaxRows=1
{% endhighlight %}

Hier die Antwort auf diesen Aufruf. Sie besteht aus einem Array von Spalten mit den Metadaten unter dem Knoten `columns`. Unter dem Knoten `items` folgt ein Array von Datenzeilen, jeweils als Array von Name-Wert-Paaren.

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

## SQL-Zugriff auf die Daten

Derselbe Endpunkt `/lists/list` lässt sich auch mit einem `POST`-Aufruf verwenden, um ein SQL-Statement abzuschicken und die Datenbank des Peakboard Hub einen Teil der Arbeit erledigen zu lassen. Das ist der ideale Weg, um die Daten zu aggregieren, bevor sie zurückgeliefert werden. So müssen keine großen Datenmengen übertragen werden, wenn wir eigentlich nur eine aggregierte Sicht brauchen.

Angenommen, wir wollen wissen, wie viele gesperrte und nicht gesperrte Bestandsdatensätze unsere Beispieltabelle enthält. Das passende SQL lautet:

{% highlight sql %}
select Locked, count(*) as Counter from stockinfo group by locked
{% endhighlight %}

Wir packen dieses SQL-Statement also in eine JSON-Hülle und schicken es im Body eines `POST`-Requests an den API-Endpunkt:

{% highlight json %}
{
  "sql": "select Locked, count(*) as Counter from stockinfo group by locked"
}
{% endhighlight %}

Hier die Antwort:

{% highlight json %}
{
  "columns": [
    {
      "name": "Locked",
      "elementName": "Locked",
      "type": "Boolean"
    },
    {
      "name": "Counter",
      "elementName": "Counter",
      "type": null
    }
  ],
  "items": [
    [
      {
        "column": "Locked",
        "value": false
      },
      {
        "column": "Counter",
        "value": 1
      }
    ],
    [
      {
        "column": "Locked",
        "value": true
      },
      {
        "column": "Counter",
        "value": 3
      }
    ]
  ]
}
{% endhighlight %}

## Neue Daten hinzufügen mit `POST /v1/lists/items`

Der Endpunkt `/v1/lists/items` dient für jede Art von Datenmanipulation. Ein `POST`-Aufruf an diesen Endpunkt legt einen neuen Datensatz an. Hier ein Beispiel für den Request-Body beim Anlegen eines Datensatzes:

{% highlight json %}
{
    "listName": "stockinfo",
    "data": {
        "MaterialNo": "0815",
        "Quantity": 5,
        "locked": false
    }
}
{% endhighlight %}

Nach dem erfolgreichen Anlegen liefert die API den kompletten Datensatz zurück, einschließlich seiner ID, die den Datensatz eindeutig identifiziert.

{% highlight json %}
{
  "addedItem": [
    {
      "column": "ID",
      "value": 13
    },
    {
      "column": "MaterialNo",
      "value": "0815"
    },
    {
      "column": "Quantity",
      "value": 5
    },
    {
      "column": "Locked",
      "value": false
    }
  ]
}
{% endhighlight %}

## Daten ändern

Um einen bestehenden Datensatz in einer Liste zu ändern, verwenden wir denselben Endpunkt wie beim Anlegen: `/v1/lists/items`. Allerdings nutzen wir `PUT` statt `POST`. Der Body sieht etwas anders aus, weil wir die ID des zu ändernden Datensatzes mitgeben müssen. Dieses Beispiel zeigt, wie wir das Feld `Quantity` auf einen neuen Wert setzen:

{% highlight json %}
{
  "rowId": 13,
  "listName": "stockinfo",
  "data": {
    "Quantity": 30
  }
}
{% endhighlight %}

War die Aktion erfolgreich, enthält der Response-Body zur Bestätigung den entsprechenden Status:

{% highlight json %}
{
  "state": "Success"
}
{% endhighlight %}

## Daten löschen

Um einen Datensatz zu löschen, verwenden wir einen `HTTP DELETE`-Request. Im Request-Body übergeben wir den Namen der Liste und die ID des zu löschenden Datensatzes:


{% highlight json %}
{
  "listName": "stockinfo",
  "rowId": 13
}
{% endhighlight %}

Die Bestätigung durch den Peakboard-Server funktioniert genauso wie beim Ändern von Daten:

{% highlight json %}
{
  "state": "Success"
}
{% endhighlight %}
