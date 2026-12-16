---
title: "SAP-Aufrufe aus Lua-Skripten in Peakboard"
description: "SAP-Aufrufe aus Lua-Skripten in Peakboard: Wir holen die SAP-Verbindung mit connections.getfromid und führen XQL mit execute aus, ganz ohne eigene Datenquelle."
date: 2024-03-31 12:00:00 +0200
en_url: /sap/lua-scripting/
tags: sap lua
image: /assets/2024-03-31/title.png
read_more_links:
  - name: Artikel rund um SAP
    url: https://how-to-dismantle-a-peakboard-box.com/de/sap/
  - name: Den perfekten RFC-Funktionsbaustein für Peakboard bauen
    url: /de/sap/rfc-funktionsbaustein/
  - name: Erstens kommt es anders - SAP-Exceptions in Lua-Skripten behandeln
    url: /de/sap/fehlerbehandlung-lua/
downloads:
  - name: SAPBAPICallsInScripting.pbmx
    url: /assets/2024-03-31/SAPBAPICallsInScripting.pbmx
redirect_from:
  - /de/Feuer-und-Flamme-fuer-SAP-Lua-Skripte-perfekt-mit-SAP-verbinden.html
permalink: /de/sap/lua-scripting/
---

SAP-Aufrufe aus Lua-Skripten in Peakboard laufen über das Verbindungsobjekt: `connections.getfromid` liefert die SAP-Verbindung, und ihre Methode `execute` führt beliebiges XQL gegen SAP aus, ohne Datenquelle. In diesem Artikel rufen wir so `BAPI_MATERIAL_GET_DETAIL` auf und verarbeiten das Ergebnis in Lua.

Da SAP zu den drei Systemen gehört, die am häufigsten zusammen mit Peakboard eingesetzt werden, gibt es auf diesem Blog bereits [viele SAP-Artikel](/de/sap/). Diese Artikel behandeln aber den lesenden und schreibenden Zugriff auf SAP über eine Datenquelle.

In diesem Artikel sehen wir uns an, wie wir anspruchsvolle SAP-Aufrufe direkt aus einem Lua-Skript heraus absetzen, ganz ohne Datenquelle.

## SAP-Verbindung

Für alle Beispiele in diesem Artikel brauchen wir eine aktive SAP-Verbindung. Wir stellen also sicher, dass im Connection Manager eine Verbindung vorhanden ist und wir ihre ID kennen.

![Peakboard-Designer-Verbindungsmanager mit der SAP-Verbindung mySAP und markierter Id für connections.getfromid in Lua](/assets/2024-03-31/010.png)

Um in Lua auf die SAP-Verbindung zuzugreifen, verwenden wir den Befehl `connections.getfromid`.

{% highlight lua %}
local con = connections.getfromid('As4kF5peAjw+3MIuEQf3Fc1kEeY=')
{% endhighlight %}

Dieses Verbindungsobjekt stellt die Methode `execute` bereit, die ganz normales XQL gegen das SAP-System ausführt.

Es ist dasselbe XQL, das wir auch in den SAP-Datenquellen verwenden. Es bildet die SAP-Schnittstelle ab und legt fest, welches Objekt in SAP angesprochen wird (zum Beispiel ein RFC-Funktionsbaustein, ein Report, MDX-Anweisungen, ein SAP Query oder ein `SELECT` auf eine Tabelle).

In diesem Artikel verwenden wir nur einige anspruchsvolle RFCs und Tabellenabfragen. Der Schwerpunkt liegt auf dem Lua-Teil.

## Einfacher Umgang mit Daten

Wir beginnen mit sehr einfachem XQL: einer `SELECT`-Anweisung, die Daten aus der Tabelle `MAKT` holt. Es wird genau eine Tabelle zurückgegeben. Die Funktion `execute` liefert also ein Lua-Array.

Der folgende Code zeigt, dass sich die Rückgabedaten wie ein gewöhnliches, arrayartiges Datenobjekt verarbeiten lassen. Wir können Aggregatfunktionen wie `count` verwenden oder eine einzelne Zeile über ihren Index ansprechen.

{% highlight lua %}
local myMAKT = con.execute('SELECT top 10 * FROM MAKT;')

peakboard.log(myMAKT.count)
peakboard.log(myMAKT[1].MAKTX)
{% endhighlight %}

## Das Objekt `vals`

Der einfache Fall mit nur einer Rückgabetabelle reicht oft nicht aus. In der Praxis müssen wir häufig mehrere Datenartefakte mit SAP-Objekten austauschen. Dafür verwenden wir das Objekt `vals`.

Der folgende Code ist derselbe wie eben, nur legen wir diesmal ein generisches Array-Objekt namens `vals` an und lassen es von der Funktion `execute` befüllen.

Wir müssen der XQL-Engine mitteilen, in welchem Container der Rückgabewert unserer Tabellenabfrage abgelegt werden soll. Das geschieht mit dem Befehl `into @MyMakt`.

Nach dem Aufruf können wir die Daten nutzen, indem wir denselben Container ansprechen: `vals.MyMakt`. Diese Instanz ist ein Array mit denselben Elementen wie die ursprüngliche Tabelle in SAP.

{% highlight lua %}
local vals = {}

con.execute('SELECT top 10 * FROM MAKT into @MyMakt;', vals)

peakboard.log(vals.MyMakt.count)
peakboard.log(vals.MyMakt[1].MAKTX)
{% endhighlight %}

## Mehrere Rückgaben

Gehen wir einen Schritt weiter und probieren eine RFC-Funktion aus, die mehrere Tabellen zurückgibt.

Der folgende Code zeigt den Aufruf des Funktionsbausteins `BAPISDORDER_GETDETAILEDLIST`. Mit ihm lassen sich Informationen zu mehreren Verkaufsbelegen in einem einzigen Aufruf abfragen.

