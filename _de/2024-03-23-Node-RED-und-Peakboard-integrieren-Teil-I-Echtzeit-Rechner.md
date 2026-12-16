---
title: "Node-RED und Peakboard verbinden am Beispiel Echtzeit-Rechner"
seo_title: "Node-RED und Peakboard verbinden: ein Echtzeit-Rechner"
description: "Node-RED und Peakboard sprechen über HTTP: Peakboard schickt zwei Werte an einen Node-RED-Flow, der das Ergebnis berechnet und in Echtzeit zurückgibt."
date: 2024-03-23 12:00:00 +0200
en_url: /data-integration/node-red/calculator/
tags: api mqtt
image: /assets/2024-03-23/title.png
read_more_links:
  - name: Node-RED unter Windows installieren (Englisch)
    url: https://nodered.org/docs/getting-started/windows
  - name: Offizielle Website von Node-RED (Englisch)
    url: https://nodered.org/
  - name: Node-RED und Peakboard integrieren - Teil I - Echtzeit-Rechner
    url: /de/datenintegration/node-red/rechner/
  - name: Node-RED und Peakboard integrieren - Teil II - Alarme an eine Peakboard-Anwendung senden
    url: /de/datenintegration/node-red/alarme/
  - name: Fragen und Diskussion auf Reddit (Englisch)
    url: https://www.reddit.com/r/Peakboard/comments/1bnb7tm/integrating_nodered_and_peakboard/
downloads:
  - name: NodeRedCalculator.pbmx
    url: /assets/2024-03-23/NodeRedCalculator.pbmx
  - name: Node-RED flow used in this article
    url: /assets/2024-03-23/flow.json
redirect_from:
  - /de/Node-RED-und-Peakboard-integrieren-Teil-I-Echtzeit-Rechner.html
permalink: /de/datenintegration/node-red/rechner/
---
Node-RED und Peakboard tauschen Daten über HTTP oder MQTT aus, und mit HTTP kann eine Peakboard-Anwendung Werte an einen Node-RED-Flow schicken und seine Antwort sofort verarbeiten. Im ersten Teil unserer Reihe zu [Node-RED](/de/datenintegration/node-red/) bauen wir einen Flow, der zwei Zahlen empfängt, das Ergebnis berechnet und es in Echtzeit an einen Peakboard-Rechner zurückgibt.

In dieser zweiteiligen Artikelserie stellen wir einige Best Practices vor, um Peakboard mit Node-RED-Anwendungen zu integrieren.

Meistens läuft die Kommunikation zwischen Node-RED und der Außenwelt über MQTT oder HTTP. Wir nutzen hier HTTP:

[Teil I - Echtzeit-Rechner](/de/datenintegration/node-red/rechner/) -
Wie wir Informationen von Peakboard an Node-RED senden, dort etwas damit machen und das Ergebnis anschließend in Echtzeit weiterverarbeiten.

[Teil II - Alarme an eine Peakboard-Anwendung senden](/de/datenintegration/node-red/alarme/) -
Wie wir aus einem Node-RED-Flow einen Alarm senden und ihn in einer Peakboard-Anwendung visualisieren.

## Ziele dieses Artikels

In diesem Artikel bauen wir eine Peakboard-Anwendung, die Folgendes tut:
1. Sie nimmt zwei Zahlen vom Benutzer entgegen.
2. Sie übergibt die beiden Zahlen an einen Node-RED-Flow, der sie addiert und die Summe zurückgibt.

Ziel dieser Übung ist zu verstehen, wie Peakboard Informationen an Node-RED übergeben und von dort empfangen kann.

## Den Node-RED-Flow bauen

Der folgende Screenshot zeigt den Flow, den wir verwenden. Er macht Folgendes:
1. Ein `HTTP In`-Node nimmt den Aufruf entgegen.
2. Ein Function-Node addiert die beiden Zahlen aus dem JSON-Payload des Aufrufs.
3. Ein Template-Node erzeugt die Antwort.
4. Ein `HTTP Response`-Node gibt die Antwort an den Aufrufer zurück.

