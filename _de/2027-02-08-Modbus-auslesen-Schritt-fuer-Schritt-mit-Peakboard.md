---
title: "Modbus auslesen Schritt für Schritt mit Peakboard"
description: "Modbus auslesen in neun Schritten: Registerbelegung finden, Adresse umrechnen, Datenquelle in Peakboard einrichten, Werte skalieren und falsche Werte erkennen."
date: 2023-03-01 00:00:00 +0000
en_url: /modbus/read-modbus-registers/
tags: modbus
read_more_links:
  - name: Modbus TCP erklärt
    url: /de/modbus/modbus-tcp/
  - name: Modbus RTU erklärt
    url: /de/modbus/modbus-rtu/
  - name: Artikel rund um Modbus
    url: /de/modbus/
faq:
  - q: Wie kann ich Modbus auslesen?
    a: "Zum Auslesen braucht es einen Modbus-Client, der eine Anfrage mit Unit ID, Function Code, Startadresse und Anzahl an das Gerät schickt. In Peakboard ist das die Modbus-Datenquelle: IP-Adresse, Port 502 und Unit ID eintragen, den Function Code für die Datentabelle wählen, etwa 0x03 für Holding Register, und die nullbasierte Startadresse aus dem Gerätehandbuch angeben. Die Vorschau zeigt die Rohwerte sofort."
  - q: Was brauche ich, um Modbus-Daten auszulesen?
    a: "Es braucht die IP-Adresse des Geräts oder des Gateways, den Port, meist 502, die Unit ID und die Registerbelegung aus dem Handbuch des Geräts, also welcher Wert in welcher Tabelle, an welcher Adresse und in welcher Einheit steht. Für Geräte mit RS485 kommt ein Gateway von Modbus RTU auf Modbus TCP dazu."
  - q: Warum liefert Modbus falsche Werte?
    a: "Die häufigsten Ursachen sind eine um eins verschobene Adresse, weil das Handbuch ab 1 oder in der Notation 40001 zählt, während das Protokoll bei 0 beginnt, die falsche Datentabelle, ein fehlender Skalierungsfaktor wie 0,1, ein vorzeichenbehafteter Wert, der als vorzeichenlos gelesen wird, und 32-Bit-Werte, deren zwei Register in der falschen Reihenfolge zusammengesetzt werden."
permalink: /de/modbus/modbus-auslesen/
---
Um Modbus auszulesen, schickt ein Client eine Anfrage mit Unit ID, Function Code, Startadresse und Anzahl an das Gerät und erhält die Rohwerte der Register zurück; in Peakboard erledigt das die Modbus-Datenquelle, und die eigentliche Arbeit besteht darin, aus dem Gerätehandbuch die richtige Datentabelle, die nullbasierte Adresse und den Skalierungsfaktor zu bestimmen.

**Kurz gefasst**

- Jedes Gerät hat seine eigene Registerbelegung, deshalb beginnt Modbus auslesen immer mit dem Handbuch des Geräts.
- Die Datentabelle bestimmt den Function Code: 01 für Coils, 02 für Discrete Inputs, 03 für Holding Register und 04 für Input Register.
- Handbücher nennen Adressen oft ab 1 oder in der Notation 40001, Peakboard erwartet die nullbasierte Protokolladresse.
- Rohwerte brauchen oft einen Faktor wie 0,1, und Werte über 16 Bit belegen zwei aufeinanderfolgende Register.

## Modbus auslesen in neun Schritten

1. **Verbindungsdaten klären.** Wir notieren die IP-Adresse des Geräts, den Port, fast immer `502`, und die Unit ID. Bei Geräten mit RS485 ist die IP-Adresse die des Gateways, und die Unit ID ist die Busadresse des Geräts. Wie ein solcher Aufbau aussieht, zeigt unser Artikel zu [Modbus RTU](/de/modbus/modbus-rtu/).
2. **Die Registerbelegung im Handbuch finden.** Das Handbuch des Geräts listet jeden Wert mit Datentabelle, Adresse, Datentyp und Einheit. Ohne diese Liste geht es nicht, denn Modbus selbst legt nicht fest, was in welchem Register steht.
3. **Die Datentabelle und den Function Code bestimmen.** Messwerte stehen meist in Input Registern oder Holding Registern, digitale Zustände in Coils oder Discrete Inputs. Die Tabelle legt den Function Code fest:

   | Datentabelle | Function Code zum Lesen | Notation im Handbuch |
   |---|---|---|
   | Coils | 01 | 00001 bis 09999 |
   | Discrete Inputs | 02 | 10001 bis 19999 |
   | Input Register | 04 | 30001 bis 39999 |
   | Holding Register | 03 | 40001 bis 49999 |

