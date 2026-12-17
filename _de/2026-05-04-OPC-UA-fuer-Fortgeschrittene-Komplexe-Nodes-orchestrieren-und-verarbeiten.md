---
title: "Komplexe OPC-UA-Datentypen in Peakboard verarbeiten"
description: "Komplexe OPC-UA-Datentypen liefern Arrays und verschachtelte Objekte in einem Knoten. Wir lesen beides in Peakboard aus und verarbeiten die Werte weiter."
date: 2026-05-04 00:00:00 +0000
en_url: /opc-ua/opc-ua-complex-data-types/
tags: opcua
image: /assets/2026-05-04/title.png
image_header: /assets/2026-05-04/title.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um OPC UA
    url: /de/opc-ua/
downloads:
  - name: ComplexOPCUANodes.pbmx
    url: /assets/2026-05-04/ComplexOPCUANodes.pbmx
redirect_from:
  - /de/OPC-UA-fuer-Fortgeschrittene-Komplexe-Nodes-orchestrieren-und-verarbeiten.html
permalink: /de/opc-ua/opc-ua-datentypen/
---
Komplexe OPC-UA-Datentypen liefern mehrere Werte in einem einzigen Knoten, zum Beispiel ein dynamisches Array oder eine verschachtelte Struktur wie den Serverstatus, und Peakboard übergibt sie als JSON-Wert, den Datenflüsse und Bausteine in Tabellen und Einzelwerte zerlegen. Mehr über das Protokoll steht in unserem [Überblick zu OPC UA](/de/opc-ua/).

Über [OPC UA](/de/opc-ua/) haben wir schon ausführlich geschrieben. Es gehört zu den fünf meistgenutzten Datenquellen in Peakboard, vor allem in Fabriken und industriellen Umgebungen. Die meisten OPC-UA-Werte, die zwischen Peakboard-Anwendungen und OPC UA Servern ausgetauscht werden, sind skalare Werte, die auf einen der drei Peakboard-Datentypen abgebildet werden: String, Zahl oder Boolean. In diesem Artikel geht es um komplexe Datentypen, die mehrere oder dynamische Informationselemente in einem einzigen OPC UA Node liefern - meistens Arrays. Wir sehen uns zwei Beispiele an und wie wir mit ihnen umgehen: ein dynamisches Array und ein komplexes, mehrfach verschachteltes Objekt.

## Der Aufbau


In der [Beispiel-pbmx](/assets/2026-05-04/ComplexOPCUANodes.pbmx) verbinden wir uns mit dem OPC UA Server unter `opc.tcp://opcuademo.sterfive.com:26543`. Uns interessieren die Nodes `Position` und `Server/ServerStatus`.

![Peakboard-Dialog Edit OPC UA data mit Subscriptions auf Position und Server/ServerStatus, Vorschau mit rohen JSON-Werten](/assets/2026-05-04/opc-ua-position-node-array-example.png)


Der Node `Position` enthält ein einfaches Array aus Zahlen. Die Anzahl der Array-Elemente kann je nach Zustand oder Konfiguration des Servers variieren.

```
[1.0,2.0,3.0,4.0]
```


Wie im Screenshot oben zu sehen ist, liefert die Peakboard-Datenquelle nicht direkt den reinen Wert. Stattdessen ist er in eine zusätzliche JSON-Schicht eingebettet. Der tatsächliche Wert sieht also so aus:

```
{"_peakboard_value_":[1.0,2.0,3.0,4.0],"_peakboard_datatype_":1}
```


Wozu diese zusätzliche JSON-Schicht dient, wird in den nächsten Schritten klar. Werfen wir einen Blick auf den komplexen Node `Server/ServerStatus`. Das ist der ursprüngliche Payload, der vom Server kommt:

```
{
  "StartTime": "2026-02-05T03:34:46.389Z",
  "CurrentTime": "2026-02-07T16:58:40.369Z",
  "State": 0,
  "BuildInfo": {
    "ProductUri": "NodeOPCUA-Server-for-CTT",
    "ManufacturerName": "NodeOPCUA : MIT Licence ( see http://node-opcua.github.io/)",
    "ProductName": "NodeOPCUA-Server",
    "SoftwareVersion": "2.157.0",
    "BuildNumber": "1234",
    "BuildDate": "2020-02-01T00:00:00Z"
  },
  "SecondsTillShutdown": 0,
  "ShutdownReason": {
    "Locale": null,
    "Text": null
  }
}
```


Auch dieser Payload wird für die weitere Verarbeitung in dieselbe JSON-Schicht eingebettet: `{"_peakboard_value_":<OriginalPayload>}`. Dieser Ansatz sorgt für Konsistenz und macht es einfacher, sowohl einfache als auch komplexe Datentypen in Peakboard zu verarbeiten.


## Dataflow für das Position-Array

Um den Wert zu extrahieren und für die spätere Verwendung verfügbar zu machen, bauen wir einen Dataflow, der den JSON-Wert in eine brauchbare Datentabelle umwandelt. Dafür brauchen wir nur einen einzigen Dataflow-Schritt namens `Parse table from JSON`, der unser JSON in eine komplett neue Tabelle überführt. Der Screenshot zeigt diesen Schritt. In der Vorschau ist zu sehen, dass alle Array-Elemente jetzt Zeilen der neuen Tabelle sind. Die ganze Magie passiert automatisch, ganz ohne Code.

![Peakboard Edit dataflow mit Schritt Parse Table from JSON auf der Spalte Position, der das Array in Zeilen 1 bis 4 zerlegt](/assets/2026-05-04/opc-ua-dataflow-parse-array-json-example.png)



## Dataflow für das mehrfach verschachtelte Objekt

Derselbe Ansatz, den wir für das eindimensionale Array verwendet haben, funktioniert auch für das zweite, mehrfach verschachtelte Objekt. Hier können wir über das Attribut für den Pfad auf eine bestimmte Stelle innerhalb des JSON zeigen. Der Screenshot zeigt den Pfad `BuildInfo`. Das Ergebnis ist in der Vorschau zu sehen. Da `BuildInfo` eine Sammlung skalarer Attribute ist, wird daraus eine Tabelle mit einer Zeile. Auch hier ist kein Code nötig.

![Peakboard-Schritt Parse Table from JSON auf ServerStatus mit Pfad BuildInfo, Vorschau mit ProductName und SoftwareVersion](/assets/2026-05-04/opc-ua-dataflow-parse-multinested-object-example.png)


## Fazit

Anhand dieser zwei Beispiele haben wir gesehen, wie sich komplexe OPC UA Nodes mühelos mit Dataflows und dem eingebauten Schritt `Parse JSON` verarbeiten lassen. Mit diesem Muster lassen sich vermutlich 90 % aller Anforderungen lösen. Für die restlichen 10 % bietet sich eine Building-Block-Funktion im Refreshed-Event der Datenquelle an. Dort kann der JPath Building Block zum Einsatz kommen, wie im Artikel [Das JSON-Biest zähmen - JPath in Peakboard-Skripten verwenden](/de/entwicklung/lua/jpath/) erklärt.
