---
title: "Modbus TCP erklärt mit Praxisbeispiel in Peakboard"
description: "Modbus TCP erklärt: MBAP-Header, Port 502, Unit ID und die Unterschiede zu Modbus RTU, mit einem Praxisbeispiel, das ein I/O-Modul in Peakboard ausliest."
date: 2023-03-01 00:00:00 +0000
en_url: /modbus/modbus-tcp/
tags: modbus
read_more_links:
  - name: Modbus RTU erklärt
    url: /de/modbus/modbus-rtu/
  - name: Modbus auslesen Schritt für Schritt
    url: /de/modbus/modbus-auslesen/
  - name: Artikel rund um Modbus
    url: /de/modbus/
faq:
  - q: Ist Modbus TCP dasselbe wie Ethernet?
    a: "Nein. Ethernet ist das Netzwerk, das die Daten transportiert, und Modbus TCP ist eines der Protokolle, die darauf laufen, neben anderen wie OPC UA, MQTT oder EtherNet/IP. Modbus TCP nutzt normale Ethernet-Kabel, Switches und TCP/IP, legt aber selbst nur fest, wie Anfragen und Antworten aufgebaut sind."
  - q: Ist Modbus TCP echtzeitfähig?
    a: "Nicht im strengen Sinn. Modbus TCP läuft über Standard-Ethernet und TCP/IP, die keine garantierten Antwortzeiten bieten, und der Client fragt das Gerät in seinem eigenen Takt ab. Im lokalen Netz dauert eine Anfrage meist nur wenige Millisekunden, was für Dashboards, Überwachung und die meisten Steuerungsaufgaben reicht, für Motion Control mit garantierten Zykluszeiten werden aber Echtzeitprotokolle wie Profinet IRT oder EtherCAT eingesetzt."
  - q: Was ist der Unterschied zwischen Modbus TCP und RTU?
    a: "Modbus RTU läuft seriell, meist über RS485, adressiert Geräte über die Unit ID und sichert jedes Telegramm mit einer CRC-Prüfsumme. Modbus TCP läuft über Ethernet, adressiert Geräte über die IP-Adresse und überlässt die Fehlerprüfung TCP. Function Codes und Register sind in beiden Varianten gleich, deshalb kann ein Gateway zwischen ihnen übersetzen."
  - q: Welchen Port nutzt Modbus TCP?
    a: "Modbus TCP nutzt den TCP-Port 502. Die sichere Variante Modbus/TCP Security mit TLS nutzt Port 802. Manche Geräte erlauben einen anderen Port, und in Netzwerken mit Firewalls muss Port 502 zwischen Client und Gerät offen sein."
permalink: /de/modbus/modbus-tcp/
---
Modbus TCP ist die Ethernet-Variante des Modbus-Protokolls: Ein Client sendet dieselben Anfragen wie bei Modbus RTU, verpackt in einen kleinen Header und über eine TCP-Verbindung an Port 502 des Geräts, sodass sich SPS, I/O-Module und Gateways über ein normales Netzwerk lesen und schreiben lassen, so wie es Peakboard mit seiner Modbus-Datenquelle tut.

**Kurz gefasst**

- Modbus TCP überträgt Modbus-Anfragen über TCP/IP, und Geräte lauschen standardmäßig auf Port 502.
- Der 7 Byte lange MBAP-Header ersetzt Adresse und CRC von Modbus RTU, die Fehlerprüfung übernimmt TCP.
- Die Unit ID gibt es auch bei Modbus TCP: Viele Geräte ignorieren sie, Gateways nutzen sie aber, um das richtige Gerät an einem RS485-Bus dahinter zu erreichen.
- Peakboard liest Modbus TCP mit seiner Modbus-Datenquelle und schreibt Coils und Register aus Lua-Skripten.

## Was ist Modbus TCP?

Modbus wurde 1979 für serielle Leitungen entwickelt. Modbus TCP, 1999 veröffentlicht, bringt dasselbe Modell aus Anfrage und Antwort ins Ethernet. Der Client, etwa eine SPS, ein SCADA-System oder eine Peakboard Box, öffnet eine TCP-Verbindung zum Server, etwa einem I/O-Modul, und sendet Anfragen wie „lies 8 digitale Eingänge ab Adresse 0“. Der Server antwortet über dieselbe Verbindung.

