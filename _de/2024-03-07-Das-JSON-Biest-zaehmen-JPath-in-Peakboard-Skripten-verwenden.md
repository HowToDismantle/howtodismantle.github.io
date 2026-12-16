---
title: "JPath in Peakboard-Skripten für JSON nutzen"
description: "JPath liest Werte aus JSON in Peakboard-Lua-Skripten, ohne Stringoperationen. Wir adressieren Objekte und Arrays, aggregieren Werte und nutzen Schleifen."
date: 2024-03-07 02:00:00 +0200
en_url: /development/lua/jpath/
tags: api basics lua
image: /assets/2024-03-07/title.png
read_more_links:
  - name: Abgetaucht in die Daten - Komplexes JSON meistern und erkennen, dass die Erderwärmung real ist
    url: /de/datenintegration/komplexes-json/
  - name: JPath-Bibliothek auf GitHub (das README enthält interessante Details) (Englisch)
    url: https://github.com/atifaziz/JSONPath
downloads:
  - name: JSonJPathExamples.pbmx
    url: /assets/2024-03-07/JSonJPathExamples.pbmx
redirect_from:
  - /de/Das-JSON-Biest-zaehmen-JPath-in-Peakboard-Skripten-verwenden.html
permalink: /de/entwicklung/lua/jpath/
---
JPath ist ein Pfadausdruck, der auf einen Wert in einem JSON-String zeigt, sodass ein Lua-Skript in Peakboard etwa ein Feld aus einer API-Antwort liest, ohne den String zu zerlegen. In diesem Artikel nutzen wir JPath an Beispielen, adressieren Objekte und Arrays und aggregieren und durchlaufen Ergebnisse. Die Fehlerbehandlung in Lua-Skripten zeigt unser Artikel zu [Lua try catch](/de/entwicklung/lua/try-catch/).

JSON ist das beliebteste Datenformat in modernen Web- und Cloud-Umgebungen. Auch Peakboard-Anwendungen arbeiten oft mit JSON, zum Beispiel wenn sie eine API aufrufen und die Antwort verarbeiten.

Ein guter Weg, die gewünschten Daten aus einem JSON-String herauszuholen, ist ein JPath-Ausdruck statt einfacher String-Operationen. Ein JPath ist ein String, der beschreibt, wo die gewünschten Daten innerhalb des JSON-Strings zu finden sind.

Das ist viel einfacher, als es klingt. In diesem Artikel sehen wir uns anhand von Beispielen an, wie JPath funktioniert. Die Logik dahinter wird am Ende ganz von selbst klar.

Der JSON-String, den wir in unseren Beispielen verwenden, ist unten abgebildet. Er stellt eine einfache Bestellung mit einem Auftragskopf und zwei Auftragspositionen dar. Die Positionen sind in einem Array angeordnet.

{% highlight json %}
{
    "order_header": {
        "order_no": "ORD123456",
        "date": "2023-12-29",
        "customer_name": "Jane Doe"
    },
    "order_items": [
        {
            "material_no": "MAT001",
            "quantity": 10
        },
        {
            "material_no": "MAT002",
            "quantity": 5
        }
    ]
}
{% endhighlight %}

## JPath in Peakboard verwenden

Peakboard-Skripte und Building Blocks bringen vordefinierte Funktionen für JPath mit. Im folgenden Screenshot füllen wir eine lokale Variable mit unserem JSON-Beispiel. Dann verwenden wir den JPath-Block.

In diesem Fall lautet der JPath-Ausdruck `order_header.order_no`. Der JPath-Block extrahiert das Feld `order_no`, das hierarchisch unter dem Auftragskopf `order_header` hängt. Dieser Ausdruck liefert also den Wert `ORD123456`.

Der dritte Parameter des JPath-Blocks ist ein String, den der Block zurückgibt, wenn der JPath-Ausdruck auf einen nicht existierenden Datenpunkt zeigt. Damit ist der Fall abgedeckt, dass das JSON anders aussieht als erwartet.

![Peakboard-Bausteine lesen order_header.order_no aus einem JSON-String mit dem Baustein Get value from path und #ERROR#](/assets/2024-03-07/010.png)

Für alle, die LUA-Skripte den Building Blocks vorziehen, hier dasselbe Skript in LUA:

{% highlight lua %}
local myjson = '...'
screens['Screen1'].txt1.text = json.getvaluefrompath(myjson, 'order_header.order_no', '#ERROR#')
{% endhighlight %}

## Arrays adressieren

Der einfache JSON-Pfad oben verbindet die Hierarchieebenen mit `.` zum eigentlichen Pfad. Mit eckigen Klammern wie `[3]` können wir uns aber auch innerhalb eines Arrays bewegen.

Dieser Ausdruck liefert das Feld `material_no` des ersten Array-Eintrags (also der ersten Position unserer Bestellung):

{% highlight jpath %}
order_items[0].material_no

returns MAT001
{% endhighlight %}

Angenommen, wir wollen den letzten Eintrag eines Arrays, wissen aber nicht genau, wie viele Einträge das Array hat. In diesem Fall geben wir mit dem Zeichen `:` einen Bereich an und zählen mit der Ordnungszahl `-1` von hinten:

{% highlight jpath %}
order_items[-1:].material_no

returns MAT002
{% endhighlight %}

Um einen Eintrag in einem Array per Filter zu finden, gibt es das Zeichen `?`. In diesem Beispiel filtern wir nach Positionen, deren `material_no` gleich `MAT001` ist, und geben die zugehörige Menge zurück:

{% highlight jpath %}
order_items[?(@.material_no == 'MAT001')].quantity

returns 10
{% endhighlight %}

Jetzt filtern wir nach etwas, das nicht existiert. In diesem Fall liefert der Block den Fehler-String `#ERROR#`:

{% highlight jpath %}
order_items[?(@.material_no == 'XXX')].quantity

returns #ERROR#
{% endhighlight %}

## Aggregieren und Schleifen

Leider unterstützt JPath keine Aggregation von Array-Einträgen. Deshalb müssen wir das selbst erledigen.

Das folgende Beispiel zeigt eine Schleife. Mit einer Zählervariablen `i` bauen wir einen dynamischen JPath-Ausdruck, der jeden Array-Eintrag anspricht. Sobald der Ausdruck `#ERROR#` liefert, wissen wir, dass wir das Ende des Arrays erreicht haben, und verlassen die Schleife.

`i` enthält also den Index der Array-Einträge. Das ist das Grundmuster, um über Array-Einträge zu iterieren, ohne zu wissen, wie viele Einträge das Array hat. Wenn wir Werte aufsummieren wollen, funktioniert das genauso: Wir durchlaufen die Schleife und tun für jeden Eintrag etwas, bis der JPath einen Fehler-String liefert.

![Peakboard-Bausteine mit einer repeat-while-Schleife, die per JPath Einträge in order_items zählt, bis #ERROR# zurückkommt](/assets/2024-03-07/020.png)

## Fazit

JPath ist leicht zu verstehen und viel praktischer als einfache String-Operationen auf JSON-Strings. Die angehängte pbmx steht zum Download bereit und lädt zum Experimentieren ein. Alle Beispiele aus diesem Artikel lassen sich damit direkt ausprobieren.

![Peakboard-App mit Auftrags-JSON links und Buttons für JPath-Ausdrücke wie Filter auf order_items, die das Ergebnis anzeigen](/assets/2024-03-07/result.gif)
