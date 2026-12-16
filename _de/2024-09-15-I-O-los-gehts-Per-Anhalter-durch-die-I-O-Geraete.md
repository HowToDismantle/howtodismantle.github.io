---
title: "I/O-Module für Peakboard im Überblick"
description: "I/O-Module verbinden Taster, Lichtschranken und Ampeln mit Peakboard. Wir vergleichen die fünf häufigsten Anbindungsarten und stellen fünf I/O-Module vor."
date: 2024-09-15 12:00:00 +0200
en_url: /hardware/io-modules/io-devices-guide/
tags: hardware mqtt api opcua modbus
image: /assets/2024-09-15/title.png
read_more_links:
  - name: I/O, los geht's - Den ICP DAS ET-2254 mit MQTT und Peakboard entfesseln
    url: /de/hardware/io-module/icp-das-et-2254/
redirect_from:
  - /de/I-O-los-gehts-Per-Anhalter-durch-die-I-O-Geraete.html
permalink: /de/hardware/io-module/io-module-ueberblick/
---
I/O-Module verbinden einfache Sensoren wie Taster, Lichtschranken und Temperaturfühler sowie Aktoren wie Ampeln und Sirenen mit dem Netzwerk, und Peakboard spricht mit ihnen über OPC UA, MQTT, REST, Modbus oder eine direkte Verbindung. In diesem Artikel vergleichen wir diese fünf Anbindungsarten und stellen fünf [I/O-Module](/de/hardware/io-module/) mit ihren Stärken vor.

In diesem Blog haben wir schon oft erklärt, wie sich verschiedenste Geräte an Peakboard anbinden und damit ansprechende Anwendungen bauen lassen. Eine Gerätefamilie sind die I/O-Geräte. Über sie werden alle möglichen Sensoren angeschlossen, etwa Lichtschranken, Taster und Temperatursensoren. Auf der Ausgangsseite finden sich häufig Aktoren wie Signalampeln und akustische Alarme.

Auf dem Markt gibt es buchstäblich Hunderte solcher I/O-Geräte, und die allermeisten davon funktionieren sehr gut mit Peakboard. Für Kunden, die gerade erst anfangen und herausfinden wollen, auf welche Marke oder welches Gerät sie ihre Architektur aufbauen sollen, kann das verwirrend sein.

In diesem Artikel sehen wir uns die fünf gängigsten Wege an, eine Peakboard Box mit einem I/O-Gerät zu verbinden. Außerdem stellen wir einige I/O-Geräte und ihre Eigenschaften vor.

## Technische Anbindung

Es gibt unzählige Wege, I/O-Geräte anzubinden, aber diese fünf sind bei Peakboard-Kunden am weitesten verbreitet.

1. **OPC UA.** Das I/O-Gerät stellt einen OPC-UA-Endpunkt bereit, und Peakboard verbindet sich als Client mit diesem OPC-UA-Server. Je nach Gerät ist die Zahl der Peakboard-Clients unter Umständen auf 3 oder 5 begrenzt.
2. **MQTT.** Das I/O-Gerät ist mit einem MQTT-Broker verbunden, und Peakboard verbindet sich ebenfalls mit diesem Broker. Der bidirektionale Datenfluss entsteht durch den Austausch von Nachrichten über MQTT-Topics.
3. **Modbus.** Das I/O-Gerät stellt einen Modbus-TCP-Endpunkt bereit und lässt sich über die Modbus-Datenquelle in der Peakboard-Anwendung ansprechen.
4. **REST API.** Das I/O-Gerät stellt einen REST-API-Endpunkt bereit, den Peakboard über die JSON-Datenquelle nutzen kann.
5. **SPS.** Das I/O-Gerät hängt nicht direkt am Netzwerk, sondern an einer SPS. In diesem Fall spricht die Peakboard-Anwendung mit der SPS (ob Siemens, Mitsubishi, Rockwell oder ein anderer Hersteller). Dieser Weg ist nur dann sinnvoll, wenn die Peakboard-Anwendung diese SPS-Verbindung ohnehin schon für andere Aufgaben nutzt.

