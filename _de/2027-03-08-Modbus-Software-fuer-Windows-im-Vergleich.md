---
title: "Modbus-Software für Windows im Vergleich"
description: "Modbus-Software für Windows im Vergleich: kostenlose und kommerzielle Clients wie Modbus Poll, QModMaster und mbpoll und die Vorschau in Peakboard."
date: 2023-03-01 00:00:00 +0000
en_url: /modbus/modbus-tcp-client/
tags: modbus
read_more_links:
  - name: Modbus TCP erklärt
    url: /de/modbus/modbus-tcp/
  - name: Modbus auslesen Schritt für Schritt
    url: /de/modbus/modbus-auslesen/
  - name: Artikel rund um Modbus
    url: /de/modbus/
faq:
  - q: Gibt es kostenlose Software für Modbus?
    a: "Ja. QModMaster und mbpoll sind kostenlose Open-Source-Clients, die Coils und Register über Modbus TCP und Modbus RTU lesen und schreiben, und der Radzio Modbus Master Simulator ist ein kostenloser grafischer Client für Windows. Kommerzielle Tools wie Modbus Poll bieten eine zeitlich begrenzte Testversion für erste Tests."
  - q: Was ist ein Modbus-TCP-Client?
    a: "Ein Modbus-TCP-Client ist das Programm, das über Ethernet Anfragen an ein Modbus-Gerät schickt, meist an Port 502, und die Antworten empfängt. Das Gerät, etwa eine SPS, ein Energiezähler oder ein I/O-Modul, ist der Server und antwortet nur. Testtools, SCADA-Systeme und Dashboards wie Peakboard sind alle Modbus-TCP-Clients."
  - q: Welche Software liest Modbus-Daten aus?
    a: "Für Tests lesen Tools wie Modbus Poll, QModMaster oder mbpoll Coils und Register und zeigen die Rohwerte. Im Dauerbetrieb lesen SCADA-Systeme, Steuerungen, Edge-Gateways und Dashboard-Software wie Peakboard dieselben Daten und zeigen oder verarbeiten sie. Alle brauchen IP-Adresse, Port, Unit ID, Function Code und Startadresse."
permalink: /de/modbus/modbus-software/
---
Ein Modbus-TCP-Client ist ein Programm, das über Ethernet Anfragen an ein Modbus-Gerät schickt und die Werte seiner Coils und Register anzeigt, und für Windows gibt es kostenlose Testclients wie QModMaster, mbpoll und den Radzio Modbus Master Simulator, das kommerzielle Standardtool Modbus Poll und den Peakboard Designer, dessen Modbus-Datenquelle eine Vorschau der Werte zeigt.

**Kurz gefasst**

- Ein Testclient ist der schnellste Weg zu prüfen, ob ein Modbus-Gerät antwortet und ob die Registeradressen aus dem Handbuch stimmen.
- Modbus Poll ist das verbreitetste kommerzielle Tool, QModMaster, mbpoll und der Radzio Modbus Master Simulator sind kostenlose Alternativen.
- Jeder Client braucht dieselben fünf Angaben: IP-Adresse, Port 502, Unit ID, Function Code und Startadresse.
- Der Peakboard Designer lädt eine Vorschau der Werte direkt in der Modbus-Datenquelle, vorher muss aber eine Datenquelle mit Verbindung angelegt sein.

## Was ist ein Modbus-TCP-Client?

Modbus folgt einem Client-Server-Modell, das ältere Dokumente Master und Slave nennen. Der **Server** ist das Gerät: eine SPS, ein Energiezähler, ein I/O-Modul oder ein Gateway vor RS485-Geräten. Er hält die Daten in seinen Coils und Registern und antwortet nur. Der **Client** fragt: Er schickt eine Anfrage mit Function Code und Adresse an Port 502 und empfängt die Werte. Wie eine solche Anfrage auf der Leitung aussieht, erklärt [Modbus TCP erklärt mit Praxisbeispiel](/de/modbus/modbus-tcp/).

Testclients sind dafür da, in ein Gerät zu schauen, bevor eine Anwendung entsteht: Antwortet das Gerät überhaupt, stimmt die Unit ID, in welcher Tabelle und an welcher Adresse liegt der Wert, und muss er skaliert werden. Ist das geklärt, liest der Client im Dauerbetrieb, etwa ein SCADA-System oder ein Peakboard-Dashboard, dieselben Adressen.

## Modbus-TCP-Clients für Windows im Vergleich

| Client | Lizenz | Protokolle | Besonderheiten |
|---|---|---|---|
| Modbus Poll (Witte Software) | Kommerziell, zeitlich begrenzte Testversion | Modbus TCP, RTU, ASCII | Das Standardtool vieler Integratoren, mit mehreren Lesefenstern gleichzeitig, Datenformaten von 16-Bit-Ganzzahl bis 64-Bit-Gleitkommazahl, Protokollierung und Verkehrsmonitor |
| QModMaster | Open Source | Modbus TCP, RTU | Grafischer Client für Windows und Linux, liest und schreibt alle vier Tabellen und zeigt den rohen Busverkehr |
| Radzio Modbus Master Simulator | Kostenlos | Modbus TCP, RTU | Kleiner grafischer Client für Windows, der Coils und Register liest und schreibt |
| mbpoll | Open Source | Modbus TCP, RTU | Client für die Kommandozeile, nützlich in Skripten und auf Gateways ohne Desktop |
| Simply Modbus TCP Client | Kommerziell, kostenlose Demo | Modbus TCP | Zeigt jede Anfrage und Antwort Byte für Byte, gut zum Lernen des Telegrammaufbaus |
| Peakboard Designer | Teil von Peakboard | Modbus TCP | Vorschau der Werte in der Modbus-Datenquelle, direkt mit dem Dashboard verbunden |

