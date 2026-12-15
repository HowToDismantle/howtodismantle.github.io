---
title: "RS485 erklärt und was es mit Modbus RTU zu tun hat"
description: "RS485 erklärt: differenzielle Signale, Verkabelung als Zweidraht-Bus, Abschluss und Leitungslänge, der Bezug zu Modbus RTU und wie Peakboard RS485-Geräte liest."
date: 2023-03-01 00:00:00 +0000
en_url: /modbus/rs485/
tags: modbus
read_more_links:
  - name: Modbus RTU erklärt
    url: /de/modbus/modbus-rtu/
  - name: Modbus auslesen Schritt für Schritt
    url: /de/modbus/modbus-auslesen/
  - name: Artikel rund um Modbus
    url: /de/modbus/
faq:
  - q: Ist RS485 immer Modbus?
    a: "Nein. RS485 legt nur die elektrischen Signale auf den Adern fest, nicht die Nachrichten. Modbus RTU ist in der Industrie das häufigste Protokoll auf RS485, aber auch Profibus DP, BACnet MS/TP, DMX512 für Bühnenlicht und viele Herstellerprotokolle nutzen RS485. Welches Protokoll eine Schnittstelle spricht, steht im Handbuch des Geräts."
  - q: Wie viele Adern braucht man für Modbus?
    a: "Für Modbus RTU über einen Zweidraht-RS485-Bus braucht es ein verdrilltes Adernpaar für die Datenleitungen A und B und eine gemeinsame Masseleitung, also drei Adern. Werden die Geräte über dasselbe Kabel versorgt, kommen zwei Adern für die Spannungsversorgung dazu. Modbus TCP nutzt dagegen ein normales Netzwerkkabel."
  - q: Wie wird Modbus verkabelt?
    a: "Ein Modbus-RTU-Bus wird als Linie von Gerät zu Gerät verkabelt, nicht als Stern. A und B laufen in einem verdrillten, geschirmten Adernpaar, an beiden Enden des Busses sitzt ein Abschlusswiderstand von 120 Ohm zwischen A und B, und eine dritte Ader verbindet die Masse aller Geräte. Alle Geräte nutzen dieselbe Baudrate und Parität und haben jeweils eine eigene Unit ID."
permalink: /de/modbus/rs485/
---
RS485 ist ein elektrischer Standard für die serielle Datenübertragung, bei dem zwei Adern das Signal als Spannungsdifferenz übertragen, sodass bis zu 32 Geräte an einem Bus über bis zu 1.200 Meter kommunizieren können; er legt nur Verkabelung und Signale fest, und Modbus RTU ist das häufigste Protokoll, das darauf läuft.

**Kurz gefasst**

- RS485 überträgt Daten als Spannungsdifferenz zwischen zwei Adern, A und B, und ist dadurch robust gegen Störungen in der Industrie.
- Ein Bus wird als Linie von Gerät zu Gerät verkabelt, mit einem Abschlusswiderstand von 120 Ohm an beiden Enden und einer gemeinsamen Masse.
- RS485 ist die physikalische Schicht und Modbus RTU das Protokoll; RS485 trägt auch andere Protokolle, und Modbus RTU läuft auch über RS232.
- Die Peakboard Box hat keinen RS485-Anschluss, deshalb werden RS485-Geräte über ein Gateway von Modbus RTU auf Modbus TCP angebunden.

## Was ist RS485?

RS485, offiziell TIA-485 oder EIA-485, ist ein Standard von 1983 für die serielle Kommunikation. Er sendet das Signal nicht gegen Masse wie RS232, sondern als Differenz zwischen zwei Adern. Ist Ader B positiver als Ader A, liest der Empfänger den einen logischen Zustand, ist A positiver, den anderen. Störungen von Motoren, Frequenzumrichtern oder Schweißanlagen wirken auf beide Adern eines verdrillten Paars gleich, deshalb bleibt die Differenz erhalten.

Die wichtigsten Eigenschaften im Überblick:

| Eigenschaft | Wert |
|---|---|
| Signal | Differenziell, Spannungsdifferenz zwischen A und B |
| Topologie | Bus, Linie von Gerät zu Gerät |
| Geräte pro Bus | 32 Lasteinheiten ohne Repeater, mehr mit Transceivern geringer Last |
| Leitungslänge | Bis 1.200 Meter bei niedrigen Datenraten |
| Datenrate | Bis 10 Mbit/s auf kurzen Strecken, bei Modbus meist 9600 bis 115200 Baud |
| Betrieb | Meist Halbduplex: Es sendet immer nur ein Gerät |
| Kabel | Verdrilltes, geschirmtes Adernpaar mit einem Wellenwiderstand um 120 Ohm |

## RS485 und Modbus RTU

RS485 und Modbus RTU werden oft in einem Atemzug genannt, arbeiten aber auf verschiedenen Ebenen. RS485 legt fest, wie Bits über die Adern laufen. Modbus RTU legt fest, was diese Bits bedeuten: Unit ID, Function Code, Daten und Prüfsumme. Die Protokollseite erklärt unser Artikel zu [Modbus RTU](/de/modbus/modbus-rtu/).