### Advantech WISE-4012

Das Advantech WISE-4012 bringt Folgendes mit:

* 4 analoge/digitale Eingänge
* 2 digitale Ausgänge

Es unterstützt den Zugriff per MQTT, REST API und Modbus. Es ist ausschließlich für den Betrieb im WLAN gedacht, einen LAN-Anschluss gibt es also nicht.

Geschätzte Kosten: 160 EUR

Ein passender Artikel in diesem Blog: [I/O, los geht's - Das Advantech-WISE-4012-Modul verstehen und mit Peakboard ein bisschen zaubern](/de/hardware/io-module/advantech-wise-4012/)

[Direkt zum Hersteller](https://buy.advantech.eu/SRP-IoT-Gateways/IoT-Gateways-Devices-IoT-Wireless-I-O/model-WISE-4012-AE.htm?gad_source=1&gclid=Cj0KCQjw6uWyBhD1ARIsAIMcADqrDuho0MeX74GCqbDntv0ghvNkM322MBmhCc3lf9Dh2iv-wFQGe7AaAl6ZEALw_wcB)

![Advantech WISE-4012 als WLAN-I/O-Modul mit Antenne und grüner Klemmleiste, eine I/O-Geräteoption für Peakboard](/assets/2024-09-15/010.png)

### ICP DAS ET-2254

Das ET-2254 ist ideal für kabelgebundene Netzwerke. Es bietet 16 I/O-Ports, die sich frei als Ein- oder Ausgang festlegen lassen. Der Zugriff ist per MQTT und Modbus möglich.

Geschätzte Kosten: 173 EUR

Ein passender Artikel in diesem Blog: [I/O, los geht's - Den ICP DAS ET-2254 mit MQTT und Peakboard entfesseln](/de/hardware/io-module/icp-das-et-2254/)

[Direkt zum Hersteller](https://www.icpdas.com/en/product/ET-2254)

![ICP DAS ET-2254 als Hutschienen-I/O-Modul mit 16 DIO-Kanälen und oranger Klemmleiste, kabelgebunden für Peakboard](/assets/2024-09-15/020.png)

### ICP DAS U-7560M

Die U-7500-Serie bringt eine OPC-UA-Schnittstelle für eine besonders einfache Anbindung mit. Das Gerät hat 6 Eingänge und 6 Ausgänge. MQTT wird ebenfalls unterstützt, aber wenn beides zur Verfügung steht, ist OPC UA gegenüber MQTT vorzuziehen.

Geschätzte Kosten: 176 EUR

Ein passender Artikel in diesem Blog: [I/O, los geht's - Die ICP-DAS-U-7500-Serie mit OPC UA entfesseln](/de/hardware/io-module/icp-das-u-7500/)

[Direkt zum Hersteller](https://icpdas-europe.com/Remote-I-O-Module/MQTT/U-7560M-CR)

![ICP DAS UA-7560M als Ethernet-I/O-Modul mit sechs Relaisausgängen, sechs Digitaleingängen und PoE für Peakboard](/assets/2024-09-15/030.png)

### Pepperl+Fuchs IO-Link-Master ICE2-8IOL-G65L-V1D

Dieses Gerät unterstützt IO-Link-Geräte und -Sensoren. Die Konfiguration über die Weboberfläche ist einfach.

Für die Anbindung stehen OPC, MQTT und Modbus zur Wahl. Das Schöne an OPC UA ist, dass sich die Attribute des angeschlossenen IO-Link-Geräts in der Knotenstruktur widerspiegeln. So lassen sich die richtigen Werte beim Design leicht finden und anbinden. Der Nachteil: Geräte rund um IO-Link sind in der Regel deutlich teurer.

Geschätzte Kosten: 700-900 EUR

Ein passender Artikel in diesem Blog: [I/O, los geht's - Ganz verrückt nach dem Pepperl+Fuchs IO-Link-Master ICE2-8IOL-G65L-V1D](/de/hardware/io-module/pepperl-fuchs-io-link-master/)

[Direkt zum Hersteller](https://www.pepperl-fuchs.com/germany/de/classid_4996.htm?view=productdetails&prodid=96749
)

![Pepperl+Fuchs IO-Link-Master ICE2-8IOL-G65L-V1D mit acht M12-Ports und Aufdruck OPC UA und Modbus TCP für Peakboard](/assets/2024-09-15/040.jpg)

### Advantech ADAM-6051

Das Advantech ADAM-6051 ist ein kompaktes, Ethernet-basiertes I/O-Modul mit:

* 12 digitalen Eingängen
* 2 digitalen Ausgängen
* 2 eingebauten Zählern

Es unterstützt die Protokolle MQTT, Modbus/TCP und SNMP. Die Konfiguration erfolgt über ein Desktop-Tool oder die Weboberfläche. Die MQTT-Anbindung ist unkompliziert und funktioniert gut mit Peakboard.

Geschätzte Kosten: 150 EUR

Ein passender Artikel in diesem Blog: [I/O, los geht's - Advantech ADAM-6051](/de/hardware/io-module/adam-6051/)

[Direkt zum Hersteller](https://www.advantech.com/en-us/products/a67f7853-013a-4b50-9b20-01798c56b090/adam-6051/mod_553e7ce9-ca10-4990-a130-0033d1b28566)

![Blaues Advantech ADAM-6051 Ethernet-Datenerfassungsmodul mit 12 Digitaleingängen, 2 Ausgängen und Zählern für Peakboard](/assets/2024-09-15/050.png)

### Synergy Logic SLM-MX

Das SLM-MX fällt in dieser Liste aus der Reihe, denn für sich allein hat es überhaupt keine I/Os. Es ist ein Buskoppler: Module werden daneben auf dieselbe Hutschiene geklickt, und der Koppler bildet bis zu 8 davon in einer einzigen Modbus-Registertabelle hinter einer einzigen IP-Adresse ab.

* 8 Modulsteckplätze hinter einer IP-Adresse und einer Peakboard-Verbindung
* Module für digitale Ein- und Ausgänge, Relais, 0-20 mA, 0-10 V und Thermoelemente
* Ein Eingangssimulator-Modul mit echten Kippschaltern, mit dem sich testen lässt, ohne dass irgendetwas verdrahtet ist

Modbus TCP ist die einzige Option - es gibt kein MQTT, kein OPC UA und keine Weboberfläche, und die Konfiguration läuft über ein Windows-Desktop-Tool. Wir tauschen also Komfort gegen Flexibilität: Wächst die Zahl der I/Os, wählen wir einfach weitere Module statt eines anderen Produkts, dafür hängt die Adresszuordnung davon ab, welche Module gesteckt sind, und nicht davon, was in einem Datenblatt steht.

Geschätzte Kosten: 99 USD für den Koppler, rund 191 USD für einen einsatzfähigen Knoten mit 16 Eingängen

Ein passender Artikel in diesem Blog: [I/O, los geht's - Synergy Logic SLM-MX](/de/hardware/io-module/synergy-logic-slm-mx/)

[Direkt zum Hersteller](https://www.synergy-logic.com/)

![Synergy Logic SLM-MX Buskoppler mit Eingangssimulator SIM-8, Relaismodul RLY-16 und AI4-AO2-mA-Modul für Peakboard](/assets/2024-09-15/060.jpg)

## Überblick


|  | WISE-4012​ | ET-2254​​ | U-7560M CR​​ | IO-Link​​ | ADAM-6051 | SLM-MX |
| ------------- | ------------- |
| WLAN​  | X |  |  |  |  |  |
| Ethernet​  |  | X | X | X | X | X |
| OPC-UA​  |  |  | X | X |  |  |
| MQTT​  | X | X | X | X | X |  |
| Modbus​  | X | X |  | X | X | X |
| IO-Link  |  |  |  | X |  |  |