Der Funktionsbaustein bekommt eine feste Tabelle namens `SALES_DOCUMENTS` mit zwei Zeilen, die zwei Verkaufsbelegnummern enthalten. Er gibt zwei Tabellen zurück:
* `ORDER_HEADERS_OUT` als Liste der angefragten Verkaufsbelegköpfe
* `ORDER_ITEMS_OUT` als Liste aller Positionen aller angefragten Verkaufsbelege

Das Muster für die Verwendung des Objekts `vals` bleibt dasselbe.

In diesem Beispiel kennzeichnen wir den String in Lua mit doppelten eckigen Klammern. So kann sich unser XQL über mehrere Zeilen erstrecken, ohne dass wir künstliche Zeilenumbrüche einfügen müssen. Das macht den Code deutlich lesbarer.

{% highlight lua %}
local vals = {}

con.execute([[
EXECUTE FUNCTION 'BAPISDORDER_GETDETAILEDLIST'
  EXPORTS
    I_BAPI_VIEW-HEADER = 'X',
    I_BAPI_VIEW-ITEM   = 'X'
   TABLES
      SALES_DOCUMENTS = ((VBELN),
         ('0000016233'),
         ('0000016232')),
      ORDER_HEADERS_OUT INTO @MyHeaderTable,
	  ORDER_ITEMS_OUT INTO @MyItemsTable
  ]], vals)

peakboard.log(vals.MyHeaderTable.count)
peakboard.log(vals.MyHeaderTable[0].CREATED_BY)

peakboard.log(vals.MyItemsTable.count)
peakboard.log(vals.MyItemsTable[0].MATERIAL)
{% endhighlight %}

## Mehrere Ein- und Ausgaben

Diesmal wollen wir der XQL-Engine Daten übergeben, statt nur Daten von ihr zu empfangen. Das folgende Beispiel zeigt, wie wir die Tabelle `SALES_DOCUMENTS` dynamisch machen.

Wir setzen `SALES_DOCUMENTS` vor dem Aufruf, indem wir der Sammlung `vals` einen Container namens `MyVbelnList` hinzufügen und ihn im XQL mit `@MyVbelnList` referenzieren.

Mit skalaren Parametern funktioniert das genauso. In diesem Beispiel wird der String `X` über `@MyBapiViewX` in das XQL eingeschleust.

{% highlight lua %}
local vals = {}

vals.MyVbelnList = {
  { VBELN = '0000016232' },
  { VBELN = '0000016233' }
}

vals.MyBapiViewX = 'X'

con.execute([[
EXECUTE FUNCTION 'BAPISDORDER_GETDETAILEDLIST'
  EXPORTS
    I_BAPI_VIEW-HEADER = @MyBapiViewX,
    I_BAPI_VIEW-ITEM   = @MyBapiViewX
   TABLES
      SALES_DOCUMENTS = @MyVbelnList,
      ORDER_HEADERS_OUT INTO @MyHeaderTable,
	  ORDER_ITEMS_OUT INTO @MyItemsTable
  ]], vals)

[processing the return]
{% endhighlight %}

## Hinein in dieselbe Tabelle und wieder heraus

Um unsere Beispiele abzurunden, fehlen noch zwei Spezialfälle.

Im folgenden Beispiel wird eine dynamische Tabelle gleichzeitig an XQL bzw. das SAP-System übergeben und von dort zurückgegeben (der Code ist der Übersichtlichkeit halber gekürzt):

{% highlight lua %}
local vals = {}

vals.MyVbelnList = {
  { VBELN = '0000016232' },
  { VBELN = '0000016233' }
}

con.execute([[
...
   TABLES
      SALES_DOCUMENTS = @MyVbelnList INTO @MyVbelnList_out,
...
  ]], vals)

peakboard.log(vals.MyVbelnList_out.count)
peakboard.log(vals.MyVbelnList_out[0].VBELN)
{% endhighlight %}

Und hier dasselbe für skalare, nicht tabellenartige Parameter, die von der RFC-Funktion zurückgegeben werden. In diesem Beispiel verwenden wir den RFC `BAPI_MATERIAL_GET_DETAIL`, um einige Informationen zu einem bestimmten Material abzufragen.

Der Exportparameter `MATERIAL_GENERAL_DATA` ist eine Datenstruktur. Eines ihrer Elemente ist `MATL_DESC`, die Materialbezeichnung. Sie wird im Container `MyMatDesc` abgelegt und anschließend verarbeitet.

{% highlight lua %}
local vals = {}

con.execute([[
EXECUTE FUNCTION 'BAPI_MATERIAL_GET_DETAIL'
  EXPORTS
    MATERIAL = '100-100',
    PLANT = '1000'
   IMPORTS
      MATERIAL_GENERAL_DATA-MATL_DESC into @MyMatDesc
  ]], vals)

peakboard.log('Material Description: ' .. vals.MyMatDesc)
{% endhighlight %}

## Fazit

SAP-Aufrufe sind manchmal kompliziert. Bei anspruchsvollen RFCs muss der Entwickler genau verstehen, wie der komplexe Datenaustausch zwischen Lua, der XQL-Engine und SAP funktioniert.

Dieser Artikel hat gezeigt, wie dieser Austausch in allen Fällen gelingt. Die Beispiel-PBMX steht zum Download bereit und lädt zum Ausprobieren ein. Alle verwendeten Funktionsbausteine sind im SAP-Standard verfügbar. Viel Spaß!

![Peakboard-Vorschau mit Schaltflächen für MAKT, BAPISDORDER_GETDETAILEDLIST und BAPI_MATERIAL_GET_DETAIL neben dem Log](/assets/2024-03-31/020.png)
