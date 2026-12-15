---
title: "Modbus RTU erklärt am Beispiel eines Sensors"
description: "Modbus RTU erklärt an einem echten RS485-Sensor: Input Register, Unit ID und ein Gateway auf Modbus TCP, damit Peakboard Temperatur und Feuchte ohne Code liest."
date: 2024-04-24 12:00:00 +0200
en_url: /modbus/modbus-rtu/
tags: modbus hardware
image: /assets/2024-04-24/title.png
read_more_links:
  - name: Artikel rund um Modbus
    url: /de/modbus/
  - name: Temperatur- und Feuchtigkeitstransmitter
    url: https://www.amazon.de/dp/B09FPSHXD5?psc=1&ref=ppx_yo2ov_dt_b_product_details
  - name: TCP-Gateway, Seriell-zu-Ethernet-Konverter
    url: https://www.amazon.de/dp/B0BR4RX4CX?psc=1&ref=ppx_yo2ov_dt_b_product_details
downloads:
  - name: ModbusHumidityAndTemperature.pbmx
    url: /assets/2024-04-24/ModbusHumidityAndTemperature.pbmx
faq:
  - q: Ist RS485 gleich Modbus RTU?
    a: "Nein. Modbus RTU ist das Protokoll, das die Nachrichten festlegt, und RS485 ist die elektrische Schnittstelle, die sie über zwei Adern überträgt. Modbus RTU läuft meist über RS485, kann aber auch über RS232 laufen, und RS485 wird auch von vielen anderen Protokollen wie Profibus DP oder DMX genutzt."
  - q: Was ist der Unterschied zwischen Modbus RTU und Modbus ASCII?
    a: "Beide sind serielle Varianten von Modbus mit denselben Function Codes und Registern. Modbus RTU sendet kompakte binäre Telegramme mit CRC-Prüfsumme und trennt Nachrichten durch Pausen auf der Leitung. Modbus ASCII sendet jedes Byte als zwei lesbare Hexadezimalzeichen, beginnt jede Nachricht mit einem Doppelpunkt, beendet sie mit Wagenrücklauf und Zeilenvorschub und nutzt eine LRC-Prüfsumme, die Nachrichten sind dadurch etwa doppelt so lang. Heute ist Modbus RTU die weitaus häufigere Variante."
  - q: Welche Baudrate nutzt Modbus RTU?
    a: "Die Modbus-Spezifikation nennt 19200 Baud als Standard und verlangt zusätzlich 9600 Baud, in der Praxis ist 9600 bei Sensoren sehr verbreitet, und viele Geräte unterstützen auch höhere Raten wie 38400 oder 115200 Baud. Entscheidend ist, dass alle Geräte am selben Bus dieselbe Baudrate, Parität und Anzahl Stoppbits verwenden."
redirect_from:
  - /de/Modbus-Wahnsinn-Einen-Modbus-RTU-Sensor-von-Grund-auf-ansprechen.html
permalink: /de/modbus/modbus-rtu/
---
Modbus RTU ist die serielle Variante des Modbus-Protokolls: Geräte an einem RS485-Bus tauschen kompakte binäre Telegramme aus, und jede Anfrage spricht ein Gerät über seine Unit ID an. In diesem Artikel schließen wir einen Modbus-RTU-Sensor für Temperatur und Luftfeuchte über ein Gateway von Modbus RTU auf Modbus TCP an Peakboard an und lesen seine Input Register mit der Modbus-Datenquelle, ganz ohne Skript.

**Kurz gefasst**

- Modbus RTU sendet binäre Telegramme mit Unit ID, Function Code, Daten und CRC-Prüfsumme über eine serielle Leitung, meist RS485.
- Alle Geräte an einem Bus teilen sich dieselben Adern und dieselben seriellen Einstellungen wie 9600 oder 19200 Baud, und jedes hat eine eigene Unit ID zwischen 1 und 247.
- Messwerte eines Sensors liegen meist in Input Registern, die mit Function Code 4 gelesen werden, und welche Werte in welchem Register stehen, steht in der Dokumentation des Geräts.
- Peakboard liest Modbus TCP, deshalb wird ein RS485-Gerät über ein Gateway angebunden, und die Datenquelle braucht nur die IP-Adresse des Gateways und die Unit ID des Sensors.

## So funktioniert Modbus RTU

Modbus RTU folgt einem strengen Muster aus Anfrage und Antwort. Ein Gerät, der Client (früher Master genannt), etwa eine SPS oder ein Gateway, sendet eine Anfrage auf den Bus. Jede Anfrage enthält die **Unit ID** (auch Slave-ID) eines Geräts, eine Zahl zwischen 1 und 247. Nur das Gerät mit dieser ID antwortet, alle anderen ignorieren die Nachricht.