4. **Die Adresse umrechnen.** Peakboard erwartet die nullbasierte Protokolladresse. Steht im Handbuch `40001`, ist das Holding Register `0`, aus `30010` wird Input Register `9`. Zählt das Handbuch ohne Präfix ab 1, ziehen wir 1 ab. Gibt es die Adresse dagegen schon als Hex- oder Protokolladresse an, etwa `0x0001`, übernehmen wir sie unverändert.
5. **Die Modbus-Datenquelle anlegen.** Im Peakboard Designer legen wir eine Modbus-Datenquelle an und tragen **Server (Slave)**, **Port** und **Unit ID** ein. Unter **Specify details** wählen wir den **Function code**, die **Start address** und die **Number of datapoints**.
6. **Die Vorschau prüfen.** Die Vorschau rechts lädt die Werte sofort, ohne dass ein Control auf dem Screen liegen muss. Sie zeigt eine Spalte, benannt nach der Startadresse, etwa `Data_From_1`, mit einer Zeile pro Datenpunkt. Passen die Rohwerte grob zu dem, was das Gerät gerade misst, stimmen Adresse und Tabelle.

   ![Peakboard-Modbus-Datenquelle mit Function Code 0x04, Startadresse 1 und zwei Datenpunkten, Rohwerte 219 und 386](/assets/2024-04-24/030.png)

7. **Das Neuladeintervall festlegen.** Standardmäßig lädt die Datenquelle alle 90 Sekunden neu. Für Zählerstände reicht das, für Live-Zustände von Ein- und Ausgängen stellen wir eine Sekunde ein.

   ![Peakboard-Modbus-Datenquelle liest 16 Coils eines Relaismoduls ab Adresse 0 mit einem Neuladeintervall von einer Sekunde](/assets/2026-10-05/peakboard-modbus-data-source-coils-slm-rly-16.png)

8. **Die Werte skalieren.** Viele Geräte liefern Ganzzahlen mit einem festen Faktor, etwa die Temperatur in Zehntelgrad. Statt eines Skripts nutzen wir das Zahlenformat des Controls mit einem Multiplikator wie `0.1`, der Zahl der Nachkommastellen und der Einheit als Suffix. Liefert das Gerät negative Werte, setzen wir in der Datenquelle das Häkchen **Signed**.

   ![Peakboard-Zahlenformat mit Multiplikator 0.1, einer Nachkommastelle und Suffix °C, zeigt den Rohwert 219 als 21,9 °C](/assets/2024-04-24/040.png)

9. **Werte über 16 Bit zusammensetzen.** Ein Register hat 16 Bit. Größere Werte wie 32-Bit-Zählerstände oder Gleitkommazahlen belegen zwei aufeinanderfolgende Register. Wir lesen beide mit **Number of datapoints** `2` und setzen sie in der Reihenfolge zusammen, die das Handbuch angibt, denn manche Geräte senden das höherwertige Wort zuerst, andere das niederwertige.

## Warum Modbus falsche Werte liefert

Ein falscher Wert ist bei Modbus häufiger als eine Fehlermeldung. Die typischen Ursachen:

| Symptom | Ursache | Lösung |
|---|---|---|
| Wert gehört zum Nachbarregister | Adresse um eins verschoben | Handbuch prüfen, ob ab 0 oder ab 1 gezählt wird |
| Wert ist zehn- oder hundertmal zu groß | Skalierungsfaktor fehlt | Multiplikator im Zahlenformat setzen |
| Kleine negative Werte erscheinen als Zahlen um 65.000 | Vorzeichen fehlt | **Signed** in der Datenquelle aktivieren |
| 32-Bit-Wert ist unsinnig groß | Wortreihenfolge vertauscht | Die beiden Register in der anderen Reihenfolge zusammensetzen |
| Immer nur Nullen | Adresse ohne Hardware dahinter oder falsche Unit ID am Gateway | Adresse mit einer echten Änderung am Gerät prüfen |

Antwortet das Gerät gar nicht oder mit einem Ausnahmecode, hilft der Code bei der Suche:

| Ausnahmecode | Bedeutung | Typische Ursache |
|---|---|---|
| `0x01` | Illegal Function | Das Gerät unterstützt diesen Function Code nicht |
| `0x02` | Illegal Data Address | Die Adresse existiert in dieser Tabelle nicht |
| `0x03` | Illegal Data Value | Die Anzahl der Datenpunkte ist zu groß |
| `0x0B` | Gateway Target Device Failed to Respond | Das Gerät hinter dem Gateway antwortet nicht, oft falsche Unit ID oder serielle Einstellungen |

Ein Beispiel aus der Praxis, wie unterschiedlich `0x02` und `0x07` zu lesen sind und wie stille Nullen entstehen, zeigt unser Artikel zum [Synergy Logic SLM-MX](/de/hardware/io-module/synergy-logic-slm-mx/).

## Werte nutzen und zurückschreiben

Die Werte der Datenquelle stehen wie jede andere Tabelle für Texte, Kacheln, Diagramme und bedingte Formatierung zur Verfügung. Schreiben ist in der Datenquelle nicht vorgesehen: Coils und Holding Register schreiben wir aus einem Skript über die geteilte Verbindung, etwa mit `writesinglecoil` oder `writesingleregister`.

## Weitere Artikel zu Modbus

Wie Modbus TCP aufgebaut ist und was es mit Port 502 und der Unit ID auf sich hat, erklärt [Modbus TCP erklärt mit Praxisbeispiel in Peakboard](/de/modbus/modbus-tcp/). Den Weg über RS485 und ein Gateway zeigt [Modbus RTU erklärt am Beispiel eines Sensors](/de/modbus/modbus-rtu/). Register, Function Codes und die Grundlagen des Protokolls sammelt unsere Seite zu [Modbus](/de/modbus/), und die Modbus-Datenquelle selbst beschreibt die [Modbus-Seite von Peakboard](https://www.peakboard.com/datenanbindung/modbus).
