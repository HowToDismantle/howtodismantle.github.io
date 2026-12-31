---
title: "Modbus Function Codes erklärt mit Übersichtstabelle"
description: "Modbus Function Codes in einer Übersichtstabelle: was die Codes 1 bis 43 tun, der Unterschied zwischen Code 3 und 4, Ausnahmecodes und wie Peakboard sie nutzt."
date: 2023-03-01 00:00:00 +0000
en_url: /modbus/modbus-function-codes/
tags: modbus
read_more_links:
  - name: Modbus-Register und Adressen
    url: /de/modbus/modbus-register/
  - name: Modbus auslesen Schritt für Schritt
    url: /de/modbus/modbus-auslesen/
  - name: Artikel rund um Modbus
    url: /de/modbus/
faq:
  - q: Was sind Modbus Function Codes?
    a: "Ein Modbus Function Code ist die Zahl aus einem Byte in jeder Anfrage, die dem Gerät sagt, was es tun soll, zum Beispiel 03 zum Lesen von Holding Registern oder 05 zum Schreiben einer einzelnen Coil. Der Code legt auch fest, welche der vier Datentabellen verwendet wird. In einer Fehlerantwort gibt das Gerät den Function Code plus 0x80 zurück, gefolgt von einem Ausnahmecode."
  - q: Was bedeuten Function Code 3 und 4?
    a: "Function Code 3 liest Holding Register und Function Code 4 liest Input Register. Beide liefern 16-Bit-Werte, aber aus verschiedenen Datentabellen: Holding Register lassen sich auch schreiben und enthalten meist Sollwerte und Konfiguration, Input Register sind nur lesbar und enthalten meist Messwerte. In welcher Tabelle ein Wert liegt, steht im Handbuch des Geräts."
  - q: Wie viele Modbus Function Codes gibt es?
    a: "Die Modbus-Spezifikation definiert 19 öffentliche Function Codes, dazu Unterfunktionen wie Read Device Identification innerhalb von Code 43. Das Code-Byte erlaubt Werte von 1 bis 127, davon sind 65 bis 72 und 100 bis 110 für herstellereigene Codes reserviert. In der Praxis decken acht Codes fast alles ab: 01 bis 06, 15 und 16."
permalink: /de/modbus/modbus-function-codes/
---
Ein Modbus Function Code ist die Zahl in jeder Modbus-Anfrage, die dem Gerät sagt, was es tun soll und welche Datentabelle es verwendet, zum Beispiel 01 zum Lesen von Coils, 03 zum Lesen von Holding Registern, 04 zum Lesen von Input Registern oder 16 zum Schreiben mehrerer Register; die Spezifikation definiert 19 öffentliche Codes, und acht davon decken fast jede echte Anwendung ab.

**Kurz gefasst**

- Der Function Code ist ein Byte in jeder Anfrage und legt sowohl die Aktion (lesen oder schreiben) als auch die Datentabelle fest.
- Acht Codes decken fast alles ab: 01 bis 04 zum Lesen, 05 und 06 zum Schreiben einzelner Werte, 15 und 16 zum Schreiben mehrerer Werte.
- Function Code 3 liest Holding Register und Function Code 4 liest Input Register; welcher passt, hängt von der Registerbelegung des Geräts ab.
- Schlägt eine Anfrage fehl, antwortet das Gerät mit dem Function Code plus 0x80 und einem Ausnahmecode, der das Problem erklärt.

## Was sind Modbus Function Codes?

Jede Modbus-Anfrage besteht aus Unit ID, Function Code und Daten. Der Function Code ist ein einzelnes Byte. Er legt fest, was das Gerät tut: lesen oder schreiben, einen Wert oder mehrere, und in welcher der vier Datentabellen. Eine Anfrage, die zwei Holding Register ab Adresse 0 liest, sieht bei Modbus TCP so aus:

| Teil | Bytes | Bedeutung |
|---|---|---|
| MBAP-Header | `00 01 00 00 00 06 01` | Transaktion 1, Protokoll 0, 6 Bytes folgen, Unit ID 1 |
| Function Code | `03` | Holding Register lesen |
| Startadresse | `00 00` | Register 0 |
| Anzahl | `00 02` | Zwei Register |

Das Gerät antwortet mit demselben Function Code, der Anzahl der Datenbytes und den Werten, zum Beispiel `03 04 00 DB 01 82` für die Werte 219 und 386.

## Übersichtstabelle der Modbus Function Codes

Die folgende Tabelle listet alle öffentlichen Function Codes der Modbus-Spezifikation.

| Code (dez) | Code (hex) | Name | Datentabelle | Hinweis |
|---|---|---|---|---|
| 1 | `0x01` | Read Coils | Coils | Bis zu 2.000 Bits pro Anfrage |
| 2 | `0x02` | Read Discrete Inputs | Discrete Inputs | Bis zu 2.000 Bits pro Anfrage |
| 3 | `0x03` | Read Holding Registers | Holding Register | Bis zu 125 Register pro Anfrage |
| 4 | `0x04` | Read Input Registers | Input Register | Bis zu 125 Register pro Anfrage |
| 5 | `0x05` | Write Single Coil | Coils | `FF 00` schaltet ein, `00 00` schaltet aus |
| 6 | `0x06` | Write Single Register | Holding Register | Ein 16-Bit-Wert |
| 7 | `0x07` | Read Exception Status | Gerät | Nur seriell |
| 8 | `0x08` | Diagnostics | Gerät | Nur seriell, mit Unterfunktionen |
| 11 | `0x0B` | Get Comm Event Counter | Gerät | Nur seriell |
| 12 | `0x0C` | Get Comm Event Log | Gerät | Nur seriell |
| 15 | `0x0F` | Write Multiple Coils | Coils | Bis zu 1.968 Bits pro Anfrage |
| 16 | `0x10` | Write Multiple Registers | Holding Register | Bis zu 123 Register pro Anfrage |
| 17 | `0x11` | Report Server ID | Gerät | Nur seriell |
| 20 | `0x14` | Read File Record | Dateisätze | Selten genutzt |
| 21 | `0x15` | Write File Record | Dateisätze | Selten genutzt |
| 22 | `0x16` | Mask Write Register | Holding Register | Ändert einzelne Bits über eine UND- und eine ODER-Maske |
| 23 | `0x17` | Read/Write Multiple Registers | Holding Register | Schreibt und liest in einer Anfrage |
| 24 | `0x18` | Read FIFO Queue | Holding Register | Selten genutzt |
| 43 | `0x2B` | Encapsulated Interface Transport | Gerät | Unterfunktion 14 (`0x0E`) liest die Geräteidentifikation wie Hersteller und Produktcode |

