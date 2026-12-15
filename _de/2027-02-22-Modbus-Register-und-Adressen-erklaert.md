---
title: "Modbus-Register und Adressen erklärt"
description: "Modbus-Register erklärt: Coils, Discrete Inputs, Input und Holding Register, was die Adresse 40001 bedeutet und wie Werte mehrere Register belegen."
date: 2023-03-01 00:00:00 +0000
en_url: /modbus/modbus-register/
tags: modbus
read_more_links:
  - name: Modbus Function Codes mit Übersichtstabelle
    url: /de/modbus/modbus-function-codes/
  - name: Modbus auslesen Schritt für Schritt
    url: /de/modbus/modbus-auslesen/
  - name: Artikel rund um Modbus
    url: /de/modbus/
faq:
  - q: Welche Modbus-Register gibt es?
    a: "Modbus ordnet die Daten eines Geräts in vier Tabellen: Coils sind einzelne Bits zum Lesen und Schreiben, Discrete Inputs sind einzelne Bits, die nur gelesen werden, Input Register sind 16-Bit-Werte, die nur gelesen werden, und Holding Register sind 16-Bit-Werte zum Lesen und Schreiben. Jede Tabelle hat einen eigenen Adressbereich, der bei 0 beginnt."
  - q: Wie finde ich die Modbus-Adresse eines Geräts?
    a: "Die Geräteadresse, also die Unit ID, wird am Gerät eingestellt, per DIP-Schalter, Konfigurationstool oder Bedienfeld, und ist im Auslieferungszustand oft 1. Die Registeradresse eines Werts steht in der Registerbelegung im Handbuch des Geräts oder im Konfigurationstool des Herstellers. Fehlt jede Dokumentation, lässt sich der Adressbereich mit einem Client abtasten: Antwortet das Gerät mit Ausnahmecode 0x02, gibt es an dieser Adresse kein Register."
  - q: Was bedeutet die Modbus-Adresse 40001?
    a: "40001 ist die klassische Modicon-Notation für das erste Holding Register. Die führende 4 steht für die Tabelle der Holding Register und 0001 für das erste Register, gezählt ab 1. Auf der Leitung hat dieses Register die Protokolladresse 0, in Peakboard und den meisten anderen Clients wird es also mit Function Code 03 und Startadresse 0 gelesen."
permalink: /de/modbus/modbus-register/
---
Modbus-Register sind die nummerierten Speicherzellen, in denen ein Gerät seine Daten anbietet, geordnet in vier Tabellen: Coils und Discrete Inputs enthalten einzelne Bits, Input Register und Holding Register enthalten 16-Bit-Werte, und eine Adresse wie 40001 ist die klassische Schreibweise für das erste Holding Register, das die Protokolladresse 0 hat.

**Kurz gefasst**

- Jedes Modbus-Gerät hat vier Datentabellen: Coils, Discrete Inputs, Input Register und Holding Register.
- Coils und Holding Register lassen sich lesen und schreiben, Discrete Inputs und Input Register nur lesen.
- Handbücher nutzen oft die Modicon-Notation, bei der die erste Ziffer die Tabelle nennt und ab 1 gezählt wird, 40001 ist also Holding Register 0.
- Ein Register fasst 16 Bit; größere Werte wie 32-Bit-Gleitkommazahlen belegen zwei aufeinanderfolgende Register, und die Wortreihenfolge unterscheidet sich je nach Gerät.

## Die vier Modbus-Registertypen

| Registertyp | Größe | Zugriff | Lesen mit | Schreiben mit | Typischer Inhalt |
|---|---|---|---|---|---|
| Coils | 1 Bit | Lesen und schreiben | 01 | 05, 15 | Relais, digitale Ausgänge, Ein- und Ausschaltbefehle |
| Discrete Inputs | 1 Bit | Nur lesen | 02 | | Schalter, Sensoren, digitale Eingänge |
| Input Register | 16 Bit | Nur lesen | 04 | | Messwerte wie Temperatur oder Strom |
| Holding Register | 16 Bit | Lesen und schreiben | 03 | 06, 16 | Sollwerte, Konfiguration und bei vielen Geräten auch Messwerte |

Jede Tabelle hat einen eigenen Adressbereich, theoretisch von 0 bis 65535. Holding Register 0 und Input Register 0 sind deshalb zwei verschiedene Werte. In welcher Tabelle und an welcher Adresse ein Wert liegt, legt der Hersteller fest und nennt es im Handbuch. Die Function Codes erklärt unsere [Übersichtstabelle der Modbus Function Codes](/de/modbus/modbus-function-codes/).

## Coil oder Holding Register?

Eine **Coil** ist ein einzelnes Bit. Sie ist entweder ein oder aus und schaltet typischerweise etwas: ein Relais, eine Lampe, ein Ventil. Ein **Holding Register** enthält eine Zahl zwischen 0 und 65535, oder zwischen -32768 und 32767, wenn es vorzeichenbehaftet gelesen wird. Typischerweise steht darin ein Sollwert, eine Drehzahl, ein Konfigurationswert oder ein Zähler. Beide lassen sich schreiben, aber mit unterschiedlichen Function Codes, und eine Coil kann keine Zahl aufnehmen.

Manche Geräte bilden auch einzelne Bits in Registern ab, zum Beispiel 16 digitale Eingänge gepackt in ein Holding Register. Welches Bit für welchen Kanal steht, sagt das Handbuch.

