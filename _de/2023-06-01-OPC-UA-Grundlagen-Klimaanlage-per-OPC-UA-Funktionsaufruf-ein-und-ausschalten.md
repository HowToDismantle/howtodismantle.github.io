---
title: OPC-UA-Grundlagen - Klimaanlage per OPC-UA-Funktionsaufruf ein- und ausschalten
date: 2023-06-01 12:00:00 +0200
en_url: /OPC-UA-Basics-Calling-functions-in-OPC-UA-and-switch-the-AC-off.html
tags: opcua tutorial
image: /assets/2023-06-01/title.png
---
In diesem [Artikel](/de/OPC-UA-Grundlagen-Erste-Schritte-mit-einem-oeffentlichen-OPC-UA-Server.html) haben wir gelernt, wie wir OPC-UA-Nodes abonnieren und die eingehenden Werte verarbeiten. Das Beispiel basierte auf einer Klimaanlage, die mehrere Werte wie Temperatur und Stromverbrauch liefert. Es empfiehlt sich, zuerst diesen Artikel zu lesen, denn heute lernen wir, wie sich die Klimaanlage mit OPC-UA-Funktionen ein- und ausschalten lässt.

Ein sehr nützliches Werkzeug dafür ist [UaExpert](https://www.unified-automation.com/products/development-tools/uaexpert.html). Es ist kostenlos und perfekt, um mit jeder Art von OPC-UA-Server herumzuspielen. Auch in diesem Tutorial verwenden wir es.

Nach dem Öffnen von UaExpert klicken wir mit der rechten Maustaste auf den Node `Servers` im oberen linken Bereich und fügen den Server `opc.tcp://opcuaserver.com:48010` hinzu, den wir schon im vorigen Tutorial verwendet haben. Sobald die Verbindung steht, erscheint im linken Bereich die Hierarchie der Nodes, dieselbe wie in Peakboard. Um mit den Subscriptions zu experimentieren, genügt es, einen Node per Drag-and-drop in den mittleren Bereich zu ziehen.

![Der OPC-UA-Server in UaExpert](/assets/2023-06-01/010.png)

Neben den normalen Nodes gibt es einige Nodes mit einem rosafarbenen Kästchen-Icon. Diese stehen für Funktionen. In unserem Beispiel gibt es Funktionen zum Starten und Stoppen der Klimaanlage. Zum Ausprobieren klicken wir mit der rechten Maustaste auf den Funktions-Node und dann auf `Call`. Sobald der `State` der Klimaanlage auf `0` (aus) gesetzt ist, beginnt der Temperaturwert zu steigen, weil die Klimaanlage nicht läuft.

![Eine Funktion in UaExpert aufrufen](/assets/2023-06-01/020.png)

## Wie werden OPC-UA-Funktionen in Peakboard verwendet?

Bevor wir loslegen, brauchen wir zwei Dinge: die Node-ID der Funktion, die wir aufrufen wollen, und die Node-ID des Objekts, zu dem die Funktion gehört. Die Node-IDs finden sich in UaExpert im Bereich `Attributes` in der oberen rechten Ecke.

![Die Node-IDs im Attributes-Bereich von UaExpert](/assets/2023-06-01/030.png)

Zurück in unserem Beispiel-Board fügen wir einen Button auf der Arbeitsfläche hinzu. Leider gibt es (Stand Juni 2023) keinen Building Block für den Aufruf einer OPC-UA-Funktion, deshalb brauchen wir eine Zeile Skript. Das ist aber nicht allzu kompliziert. Im rechten Funktionshilfe-Bereich navigieren wir zu `FUNCTIONS` -> `Publish to external systems` -> `MyAC (OPC UA)` -> `Call method` und ziehen die Zeile per Drag-and-drop in den Editor.

Diese Skriptfunktion braucht zwei Parameter: die Node-ID des Objekts, zu dem die Funktion gehört, und die Node-ID der Funktion selbst.

![Die Skriptfunktion Call method im Editor](/assets/2023-06-01/040.png)

Hier die Original-Skriptzeile zum Kopieren und Einfügen. Vor der Verwendung muss die ID der Shared Connection angepasst werden.

{% highlight lua %}
connections.getfromid('FaaQ/H+xDfhKpywNrZl64jMXlx0=').callmethod('ns=3;s=AirConditioner_1', 'ns=3;s=AirConditioner_1.Start')
{% endhighlight %}

Um unser Beispiel schöner zu machen, fügen wir für jede Klimaanlage zwei Buttons hinzu: einen zum Einschalten und einen zum Ausschalten. Außerdem setzen wir ein Icon auf die Arbeitsfläche, das mithilfe von bedingter Formatierung den `State` der Klimaanlage anzeigt (siehe das andere Tutorial oder einfach das Beispiel herunterladen).

![Das Board mit Ein- und Aus-Buttons für jede Klimaanlage](/assets/2023-06-01/050.png)

Und so sieht das Ganze in Aktion aus. Sobald wir die Klimaanlage ausschalten, wird das ON/OFF-Icon dunkel (bedingte Formatierung auf dem abonnierten `State`-Node), und die Temperatur beginnt zu steigen. Schalten wir sie wieder ein, setzt die Kühlung ein und die Temperatur sinkt.

![Die Klimaanlage per Button ein- und ausschalten](/assets/2023-06-01/060.gif)
