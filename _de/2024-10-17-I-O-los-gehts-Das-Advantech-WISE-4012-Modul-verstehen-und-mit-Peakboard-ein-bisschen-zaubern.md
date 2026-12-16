---
title: "Advantech WISE-4012 erklärt und mit Peakboard verbunden"
description: "Das Advantech WISE-4012 ist ein WLAN-I/O-Modul mit vier Eingängen und zwei Ausgängen. Wir lesen es in Peakboard per MQTT und über seine REST-API ohne Broker."
date: 2024-10-17 12:00:00 +0200
en_url: /hardware/io-modules/advantech-wise-4012/
tags: hardware mqtt api
image: /assets/2024-10-17/title.png
read_more_links:
  - name: Bedienungsanleitung des WISE-4012 (Englisch)
    url: https://www.digimax.it/media_import/INDUSTRIAL%20PC/ADVANTECH/IoT%20-%20INTERNET%20OF%20THINGS/WISE-4012/WISE-4012_MAN_001.pdf
  - name: I/O, los geht's - Den ICP DAS ET-2254 mit MQTT und Peakboard entfesseln
    url: /de/hardware/io-module/icp-das-et-2254/
downloads:
  - name: Wise4012TestBoard.pbmx
    url: /assets/2024-10-17/Wise4012TestBoard.pbmx
redirect_from:
  - /de/I-O-los-gehts-Das-Advantech-WISE-4012-Modul-verstehen-und-mit-Peakboard-ein-bisschen-zaubern.html
permalink: /de/hardware/io-module/advantech-wise-4012/
---
Das Advantech WISE-4012 ist ein WLAN-I/O-Modul mit vier Eingängen, die analog oder digital arbeiten, und zwei digitalen Ausgängen; dieselben Schritte gelten für die Variante WISE-4012E. In diesem Artikel richten wir das Modul ein und lesen es in Peakboard auf zwei Wegen: per [MQTT](/de/mqtt/) und über seinen REST-Webservice, der keinen MQTT-Broker braucht.

In den letzten Wochen haben wir uns zwei I/O-Module von ICP DAS angesehen: das [ET-2254](/de/hardware/io-module/icp-das-et-2254/) und das [U-7560M](/de/hardware/io-module/icp-das-u-7500/). In diesem Artikel nehmen wir uns das Advantech WISE-4012 vor. Dieses Modul wird per WLAN ins Netzwerk eingebunden. Es bietet zwei rein digitale Ausgänge und vier analoge/digitale Eingänge.

Wir sehen uns den klassischen Kommunikationsweg über MQTT an und zusätzlich eine Alternative: den REST-Webservice. Je nach Anwendungsfall kann REST die bessere Wahl gegenüber MQTT sein, weil kein MQTT-Broker nötig ist.

![Advantech WISE-4012 WLAN-I/O-Modul mit vier Universaleingängen und zwei Digitalausgängen, von Peakboard per MQTT gelesen](/assets/2024-10-17/010.png)

## Konfiguration des Moduls

Das Wise-4012 bringt eine typische Oberfläche zur Konfiguration des Moduls mit. Auf dem Tab **Cloud** lässt sich die MQTT-Anbindung aktivieren und ein Broker angeben, über den Nachrichten gesendet und empfangen werden. Die eigentliche Nachricht besteht aus einem einzigen JSON-String, der alle Ein- und Ausgänge abdeckt.

![WISE-4012 Cloud-Konfiguration nutzt den Peakboard-MQTT-Broker templates.peakboard.rocks auf Port 1883 ohne SSL](/assets/2024-10-17/020.png)

Unter **I/O Status** können wir die vier analogen/digitalen Eingänge jeweils auf analog oder digital stellen. In unserem Fall nutzen wir Kanal 1 als analogen Eingang.

![WISE-4012 IO Status, Reiter UI Setting: Kanal 1 im Modus AI, Kanäle 0, 2 und 3 als DI, vorbereitet für Peakboard](/assets/2024-10-17/030.png)

Der Tab **AI** zeigt uns, ob am analogen Eingang bereits ein echter Wert anliegt. So sehen wir, welcher Strom am Eingang gerade gemessen wird.

![WISE-4012 AI-Status mit Zeigerinstrument für Kanal 1 bei 7,1590 V im Bereich +/- 10 V, später von Peakboard gelesen](/assets/2024-10-17/040.png)

## Zugriff per MQTT

So sieht das eingehende JSON aus:

{% highlight json %}
{
  "s": 1,
  "t": "2024-08-08T17:48:21Z",
  "q": 192,
  "c": 0,
  "di1": true,
  "di3": false,
  "di4": false,
  "do1": true,
  "do2": false,
  "ai2": 7158.464,
  "ai_st2": 1
}
{% endhighlight %}