Ein Modbus-RTU-Telegramm besteht aus vier Teilen:

| Teil | Größe | Inhalt |
|---|---|---|
| Unit ID | 1 Byte | Adresse des Geräts am Bus |
| Function Code | 1 Byte | Was zu tun ist, zum Beispiel `0x04` zum Lesen von Input Registern |
| Daten | 0 bis 252 Byte | Startadresse und Anzahl der Register in der Anfrage, die Werte in der Antwort |
| CRC | 2 Byte | Prüfsumme, die Übertragungsfehler erkennt |

Es gibt kein Start- oder Endezeichen. Ein Telegramm endet, wenn die Leitung mindestens 3,5 Zeichenzeiten lang still war. Deshalb ist RTU kompakt und schnell, und deshalb müssen alle Geräte am Bus exakt dieselben seriellen Einstellungen verwenden.

Jedes Modbus-Gerät ordnet seine Daten in vier Tabellen:

| Datentabelle | Zugriff | Größe | Typischer Inhalt |
|---|---|---|---|
| Coils | Lesen und schreiben | 1 Bit | Schaltausgänge, etwa ein Relais |
| Discrete Inputs | Nur lesen | 1 Bit | Digitale Eingänge, etwa ein Endschalter |
| Input Register | Nur lesen | 16 Bit | Messwerte, etwa eine Temperatur |
| Holding Register | Lesen und schreiben | 16 Bit | Sollwerte und Konfigurationswerte |

Unser Sensor liefert Messwerte, also lesen wir Input Register.

## Modbus RTU und RS485

Modbus RTU legt die Nachrichten fest, und RS485 ist die elektrische Schnittstelle, die sie meist überträgt. RS485 überträgt das Signal als Spannungsdifferenz zwischen zwei Adern, A und B genannt (manchmal auch D+ und D-), und ist dadurch auch über lange Strecken unempfindlich gegen Störungen. Ein Bus kann bis zu 1.200 Meter lang sein und verbindet ohne Repeater bis zu 32 Geräte. Beide Enden des Busses werden mit einem Widerstand von 120 Ohm abgeschlossen, und eine gemeinsame Masseleitung zwischen den Geräten ist empfehlenswert.

Unser Sensor zeigt genau das auf seinem Etikett: `B-` und `A+` für RS485 und zwei Klemmen für die Spannungsversorgung.

## Baudrate und serielle Einstellungen

Bevor die erste Anfrage funktioniert, brauchen alle Geräte am Bus dieselben seriellen Einstellungen:

| Einstellung | Übliche Werte | Hinweis |
|---|---|---|
| Baudrate | 9600 oder 19200 | 19200 ist der Standard der Modbus-Spezifikation, 9600 ist bei Sensoren sehr verbreitet |
| Datenbits | 8 | Bei Modbus RTU immer 8 |
| Parität | Gerade, keine oder ungerade | Die Spezifikation sieht gerade Parität vor, viele Geräte werden ohne Parität ausgeliefert |
| Stoppbits | 1 oder 2 | Laut Spezifikation 1 mit Parität, 2 ohne Parität |

Eine falsche Baudrate oder Parität erzeugt keine Fehlermeldung. Das Gerät antwortet einfach nicht, deshalb sind diese Einstellungen das Erste, was wir prüfen, wenn ein Modbus-RTU-Gerät stumm bleibt. Die Werte im Auslieferungszustand stehen in der Dokumentation des Geräts.

## Modbus RTU, Modbus ASCII und Modbus TCP im Vergleich

| | Modbus RTU | Modbus ASCII | Modbus TCP |
|---|---|---|---|
| Übertragung | Seriell, meist RS485 | Seriell | Ethernet, TCP-Port 502 |
| Kodierung | Binär | Lesbare Hexadezimalzeichen | Binär |
| Fehlerprüfung | CRC-16 | LRC | Übernimmt TCP/IP |
| Geräteadresse | Unit ID 1 bis 247 | Unit ID 1 bis 247 | IP-Adresse plus Unit ID |
| Typischer Einsatz | Sensoren, Zähler, Antriebe | Selten, ältere Geräte | SPS, I/O-Module, Gateways |

Function Codes und Register sind in allen drei Varianten gleich. Ein Gateway kann deshalb zwischen Modbus RTU und Modbus TCP übersetzen, ohne die Bedeutung einer Anfrage zu ändern.

## Die Hardware: Sensor und Gateway

