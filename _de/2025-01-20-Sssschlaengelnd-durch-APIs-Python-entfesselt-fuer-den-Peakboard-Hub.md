---
title: "Peakboard Hub API mit Python nutzen"
description: "Die Peakboard Hub API aus Python: Wir melden uns an, lesen alle Hub-Listen und ihre Daten, legen Datensätze an, ändern und löschen sie und nutzen SQL."
date: 2025-01-20 01:00:00 +0200
en_url: /peakboard-hub/hub-api/python/
tags: api peakboardhub peakboardhubapi
image: /assets/2025-01-20/title.png
image_header: /assets/2025-01-20/title_landscape.png
read_more_links:
  - name: Cracking the code - Teil I - Erste Schritte mit der Peakboard Hub API
    url: /de/peakboard-hub/hub-api/erste-schritte/
  - name: Cracking the code - Teil II - Funktionen per Peakboard Hub API aus der Ferne aufrufen
    url: /de/peakboard-hub/hub-api/funktionen-aufrufen/
downloads:
  - name: PeakboardHubAPIPlayground.py
    url: /assets/2025-01-20/PeakboardHubAPIPlayground.py
redirect_from:
  - /de/Sssschlaengelnd-durch-APIs-Python-entfesselt-fuer-den-Peakboard-Hub.html
permalink: /de/peakboard-hub/hub-api/python/
---
Python spricht die Peakboard Hub API mit einfachen HTTP-Anfragen an: Es tauscht den API-Schlüssel gegen ein Zugriffstoken und ruft dann die Listen-Endpunkte auf, um Datensätze zu lesen, anzulegen, zu ändern und zu löschen. In diesem Artikel zeigen wir jeden dieser Aufrufe in Python und schließen mit SQL-Abfragen auf Hub-Listen. Die Grundlagen erklärt der erste Teil unserer Reihe zur [Hub API](/de/peakboard-hub/hub-api/erste-schritte/).

Vor ein paar Wochen haben wir eine [Einführung in die Peakboard Hub API](/de/peakboard-hub/hub-api/erste-schritte/) gegeben. Außerdem gibt es eine Anleitung, wie wir mit der API [Listen im Peakboard Hub verwalten](/de/peakboard-hub/hub-api/listen/). In diesem Artikel dreht sich alles um die Nutzung der Peakboard Hub API mit Python. Legen wir los.

![Listenseite im Peakboard Hub mit geöffneter Liste StockInfo und den Spalten ID, MaterialNo, Quantity und Locked](/assets/2025-01-20/005.png)

## Authentifizierung

So erledigen wir die Authentifizierung an der Peakboard Hub API in Python:

{% highlight python %}
import requests
import sys
import pandas

BaseURL = "http://api.peakboard.com";
APIKey = "XXX";

response = requests.get(BaseURL + "/public-api/v1/auth/token", headers={'apiKey': APIKey})

if response.status_code != 200:
    sys.exit("Unable to obtain a access token, so quitting") 

accesstoken = response.json()["accessToken"]
print("Succesfully authorized until " + response.json()["validUntill"])

mySession = requests.Session()
mySession.headers.update({"Authorization": "Bearer " + accesstoken})
{% endhighlight %}

Wir verwenden die folgenden Imports:
* `requests` für die API-Aufrufe
* `pandas` für die Tabellenformatierung
* `sys` zum Beenden des Programms

Die Basis-URL der Peakboard Hub API hängt von der Peakboard-Hub-Instanz ab, die wir ansprechen. In unserem Skript verwenden wir den Standard-Hub-Online. Mehr zu Basis-URLs und Authentifizierung steht in unserem [Einführungsartikel](/de/peakboard-hub/hub-api/erste-schritte/).

Wir übergeben unseren API-Key im Header einer Anfrage an den Endpunkt `/public-api/v1/auth/token`. Anschließend holen wir das Access Token aus dem Response-Body und bauen damit eine Session-Instanz. Solange wir diese Session-Instanz verwenden, müssen wir uns bei allen weiteren Aufrufen nicht mehr um die Authentifizierung kümmern.

## Alle Listen abrufen

Um alle verfügbaren Listen in unserem Peakboard Hub abzurufen, schicken wir einen `GET`-Request an den Endpunkt `/public-api/v1/lists`. Dann durchlaufen wir den JSON-String des Response-Bodys in einer Schleife und geben alle Tabellennamen aus.

{% highlight python %}
# Get all lists

response = mySession.get(BaseURL + "/public-api/v1/lists")

if response.status_code != 200:
    sys.exit("Unable to obtain list information")

for item in response.json():
    print(f"Table found: {item['name']}")
{% endhighlight %}

![Python-Konsolenausgabe nach Autorisierung an der Peakboard-Hub-API mit Ablaufzeit und den Tabellen Booking und StockInfo](/assets/2025-01-20/010.png)

## Listendaten abrufen

Um die Daten einer Liste abzurufen, schicken wir einen `GET`-Request an den Endpunkt `/public-api/v1/lists/list`, mit einem Query-String, der Tabellennamen und Sortierreihenfolge angibt.