Der folgende Screenshot zeigt, wie die MQTT-Datenquelle auf der Peakboard-Seite konfiguriert wird. Über einen Datenpfad greifen wir auf die Informationen im JSON zu. Die eigentlichen Werte landen direkt in den Spalten der Ausgabetabelle, das JSON muss also nicht weiterverarbeitet werden. Das erledigt die Datenquelle automatisch.

![Peakboard-MQTT-Datenquelle AdvantechMQTT mit Abos und Datenpfaden t, ai2, di1 und do1, der MQTT Tester zeigt die Werte](/assets/2024-10-17/050.png)

Kommen wir zur anderen Richtung. In unserem [Test-Board](/assets/2024-10-17/Wise4012TestBoard.pbmx) gibt es zwei Buttons, mit denen der Ausgang ein- und ausgeschaltet wird.

![Peakboard Designer mit Wise 4012 Test Board, Zeitstempel, Werten AI2, DI1 und DO1 sowie Buttons Switch DO1 on und off](/assets/2024-10-17/060.png)

Sehen wir uns an, wie die MQTT-Nachricht verschickt wird. Dafür verwenden wir die MQTT-Verbindung der Datenquelle wieder.

Das Topic lautet `Advantech/74FE488E8B86/ctl/do1`. Es setzt sich aus der Seriennummer zusammen, gefolgt von `ctl` und dem Namen des Ausgangskanals.

Das JSON, das wir senden, ist ziemlich einfach:
* `{"v":true}`, um den Ausgang einzuschalten.
* `{"v":false}`, um den Ausgang auszuschalten.

![Peakboard-Baustein veröffentlicht das JSON v true auf dem MQTT-Topic Advantech/74FE488E8B86/ctl/do1 zum Schalten](/assets/2024-10-17/070.png)

## Webservice und JSON

Neben der klassischen MQTT-Anbindung bietet das Wise-4012 auch REST-Endpunkte, um den Zustand der Eingangskanäle abzufragen und die Ausgangskanäle zu setzen.

Für den digitalen Eingang nutzen wir den Endpunkt `http://<MyServer>/di_value/slot_0`. Der folgende Screenshot zeigt die JSON-Datenquelle und die zurückgelieferte Struktur. Über den Pfad `DIVal[0]` greifen wir auf den ersten Kanal zu und erhalten seinen Wert.

![Peakboard-JSON-Datenquelle ruft /di_value/slot_0 am WISE-4012 auf, im Dialog Select JSON path ist DIVal 0 gewählt](/assets/2024-10-17/080.png)

Die Endpunkte für die analogen Eingänge enthalten `/ai_value/` statt `/di_value/`. `http://<MyServer>/ai_value/slot_0` liefert also das JSON mit den Daten der analogen Eingänge.

![Peakboard-JSON-Datenquelle ruft /ai_value/slot_0 mit dem Pfad AIVal 1 auf, die Vorschau zeigt Werte des Analogkanals 1](/assets/2024-10-17/090.png)

Um den Wert eines Ausgangs zu setzen, verwenden wir den Endpunkt `http://<MyServer>/do_value/slot_0` und übergeben den JSON-String `{"DOVal":[{"Ch":0,"Val":1}]}`. Das ähnelt der MQTT-Nachricht von vorhin. Ganz wichtig ist, die Nachricht mit dem Verb `PATCH` zu senden. Ein normales `PUT` funktioniert hier nicht. Das folgende Building-Block-Skript führt den Aufruf aus:

![Peakboard-Baustein sendet einen PATCH-Request an den Endpunkt do_value mit Body DOVal Ch 0 Val 1 über AdvantechREST](/assets/2024-10-17/100.png)

## Ergebnis und Fazit

Dass sich sowohl MQTT als auch REST nutzen lassen, ist eine große Stärke des Wise-4012. Das folgende Video zeigt allerdings auch einen Nachteil. Da MQTT ein ereignisbasiertes Protokoll ist, wird jede Wertänderung sofort übertragen und verarbeitet.

Beim Abfragen der Eingangswerte per REST wird dagegen alle paar Sekunden eine Pull-Anfrage geschickt. Wenn es also auf präzise Eingangswerte in Echtzeit ankommt, ist MQTT die bessere Wahl. Ist eine Verzögerung von ein paar Sekunden vertretbar, kann REST einfacher sein, weil kein MQTT-Broker nötig ist.

![Peakboard Wise 4012 Test Board vergleicht MQTT- und REST-Bereich mit Werten AI2 und DI1 und Buttons Switch DO1 on und off](/assets/2024-10-17/result.gif)