Alles, was ein Modbus-Gerät anbietet, bleibt gleich: die vier Datentabellen Coils, Discrete Inputs, Input Register und Holding Register und die Function Codes, die sie lesen und schreiben. Es ändert sich nur der Rahmen um die Anfrage.

## Das Modbus-TCP-Telegramm und der MBAP-Header

Eine Modbus-TCP-Nachricht beginnt mit dem 7 Byte langen MBAP-Header (Modbus Application Protocol Header), gefolgt von Function Code und Daten:

| Teil | Größe | Inhalt |
|---|---|---|
| Transaction ID | 2 Byte | Vom Client gewählte Nummer, die in der Antwort zurückkommt und Anfrage und Antwort zuordnet |
| Protocol ID | 2 Byte | Bei Modbus immer `0` |
| Length | 2 Byte | Anzahl der folgenden Bytes |
| Unit ID | 1 Byte | Geräteadresse, wichtig hinter Gateways |
| Function Code | 1 Byte | Was zu tun ist, zum Beispiel `0x01` zum Lesen von Coils |
| Daten | bis 252 Byte | Startadresse und Anzahl oder die Werte |

Im Vergleich zu Modbus RTU fehlt die CRC am Ende, weil TCP Übertragungsfehler schon erkennt, und es gibt keine Pausen zwischen den Telegrammen, weil das Längenfeld sagt, wo eine Nachricht endet.

## Modbus TCP Port 502

Jeder Modbus-TCP-Server lauscht standardmäßig auf **TCP-Port 502**. Der Port ist bei der IANA für Modbus registriert, und fast jedes Gerät verwendet ihn. Ein paar Punkte, die wir im Blick behalten sollten:

- **Firewalls:** Port 502 muss vom Client zum Gerät offen sein. In segmentierten Werksnetzen ist das der häufigste Grund, warum ein Gerät auf einen Ping antwortet, aber nicht auf eine Modbus-Anfrage.
- **Andere Ports:** Manche Geräte und Simulatoren erlauben einen anderen Port, etwa wenn mehrere Modbus-Server auf demselben PC laufen. Der Port wird dann im Client neben der IP-Adresse eingetragen.
- **Port 802:** Die sichere Variante Modbus/TCP Security verpackt Modbus in TLS und nutzt Port 802. Bisher unterstützen sie nur wenige Geräte.
- **Keine Anmeldung auf 502:** Einfaches Modbus TCP kennt weder Anmeldung noch Verschlüsselung. Wer Port 502 erreicht, kann lesen und schreiben, deshalb gehören Modbus-Geräte in ein geschütztes Netzwerksegment.

## Die Unit ID bei Modbus TCP

Bei Modbus RTU wählt die Unit ID ein Gerät am Bus aus. Bei Modbus TCP wählt schon die IP-Adresse das Gerät aus, deshalb ignorieren viele Geräte die Unit ID einfach. Der Buskoppler Synergy Logic SLM-MX zum Beispiel antwortet auf jede Unit ID.

Wichtig wird die Unit ID hinter einem Gateway. Ein Gateway von Modbus TCP auf Modbus RTU hat eine IP-Adresse, aber mehrere Sensoren an seinem RS485-Bus. Es leitet jede Anfrage an das Gerät weiter, dessen Unit ID im MBAP-Header steht. Unser [Artikel zu Modbus RTU](/de/modbus/modbus-rtu/) nutzt genau diesen Aufbau.

## Modbus TCP und Modbus RTU im Vergleich