Die Kombination ist beliebt, weil beides gut zusammenpasst: RS485 verbindet viele Geräte über ein günstiges Kabel, und Modbus RTU spricht jedes Gerät über seine Unit ID an und sorgt dafür, dass immer nur ein Gerät sendet. Voneinander abhängig sind sie aber nicht. RS485 trägt auch Profibus DP, BACnet MS/TP oder DMX512, und Modbus RTU läuft auch über RS232 oder, verpackt in Modbus TCP, über Ethernet.

## Modbus über RS485 richtig verkabeln

![Schaubild eines RS485-Busses mit Gateway auf Modbus TCP für Peakboard, drei Modbus-RTU-Geräten und 120-Ohm-Abschluss](/assets/2027-03-01/rs485-modbus-wiring-de.svg)

Ein paar Regeln entscheiden, ob ein Bus zuverlässig läuft:

1. **Linie, kein Stern:** Der Bus läuft von Gerät zu Gerät. Jedes Gerät wird mit einer kurzen Stichleitung oder besser direkt an seinen Klemmen angeschlossen. Stern- oder Ringverkabelung verursacht Reflexionen und Kommunikationsfehler.
2. **Verdrilltes Paar:** A und B laufen in einem verdrillten Paar eines geschirmten Kabels. Der Schirm wird an einer Stelle geerdet.
3. **Abschluss:** ein Widerstand von 120 Ohm zwischen A und B an beiden physischen Enden des Busses, nicht an jedem Gerät. Viele Geräte und Gateways haben einen zuschaltbaren Abschlusswiderstand eingebaut.
4. **Gemeinsame Masse:** Eine dritte Ader verbindet das Bezugspotenzial (GND oder COM) aller Geräte, damit die Spannungsdifferenz zwischen den Geräten in den Grenzen bleibt.
5. **Ruhepegel:** Wenn kein Gerät sendet, verhindern definierte Ruhepegel auf A und B zufällige Bits. Viele Gateways und Master stellen sie mit eingebauten Widerständen bereit.
6. **Gleiche Einstellungen:** Alle Geräte nutzen dieselbe Baudrate, Parität und Anzahl Stoppbits, und jedes hat seine eigene Unit ID.

## A, B, Plus und Minus: das Beschriftungsproblem

Die Beschriftung der beiden Datenleitungen ist nicht einheitlich. Der Standard nennt sie A und B, Hersteller verwenden aber A und B, D+ und D- oder Plus und Minus, und manche vertauschen die Bedeutung. Unser Temperatursensor im [Artikel zu Modbus RTU](/de/modbus/modbus-rtu/) ist mit `A+` und `B-` beschriftet, während andere Geräte A als negative Leitung kennzeichnen.

In der Praxis ist das weniger dramatisch, als es klingt: Vertauschte Datenleitungen zerstören nichts, das Gerät antwortet einfach nicht. Bleibt ein richtig eingestelltes Gerät stumm, ist das Vertauschen von A und B an diesem Gerät das Erste, was wir ausprobieren.

## RS485 und RS232 im Vergleich

| | RS485 | RS232 |
|---|---|---|
| Signal | Differenziell zwischen zwei Adern | Gegen Masse |
| Geräte | Bis 32 an einem Bus | Genau zwei |
| Leitungslänge | Bis 1.200 Meter | Etwa 15 Meter |
| Störungen | Robust | Empfindlich |
| Anschluss | Meist Schraubklemmen | Meist 9-polig D-Sub |
| Typischer Einsatz | Feldbusse mit Sensoren, Zählern und Antrieben | Punkt-zu-Punkt-Verbindungen, ältere Geräte, Konfigurationsschnittstellen |

## RS485-Geräte an Peakboard anbinden

Die Peakboard Box hat keinen RS485-Anschluss, und der Peakboard Designer bindet Modbus-Geräte über Modbus TCP auf Port 502 an. RS485-Geräte werden deshalb über ein Gateway von Modbus RTU auf Modbus TCP angeschlossen:

1. Die RS485-Geräte werden wie oben beschrieben an die RS485-Klemmen des Gateways verkabelt.
2. Die serielle Seite des Gateways wird auf Baudrate, Parität und Stoppbits der Geräte eingestellt.
3. Das Gateway kommt ins selbe Netzwerk wie die Peakboard Box.
4. Im Peakboard Designer bekommt die Modbus-Datenquelle die IP-Adresse des Gateways, Port 502 und die Unit ID des Geräts, das gelesen werden soll.

Ein Gateway bedient alle Geräte am selben RS485-Bus, die Datenquellen unterscheiden sich nur in der Unit ID. Unser [Artikel zu Modbus RTU](/de/modbus/modbus-rtu/) zeigt diesen Aufbau mit einem echten Sensor und Gateway, und [Modbus auslesen Schritt für Schritt mit Peakboard](/de/modbus/modbus-auslesen/) behandelt die Datenquelle im Detail.

## Weitere Artikel zu Modbus

Das Protokoll über RS485 erklärt [Modbus RTU erklärt am Beispiel eines Sensors](/de/modbus/modbus-rtu/). Alle Artikel zu Modbus sammelt unsere Seite zu [Modbus](/de/modbus/), und die Modbus-Datenquelle selbst beschreibt die [Modbus-Seite von Peakboard](https://www.peakboard.com/datenanbindung/modbus).