Sobald wir das Ergebnis haben, wandeln wir die Spalten und Datensätze der Tabelle in Collections um. Die formatierte Tabelle geben wir mit der Bibliothek `pandas` aus: `pandas.DataFrame(...)`.

{% highlight python %}
# Get data of a list

response = mySession.get(BaseURL + "/public-api/v1/lists/list?Name=stockinfo&SortColumn=MaterialNo&SortOrder=Asc")

if response.status_code != 200:
    sys.exit("Unable to obtain list data")


columns = [col['name'] for col in response.json()['columns']]
items = [{entry['column']: entry['value'] for entry in item} for item in response.json()['items']]

print(pandas.DataFrame(items, columns=columns))
{% endhighlight %}

![Pandas-DataFrame in der Python-Konsole mit den vier Zeilen der Peakboard-Hub-Liste StockInfo und den Spalten ID bis Locked](/assets/2025-01-20/020.png)

## Einen Datensatz anlegen

Um einen Datensatz anzulegen, schicken wir einen `POST`-Request an den Endpunkt `/public-api/v1/lists/items`. Der folgende Beispielcode zeigt, wie wir einen Body mit dem Namen der Liste und den hinzuzufügenden Daten aufbauen. Ist der Aufruf erfolgreich, lesen wir die ID des Datensatzes aus dem JSON-String des Response-Bodys.

{% highlight python %}
# create a new record

body = {
    "listName": "stockinfo",
    "data": {
        "MaterialNo": "0815",
        "Quantity": 5,
        "locked": False
    }
}

response = mySession.post(BaseURL + "/public-api/v1/lists/items", json=body)

if response.status_code != 200:
    sys.exit("Unable to create a new record. Return is " + response.reason)

id = response.json()["addedItem"][0]["value"]
print("New record added under ID " + str(id))#
{% endhighlight %}

## Einen Datensatz bearbeiten

Um einen Datensatz zu bearbeiten, schicken wir einen `PUT`-Request an den Endpunkt `/public-api/v1/lists/items`. Im Request-Body übergeben wir die folgenden Properties:

* `listName` - Der Name der Liste, die wir bearbeiten wollen.
* `rowId` - Die ID des Datensatzes, den wir bearbeiten wollen.
* `data` - Der Spaltenname und die neuen Daten für diese Spalte.

{% highlight python %}
# Edit a record

body = {
  "rowId": id,
  "listName": "stockinfo",
  "data": {
    "Quantity": 30
  }
}

response = mySession.put(BaseURL + "/public-api/v1/lists/items", json=body)

if response.status_code != 200:
    sys.exit("Unable to change a record. Return is " + response.reason)

print(f"Record with id {id} was changed")
{% endhighlight %}

## Einen Datensatz löschen

Um einen Datensatz zu löschen, schicken wir einen `DELETE`-Request an den Endpunkt `/public-api/v1/lists`. Wir übergeben den Namen der Liste und die ID des zu löschenden Datensatzes.

{% highlight python %}
# delete a record

body = {
  "listName": "stockinfo",
  "rowId": id
}

response = mySession.delete(BaseURL + "/public-api/v1/lists/items", json=body)

if response.status_code != 200:
    sys.exit("Unable to delete a record. Return is " + response.reason)

print(f"Record with id {id} was deleted")
{% endhighlight %}

## Verrückte Dinge mit SQL

Ein besonderer Endpunkt ist `/public-api/v1/lists/list`, der einen `POST`-Request entgegennimmt. Mit diesem Endpunkt können wir ein SQL-Kommando ausführen. Das Schöne daran: Wir können damit Daten aggregieren und die Datenbank die ganze Arbeit machen lassen. Je nach Anwendungsfall kann das die Datenmenge, die wir zurückbekommen, drastisch reduzieren.

Nehmen wir an, uns interessiert nicht jeder einzelne Datensatz in unserer Tabelle `stockinfo`. Wir wollen nur wissen, wie viele Datensätze in der Tabelle mit `locked=true` und wie viele mit `locked=false` markiert sind. Dieses SQL-Kommando liefert genau diese Information:

{% highlight sql %}
select Locked, count(*) as Counter from stockinfo group by locked
{% endhighlight %}

Und so verwenden wir dieses SQL-Kommando mit dem Endpunkt, um eine Tabelle mit aggregierten Daten zurückzubekommen. Mit der `pandas`-Funktion geben wir eine formatierte Ergebnistabelle aus.

{% highlight python %}
# Get table data with the help of SQL command

body = {
  "sql": "select Locked, count(*) as Counter from stockinfo group by locked"
}
response = mySession.post(BaseURL + "/public-api/v1/lists/list", json=body)

if response.status_code != 200:
    sys.exit("Unable to obtain list data")

columns = [col['name'] for col in response.json()['columns']]
items = [{entry['column']: entry['value'] for entry in item} for item in response.json()['items']]

print(pandas.DataFrame(items, columns=columns))
{% endhighlight %}

So sieht die Ausgabe aus:

![Python-Konsolenausgabe einer SQL-Abfrage auf die Peakboard-Hub-Liste StockInfo mit Zeilen je Locked-Wert, False 1, True 3](/assets/2025-01-20/030.png)