Für einen ersten Blick auf ein unbekanntes Gerät sind Modbus Poll oder QModMaster die übliche Wahl. Auf einem Rechner ohne Desktop, etwa einem Linux-Gateway, erledigt mbpoll die Arbeit im Terminal. Eine Anfrage mit mbpoll, die zwei Holding Register ab Adresse 0 von Unit 1 liest, sieht so aus:

```
mbpoll -m tcp -a 1 -t 4 -r 1 -c 2 192.168.1.50
```

Dabei zählt mbpoll die Referenz standardmäßig ab 1, `-r 1` ist also die Protokolladresse 0. Dieselbe Frage nach dem Versatz um eins stellt sich in fast jedem Tool; [Modbus-Register und Adressen erklärt](/de/modbus/modbus-register/) zeigt, wie sich die Adressen umrechnen lassen.

## Was jeder Modbus-Client braucht

Die Einstellungen sind in jedem Tool dieselben:

1. **IP-Adresse und Port:** die Adresse des Geräts oder Gateways und Port 502, sofern das Gerät keinen anderen nutzt.
2. **Unit ID:** die Geräteadresse. Direkt angeschlossene Geräte akzeptieren oft jeden Wert oder 1, ein Gateway leitet Anfragen anhand der Unit ID an das richtige RS485-Gerät weiter.
3. **Function Code:** legt die Tabelle fest, etwa 03 für Holding Register oder 04 für Input Register. Die [Übersichtstabelle der Modbus Function Codes](/de/modbus/modbus-function-codes/) listet alle Codes.
4. **Startadresse und Anzahl:** wo das Lesen beginnt und wie viele Coils oder Register gelesen werden.
5. **Datenformat:** wie die Werte zu deuten sind, etwa ohne oder mit Vorzeichen oder als 32-Bit-Gleitkommazahl über zwei Register.

Antwortet ein Gerät gar nicht, liegt das Problem bei IP-Adresse, Port oder einer Firewall. Antwortet es mit einer Ausnahme, steht die Verbindung, und Function Code oder Adresse sind falsch.

## Der Peakboard Designer als Modbus-Client

Auch Peakboard ist ein Modbus-TCP-Client, und die Modbus-Datenquelle im Designer bietet, was ein Testclient braucht. Im Dialog der Datenquelle tragen wir IP-Adresse, Port, Unit ID, Function Code, Startadresse und Anzahl der Datenpunkte ein. **Daten laden** zeigt dann die aktuellen Werte in der Vorschau, eine Zeile pro Coil oder Register, ohne dass ein einziges Control auf der Fläche liegt.

![Peakboard-Modbus-Datenquelle liest 16 Coils eines Relaismoduls Synergy Logic SLM-RLY-16 mit den Werten in der Vorschau](/assets/2026-10-05/peakboard-modbus-data-source-coils-slm-rly-16.png)

Mit der Vorschau lassen sich Function Codes und Adressen leicht durchprobieren, bis die richtigen Werte erscheinen, und die Option **Signed** zeigt sofort, ob ein Wert eine vorzeichenbehaftete Ganzzahl ist.

![Peakboard-Modbus-Datenquelle mit Function Code 0x04 und Startadresse 1 zum Lesen der Register für Temperatur und Luftfeuchte](/assets/2024-04-24/030.png)

Die Einschränkung: Die Vorschau sitzt in einer Datenquelle, bevor der erste Wert sichtbar ist, muss also eine Datenquelle mit Verbindung existieren, und der Designer arbeitet nur mit Modbus TCP, RS485-Geräte brauchen also ein Gateway. Für einen schnellen Scan eines völlig unbekannten Geräts ist ein eigenständiger Client wie Modbus Poll oder QModMaster schneller. Sind die Adressen bekannt, hat der Designer den Vorteil, dass die Werte schon in der Anwendung sind. Alle Schritte vom Handbuch bis zum richtig skalierten Wert stehen in [Modbus auslesen Schritt für Schritt mit Peakboard](/de/modbus/modbus-auslesen/).

## Weitere Artikel zu Modbus

Das Protokoll hinter diesen Tools erklärt [Modbus TCP erklärt mit Praxisbeispiel in Peakboard](/de/modbus/modbus-tcp/). Alle Artikel zu Modbus sammelt unsere Seite zu [Modbus](/de/modbus/), und die Modbus-Datenquelle selbst beschreibt die [Modbus-Seite von Peakboard](https://www.peakboard.com/datenanbindung/modbus).