Außerdem fügen wir Debug-Nodes hinzu, damit wir den Ablauf bei der Ausführung im Debug-Fenster verfolgen können.

![Node-RED-Flow für Peakboard mit HTTP-In-Knoten post /Add, Funktion Add X and Y, JSON-Template und HTTP-Response-Knoten](/assets/2024-03-23/010.png)

Der `HTTP In`-Node lauscht auf der URL `/Add`:

![Node-RED-Dialog Edit http in node mit Methode POST und URL /Add als Endpunkt, den die Peakboard-Rechner-App aufruft](/assets/2024-03-23/020.png)

Der Function-Node addiert die beiden Zahlen `X` und `Y`. Er legt im Payload ein drittes Attribut an, `result`, das das Ergebnis aufnimmt:

![Node-RED-Funktionsknoten Add X and Y mit On-Message-Code, der payload X und Y für Peakboard in payload.result addiert](/assets/2024-03-23/021.png)

Die eigentliche Antwort entsteht in einem Template-Node. Es ist ein einfaches JSON-Objekt mit einer Eigenschaft `Result`, die auf das Ergebnis aus dem vorigen Schritt verweist:

![Node-RED-Template-Knoten Turn Result into JSon erzeugt für die Peakboard-App ein JSON-Objekt mit der Eigenschaft Result](/assets/2024-03-23/022.png)

Der `HTTP Response`-Node braucht keine weitere Konfiguration. Er gibt den Payload einfach an den Aufrufer zurück:

![Node-RED-Knoten Edit http response namens Return HTTP Response ohne Statuscode und Header, der Daten an Peakboard zurückgibt](/assets/2024-03-23/023.png)

## Die Peakboard-Anwendung bauen

Die Peakboard-Anwendung ist denkbar einfach. Es gibt zwei Textfelder für die Eingabe, einen Button, der die Anfrage sendet, und ein Textfeld für die Ausgabe. Dabei achten wir darauf, den Textfeldern sinnvolle Namen zu geben, damit wir sie im Skript verwenden können.

![Peakboard-Designer-Bildschirm Node-RED Calculator mit Textfeldern für X und Y, Add-Button und Ergebnisfeld namens txtResult](/assets/2024-03-23/030.png)

Das eigentliche Skript besteht aus zwei Schritten:

1. Den HTTP-Endpunkt des Node-RED-Flows aufrufen.
2. Die Strings zu einem sauberen JSON-Objekt mit den beiden Zahlen `X` und `Y` aus den Textfeldern zusammensetzen.

So sieht das JSON aus:

{% highlight json %}
{
    "X": 36,
    "Y": 42
}
{% endhighlight %}

Außerdem setzen wir den Header `Content-Type` auf `application/json`. Sonst weiß der Flow nicht, dass wir ein JSON-Objekt senden.

Der Aufruf liefert die JSON-Antwort zurück. Sie sieht so aus:

{% highlight json %}
{
    "Result": 78
}
{% endhighlight %}

Um das Ergebnis aus der Antwort zu holen, verwenden wir einen JSON-Path-Baustein und sprechen das Attribut `Result` an. Der Wert landet in dem Textfeld, das wir vorher vorbereitet haben.

![Peakboard-Building-Blocks-Skript sendet txtX und txtY als JSON per POST an die Node-RED-URL /Add und liest Result aus](/assets/2024-03-23/040.png)

## Fazit

So sieht die Anwendung in Aktion aus, zusammen mit dem Debug-Fenster in Node-RED:

![Peakboard-Rechner für Node-RED in Aktion: Number 1 mit Wert 36 und Number 2 mit Wert 42 werden zum Ergebnis 78 addiert](/assets/2024-03-23/result.gif)

![Node-RED-Debug-Fenster mit drei Payload-Meldungen für X 36, Y 42 und Result 78 nach dem Aufruf aus der Peakboard-App](/assets/2024-03-23/050.png)