Für unser Beispiel verwenden wir einen Temperatur- und Feuchtigkeitstransmitter vom Typ XY-MD02. Neben den beiden Leitungen für die Spannungsversorgung hat er die beiden RS485-Kommunikationsleitungen.

![Modbus-RTU-Sensor XY-MD02 für Temperatur und Luftfeuchte mit den RS485-Klemmen A+ und B- auf einer Hutschiene, für Peakboard](/assets/2024-04-24/010.jpeg)

Peakboard arbeitet mit Modbus TCP über das normale Netzwerk und hat keine serielle Schnittstelle für RS485. Deshalb brauchen wir ein zweites Gerät: ein Gateway, das Modbus RTU auf der seriellen Seite in Modbus TCP auf der Ethernet-Seite übersetzt. Wir verwenden einen USR-TCP232-410s, der auf der einen Seite RS232 und RS485 und auf der anderen Ethernet bietet.

Das Protokoll bleibt dasselbe, das Gateway ändert nur den Transportweg. Seine serielle Seite muss zu den Einstellungen des Sensors passen, und das Gateway arbeitet in dem Modus, der Modbus TCP in Modbus RTU umsetzt. Ein Gateway bedient alle Geräte am selben RS485-Bus, jedes mit seiner eigenen Unit ID.

![Serieller Device-Server USR-TCP232-410s als Gateway von Modbus RTU auf Modbus TCP mit RS485 und Ethernet für Peakboard](/assets/2024-04-24/020.jpeg)

Der Sensor hängt an den RS485-Klemmen des Gateways, und das Gateway ist im selben Netzwerk wie die Peakboard Box und der Peakboard Designer.

## Die Modbus-Datenquelle in Peakboard einrichten

Im Peakboard Designer legen wir eine Modbus-Datenquelle an und füllen diese Felder aus:

1. **Server (Slave):** die IP-Adresse des Gateways, in unserem Fall `192.168.20.80`.
2. **Port:** `502`, der Standardport für Modbus TCP.
3. **Unit ID:** die Busadresse des Sensors, in unserem Fall `1`.
4. **Function code:** `Read input registers (0x04)`, weil Temperatur und Luftfeuchte Input Register sind.
5. **Start address** und **Number of datapoints:** `1` und `2`, weil die Dokumentation des Sensors die Temperatur bei Input-Register-Adresse 1 und die Luftfeuchte bei Adresse 2 führt.

Stimmt alles, zeigt die Vorschau rechts sofort die Werte. Der Sensor meldet die Temperatur in Zehntelgrad und die Luftfeuchte in Zehntelprozent, `219` bedeutet also 21,9 °C.

![Peakboard-Modbus-Datenquelle mit Gateway-IP, Port 502, Unit ID 1, Function Code 0x04 und zwei Input Registern in der Vorschau](/assets/2024-04-24/030.png)

Um die Werte richtig anzuzeigen, braucht es kein Skript. Wir nutzen das normale Zahlenformat des Text-Controls: einen Multiplikator von `0.1`, eine Nachkommastelle und die Einheit als Suffix.

![Benutzerdefiniertes Zahlenformat in Peakboard mit Multiplikator 0.1, einer Nachkommastelle und Suffix °C für die Temperatur](/assets/2024-04-24/040.png)

## Ergebnis und Fazit

Einen Modbus-RTU-Sensor auszulesen ist nicht schwer, sobald die Hardware-Seite klar ist: die richtige Verdrahtung von A und B, passende serielle Einstellungen an Sensor und Gateway und die Unit ID des Sensors. Um eines kommen wir aber nicht herum, die Dokumentation des Sensors. Modbus legt nicht fest, welches Register welchen Wert in welcher Einheit enthält, deshalb hat jeder Hersteller seine eigene Registerbelegung.

![Peakboard-Dashboard mit Temperatur und Luftfeuchte des Modbus-RTU-Sensors, über das Gateway gelesen und ohne Code formatiert](/assets/2024-04-24/050.png)

## Weitere Artikel zu Modbus

Ein Modbus-TCP-Gerät, das kein Gateway braucht, mit digitalen Eingängen und Relais-Coils, zeigt unser Artikel zum [Buskoppler Synergy Logic SLM-MX](/de/hardware/io-module/synergy-logic-slm-mx/), und unser [Überblick über I/O-Module](/de/hardware/io-module/io-module-ueberblick/) vergleicht Modbus mit den anderen Wegen, Ein- und Ausgänge anzubinden. Register, Function Codes und die Unterschiede zwischen RTU und TCP sammelt unsere Seite zu [Modbus](/de/modbus/), und die Modbus-Datenquelle selbst beschreibt die [Modbus-Seite von Peakboard](https://www.peakboard.com/datenanbindung/modbus).