Nicht jedes Gerät unterstützt jeden Code. Ein einfacher Sensor kennt oft nur 03 oder 04, und ein I/O-Modul unterstützt typischerweise 01, 02, 05 und 15. Welche Codes ein Gerät kennt, steht in seinem Handbuch.

## Die acht Function Codes aus der Praxis

| Aufgabe | Coils | Discrete Inputs | Input Register | Holding Register |
|---|---|---|---|---|
| Lesen | 01 | 02 | 04 | 03 |
| Einen Wert schreiben | 05 | | | 06 |
| Mehrere Werte schreiben | 15 | | | 16 |

Discrete Inputs und Input Register lassen sich nur lesen. Schreiben ist nur bei Coils und Holding Registern möglich.

## Function Code 3 und 4: Holding oder Input Register?

Function Code 3 und 4 lesen beide 16-Bit-Register, aber aus verschiedenen Tabellen. **Function Code 3** liest Holding Register, die sich auch schreiben lassen und meist Sollwerte, Konfiguration und bei vielen Geräten auch Messwerte enthalten. **Function Code 4** liest Input Register, die nur lesbar sind und Messwerte enthalten.

Welcher Code richtig ist, hängt allein vom Gerät ab. Viele Energiezähler legen alle Werte in Holding Register, viele Sensoren nutzen Input Register. Nennt das Handbuch Adressen wie `40001`, ist der Wert ein Holding Register und braucht Code 3, Adressen wie `30001` bedeuten Input Register und Code 4. Mit dem falschen Code antwortet das Gerät meist mit Ausnahmecode `0x02` oder liefert unpassende Werte.

## Fehlerantworten und Ausnahmecodes

Kann ein Gerät eine Anfrage nicht ausführen, gibt es den Function Code mit gesetztem höchstem Bit zurück, aus `0x03` wird also `0x83`, gefolgt von einem Ausnahmecode:

| Ausnahmecode | Name | Bedeutung |
|---|---|---|
| `0x01` | Illegal Function | Das Gerät unterstützt diesen Function Code nicht |
| `0x02` | Illegal Data Address | Die Adresse oder der Adressbereich existiert nicht |
| `0x03` | Illegal Data Value | Ein Wert in der Anfrage ist nicht erlaubt, etwa eine zu große Anzahl |
| `0x04` | Server Device Failure | Im Gerät ist bei der Verarbeitung ein Fehler aufgetreten |
| `0x05` | Acknowledge | Die Anfrage wurde angenommen, dauert aber länger |
| `0x06` | Server Device Busy | Das Gerät ist beschäftigt, die Anfrage sollte später wiederholt werden |
| `0x08` | Memory Parity Error | Fehler beim Lesen eines Dateisatzes |
| `0x0A` | Gateway Path Unavailable | Das Gateway hat keinen Weg zum Zielgerät |
| `0x0B` | Gateway Target Device Failed to Respond | Das Gerät hinter dem Gateway hat nicht geantwortet |

Manche Geräte liefern auch `0x07`, das ältere Versionen der Spezifikation Negative Acknowledge nannten. Unser Artikel zum [Synergy Logic SLM-MX](/de/hardware/io-module/synergy-logic-slm-mx/) zeigt, wie `0x02` und `0x07` auf völlig unterschiedliche Probleme hinweisen.

## Function Codes in Peakboard

Die Modbus-Datenquelle von Peakboard liest mit den vier Lese-Codes: Im Feld **Function code** wählen wir `Read coils (0x01)`, `Read discrete inputs (0x02)`, `Read holding registers (0x03)` oder `Read input registers (0x04)`.

![Peakboard-Modbus-Datenquelle mit dem gewählten Function Code Read input registers 0x04 für Temperatur und Luftfeuchte](/assets/2024-04-24/030.png)

Geschrieben wird per Skript über die geteilte Verbindung: `writesinglecoil` entspricht Function Code 05 und `writesingleregister` Function Code 06. Alle Schritte vom Handbuch bis zum richtigen Wert stehen in [Modbus auslesen Schritt für Schritt mit Peakboard](/de/modbus/modbus-auslesen/).

## Weitere Artikel zu Modbus

Was die vier Datentabellen sind und wie sich Adressen wie 40001 umrechnen lassen, erklärt [Modbus-Register und Adressen erklärt](/de/modbus/modbus-register/). Das Protokoll als Ganzes stellt unsere Seite zu [Modbus](/de/modbus/) vor, und die Modbus-Datenquelle selbst beschreibt die [Modbus-Seite von Peakboard](https://www.peakboard.com/datenanbindung/modbus).