| | Modbus TCP | Modbus RTU |
|---|---|---|
| Physikalische Schicht | Ethernet | Seriell, meist RS485 |
| Adressierung | IP-Adresse, hinter Gateways plus Unit ID | Unit ID 1 bis 247 |
| Fehlerprüfung | TCP/IP | CRC-16 in jedem Telegramm |
| Geschwindigkeit | 10/100 Mbit/s und mehr | Meist 9600 bis 115200 Baud |
| Mehrere Clients | Ja, jeder mit eigener TCP-Verbindung | Nein, ein Client pro Bus |
| Verkabelung | Normale Netzwerkkabel und Switches | Zweidraht-Bus mit Abschlusswiderstand |
| Typische Geräte | SPS, I/O-Module, Gateways, Energiezähler | Sensoren, Zähler, Antriebe |

## Ist Modbus TCP echtzeitfähig?

Nicht im strengen Sinn. Modbus TCP läuft über Standard-Ethernet und TCP/IP, die keine garantierten Antwortzeiten bieten, und der Client fragt das Gerät in seinem eigenen Takt ab. Im lokalen Netz dauert eine einzelne Anfrage meist wenige Millisekunden, schnell genug für Dashboards, Überwachung und die meisten Steuerungsaufgaben. Für Motion Control oder Sicherheitsfunktionen mit garantierten Zykluszeiten kommen stattdessen Echtzeitprotokolle wie Profinet IRT oder EtherCAT zum Einsatz.

## Praxisbeispiel: ein I/O-Modul mit Modbus TCP in Peakboard auslesen

Peakboard spricht Modbus TCP direkt. Die Modbus-Datenquelle braucht drei Verbindungsfelder und drei Angaben:

1. **Server (Slave):** die IP-Adresse des Geräts.
2. **Port:** `502`, außer das Gerät nutzt einen anderen Port.
3. **Unit ID:** `1` oder die Busadresse des Geräts hinter einem Gateway.
4. **Function code:** welche Datentabelle gelesen wird, zum Beispiel `Read coils (0x01)` oder `Read discrete inputs (0x02)`.
5. **Start address:** die nullbasierte Adresse des ersten Werts.
6. **Number of datapoints:** wie viele Werte gelesen werden.

Die folgende Datenquelle liest den Zustand eines digitalen Ausgangs eines I/O-Moduls Advantech ADAM-6051, den die Modbus-Tabelle des Moduls bei Coil 17 führt, die nullbasierte Startadresse ist also 16:

![Peakboard-Modbus-Datenquelle liest Coil 16 eines I/O-Moduls Advantech ADAM-6051 per Modbus TCP auf Port 502 mit Unit ID 1](/assets/2026-05-11/peakboard-modbus-tcp-data-source-adam-6051.png)

Das zweite Beispiel liest acht digitale Eingänge eines Buskopplers Synergy Logic SLM-MX mit Function Code 2 und einem Neuladeintervall von einer Sekunde, schnell genug für Live-I/O:

![Peakboard-Modbus-Datenquelle liest jede Sekunde acht digitale Eingänge eines Buskopplers Synergy Logic SLM-MX per Modbus TCP](/assets/2026-10-05/peakboard-modbus-data-source-discrete-inputs-slm-sim-8.png)

Die Vorschau liefert eine Spalte, benannt nach der Startadresse, etwa `Data_From_16`, mit einer Zeile pro Datenpunkt. Schreiben funktioniert per Skript über die geteilte Verbindung, zum Beispiel `writesinglecoil(0, true)`, um das erste Relais einzuschalten. Das vollständige Beispiel mit Lesen und Schreiben steht in unserem Artikel zum [Synergy Logic SLM-MX](/de/hardware/io-module/synergy-logic-slm-mx/).

## Weitere Artikel zu Modbus

Alle Schritte vom Gerätehandbuch bis zum richtigen Wert, inklusive Adressumrechnung und Skalierung, sammelt [Modbus auslesen Schritt für Schritt mit Peakboard](/de/modbus/modbus-auslesen/). Die serielle Seite mit RS485-Verkabelung und Gateway zeigt [Modbus RTU erklärt](/de/modbus/modbus-rtu/). Register, Function Codes und die Geschichte des Protokolls stehen auf unserer Seite zu [Modbus](/de/modbus/), und die Modbus-Datenquelle selbst beschreibt die [Modbus-Seite von Peakboard](https://www.peakboard.com/datenanbindung/modbus).