## Modbus-Adressen: 40001 und die nullbasierte Adresse

Für dasselbe Register sind zwei Schreibweisen im Umlauf, und sie zu verwechseln ist der häufigste Fehler bei Modbus.

**Die Protokolladresse** ist das, was in der Anfrage übertragen wird. Sie beginnt in jeder Tabelle bei 0. Peakboard und die meisten modernen Clients erwarten diese Adresse.

**Die Modicon-Notation** steht in vielen Handbüchern. Die erste Ziffer nennt die Tabelle, und die Registernummer wird ab 1 gezählt:

| Schreibweise im Handbuch | Tabelle | Function Code | Protokolladresse |
|---|---|---|---|
| `00001` | Coils | 01 | 0 |
| `10001` | Discrete Inputs | 02 | 0 |
| `30001` | Input Register | 04 | 0 |
| `30010` | Input Register | 04 | 9 |
| `40001` | Holding Register | 03 | 0 |
| `40100` | Holding Register | 03 | 99 |
| `400001` | Holding Register (sechsstellige Notation) | 03 | 0 |

Die sechsstellige Notation wie `400001` bis `465536` funktioniert genauso und existiert, weil die fünfstellige Form nur 9.999 Register pro Tabelle abdeckt. Manche Handbücher nennen gar kein Präfix, zählen aber trotzdem ab 1, andere geben direkt die Protokolladresse an, oft hexadezimal wie `0x0010`. Im Zweifel zeigt es der erste Testlesevorgang: Gehört der Wert zum Nachbarregister, ist die Adresse um eins verschoben.

## Die Modbus-Adresse eines Geräts finden

„Modbus-Adresse“ kann zwei verschiedene Dinge meinen:

- **Die Geräteadresse**, also die Unit ID, die ein Gerät an einem RS485-Bus oder hinter einem Gateway auswählt. Sie wird am Gerät eingestellt, per DIP-Schalter, Konfigurationstool oder Bedienfeld, und ist im Auslieferungszustand oft 1.
- **Die Registeradresse** eines Werts im Gerät. Sie stammt aus der Registerbelegung im Handbuch oder aus dem Konfigurationstool des Herstellers.

Konfigurationstools zeigen die Registerbelegung oft direkt an. Das Tool des Advantech ADAM-6051 etwa listet Coils und Holding Register mit ihrer ab 1 gezählten Basisadresse, der DO-Status bei Basis `0017` wird also mit Startadresse 16 gelesen:

![Konfigurationstool des Advantech ADAM-6051 mit den Basisadressen der Coils und Holding Register zum Auslesen mit Peakboard](/assets/2026-05-11/advantech-adam-6051-modbus-register-address-configuration.png)

Fehlt jede Dokumentation, kann ein Client die Adressbereiche abtasten. Antwortet ein Gerät für eine Adresse mit Ausnahmecode `0x02`, gibt es dort kein Register.

## Werte über 16 Bit

Ein Register fasst genau 16 Bit. Alles andere wird aus mehreren Registern zusammengesetzt:

| Datentyp | Register | Hinweis |
|---|---|---|
| 16-Bit-Ganzzahl ohne Vorzeichen | 1 | 0 bis 65535 |
| 16-Bit-Ganzzahl mit Vorzeichen | 1 | -32768 bis 32767 |
| 32-Bit-Ganzzahl | 2 | Für Zähler wie Energie in Wh |
| 32-Bit-Gleitkommazahl | 2 | IEEE 754, verbreitet bei Energiezählern |
| 64-Bit-Ganzzahl oder Gleitkommazahl | 4 | Selten |
| Text | 1 pro 2 Zeichen | Gerätenamen, Seriennummern |

Die Reihenfolge der Register ist nicht genormt. Manche Geräte senden das höherwertige Wort zuerst (Big Endian), andere das niederwertige (Word Swap). Wirkt ein 32-Bit-Wert absurd, hilft meist das Vertauschen der beiden Register. Viele Geräte skalieren Ganzzahlen außerdem mit einem festen Faktor, eine Temperatur von `219` bedeutet dann 21,9 °C.

## Register in Peakboard lesen

In der Modbus-Datenquelle von Peakboard wird der Registertyp über den Function Code gewählt, und die **Start address** ist die nullbasierte Protokolladresse. Das Kontrollkästchen **Signed** liest Werte als vorzeichenbehaftete Ganzzahlen.

![Peakboard-Modbus-Datenquelle liest zwei Input Register ab Protokolladresse 1 mit Function Code 0x04 und der Option Signed](/assets/2024-04-24/030.png)

Alle Schritte vom Handbuch bis zum richtig skalierten Wert stehen in [Modbus auslesen Schritt für Schritt mit Peakboard](/de/modbus/modbus-auslesen/).

## Weitere Artikel zu Modbus

Die Function Codes, die diese Tabellen lesen und schreiben, listet [Modbus Function Codes erklärt mit Übersichtstabelle](/de/modbus/modbus-function-codes/). Das Protokoll als Ganzes stellt unsere Seite zu [Modbus](/de/modbus/) vor, und die Modbus-Datenquelle selbst beschreibt die [Modbus-Seite von Peakboard](https://www.peakboard.com/datenanbindung/modbus).
