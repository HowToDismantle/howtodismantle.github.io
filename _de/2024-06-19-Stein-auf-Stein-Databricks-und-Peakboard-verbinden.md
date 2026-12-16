---
title: "Databricks mit Peakboard verbinden"
description: "Databricks mit Peakboard verbinden: Wir nutzen die Databricks-Extension und den REST-Endpunkt für SQL-Anweisungen statt ODBC, um Daten abzufragen."
date: 2024-06-19 01:00:00 +0200
en_url: /data-integration/bi/databricks/
tags: bi
image: /assets/2024-06-19/title.png
read_more_links:
  - name: Stein auf Stein - Daten aus einer Peakboard-Anwendung zurück nach Databricks schreiben
    url: /de/datenintegration/bi/databricks-zurueckschreiben/
  - name: Databricks-Extension (Englisch)
    url: https://templates.peakboard.com/extensions/Databricks/en
  - name: Dokumentation der Databricks-API / REST (Englisch)
    url: https://docs.databricks.com/api/workspace/statementexecution/executestatement
downloads:
  - name: DatabricksProductQuery.pbmx
    url: /assets/2024-06-19/DatabricksProductQuery.pbmx
redirect_from:
  - /de/Stein-auf-Stein-Databricks-und-Peakboard-verbinden.html
permalink: /de/datenintegration/bi/databricks/
---
Peakboard liest Daten aus Databricks mit der Databricks-Extension, die SQL-Anweisungen an den REST-Endpunkt von Databricks schickt, ein einfacherer Weg als die Einrichtung von ODBC. In diesem Artikel konfigurieren wir eine Databricks-Instanz in Azure, richten Extension und Datenquelle ein und fragen eine Tabelle aus Peakboard ab. Der [zweite Teil](/de/datenintegration/bi/databricks-zurueckschreiben/) schreibt Daten zurück.

[Databricks](https://en.wikipedia.org/wiki/Databricks) ist ein BI-Unternehmen mit Sitz in Kalifornien. In diesem Artikel sehen wir uns an, wie wir Peakboard mit Databricks verbinden und Daten abrufen.

Databricks bietet eine ganze Reihe von Zugriffsmethoden auf die gespeicherten Daten, damit jede Art von Client bedient werden kann. Da Peakboard ODBC-Treiber unterstützt, liegt ODBC als Weg auf der Hand. Wir verwenden aber stattdessen den REST-API-Endpunkt, um Abfragen abzuschicken und Daten zu empfangen.

ODBC zu konfigurieren ist zwar möglich, aber ziemlich kompliziert. Der Weg, den dieser Artikel beschreibt, ist dagegen einfach und geradlinig. Als System verwenden wir eine Databricks-Instanz auf Basis von Microsoft Azure.

## Databricks konfigurieren

Der REST-Endpunkt und die REST-API stehen standardmäßig zur Verfügung. Bevor wir sie nutzen können, müssen wir aber ein Token erzeugen. Dazu gehen wir zu **Databricks workbench > User settings > Developer > Access tokens > Manage > Generate token**. Das Token kopieren wir uns für später heraus.

![Databricks-Einstellungen Access tokens mit dem Dialog Generate new token, Kommentar PeakboardApp und 90 Tagen Gültigkeit](/assets/2024-06-19/010.png)

Als Zweites brauchen wir die Warehouse ID der Warehouse-Instanz, auf die wir zugreifen wollen. Wir gehen zu **SQL Warehouses** und klicken auf den Namen des Warehouses. Die Warehouse ID steht unter **Name**.

![Azure-Databricks-Übersicht SQL Warehouses von MyDWH mit Status Running und markierter Warehouse-ID für die Peakboard-Abfrage](/assets/2024-06-19/020.png)

## Die Databricks-Extension einrichten

Für die Abfrage der Daten nutzen wir den REST-Endpunkt von Databricks. Im Prinzip könnten wir die Daten auch mit der JSON-Datenquelle abfragen und verarbeiten. Knifflig wird es bei der JSON-Antwort und der Auswertung des JSON-Strings. Das ist nicht einfach, weil die eigentlichen Daten, die Datenbeschreibung wie etwa die Datentypen und weitere Metadaten an unterschiedlichen Stellen abgelegt sind.

Dieses Problem löst die Databricks-Extension, die sich mit einem Klick installieren lässt. Wie eine Extension installiert wird, erklärt die Dokumentation [Manage extensions](https://help.peakboard.com/data_sources/Extension/en-ManageExtension.html).

![Peakboard-Designer-Dialog Manage extensions mit installierter Databricks-Erweiterung neben Dynamics 365 und Microsoft Graph](/assets/2024-06-19/030.png)

## Den REST-Service von Databricks verstehen

Die Databricks-Instanz bringt einen REST-Webservice mit, der DWH-Funktionen bereitstellt. Der Endpunkt, den wir suchen, ist `api/2.0/sql/statements/`. Die vollständige URL sieht also etwa so aus (abhängig vom tatsächlichen Hostnamen):

{% highlight url %}
https://adb-7067375420864287.7.azuredatabricks.net/api/2.0/sql/statements/
{% endhighlight %}

Die Abfrage erfolgt über einen POST-Request mit einem einfachen JSON, das die DWH-ID und das eigentliche SQL-Statement enthält. Wenn wir auf Tabellen verweisen, müssen wir immer einen qualifizierten Namen mit Schemaangabe verwenden. Hier ein Beispiel für eine typische Abfrage:

{% highlight json %}
{
  "warehouse_id": "fcf3504ab6b8eb3b",
  "statement": "select * from pbws.default.products"
}
{% endhighlight %}

Details dazu stehen in der [Dokumentation der Statement-Execution-Funktion](https://docs.databricks.com/api/workspace/statementexecution/executestatement).

## Die Datenquelle einrichten

Jetzt haben wir die URL, das Access Token (Bearer Token) und den JSON-Body mit dem eingebetteten SQL-Statement. Damit ist es ganz einfach, die nötigen Parameter auszufüllen und die Abfrage auszuführen:

![Peakboard-Databricks-Datenquelle Products mit URL, BearerToken und JSON-Body und Vorschau von Produkt-IDs, Namen und Preisen](/assets/2024-06-19/040.png)

## Ergebnis und Fazit

Zu diesem Artikel gibt es eine Beispiel-PBMX-Datei mit zwei Databricks-Datenquellen (Produkte und Verkaufstransaktionen), die zu einer einzigen Tabelle verknüpft werden.

Es mag seltsam klingen, auf den ODBC-Treiber zu verzichten und bei nativen REST-Aufrufen zu bleiben. In der Praxis zeigt sich aber, dass die REST-Variante viel einfacher zu handhaben ist. Besonders dann, wenn zusätzliche Komplexität ins Spiel kommt, etwa dynamische Parameter oder weitere Ausführungsattribute.

![Peakboard-Runtime-Tabelle verbindet Databricks-Daten Products und SalesTransactions mit ID, Datum, Menge, Name und Text](/assets/2024-06-19/050.png)
