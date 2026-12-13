---
title: Modbus
heading: Was ist Modbus und wie lässt es sich mit Peakboard nutzen
seo_title: Was ist Modbus und wie lässt es sich mit Peakboard nutzen
description: "Was ist Modbus? Das Protokoll, die Varianten RTU und TCP, Register und Function Codes erklärt, und wie Peakboard Modbus-Geräte liest und beschreibt."
category: modbus
layout: category
hub: true
weight: 1280
icon: fa-sitemap
lang: de
en_url: /modbus/
permalink: /de/modbus/
faq:
  - q: Ist Modbus noch aktuell?
    a: "Ja. Modbus ist offen, lizenzfrei und einfach umzusetzen, deshalb haben Energiezähler, Sensoren, Wechselrichter, Frequenzumrichter, I/O-Module und SPSen es nach wie vor an Bord. Es bringt keine eigene Sicherheit und keine Semantik mit, weshalb neuere Anlagen oft zusätzlich OPC UA oder MQTT nutzen, aber Modbus bleibt der kleinste gemeinsame Nenner in der Fertigung."
  - q: Welche Modbus-Arten gibt es?
    a: "Die beiden verbreiteten Arten sind Modbus RTU und Modbus TCP. Modbus RTU sendet kompakte Binärtelegramme über eine serielle Leitung, meist RS485. Modbus TCP verpackt dieselben Anfragen in TCP/IP-Pakete und läuft über Ethernet auf Port 502. Eine dritte, selten genutzte serielle Variante ist Modbus ASCII, das jedes Byte als lesbare Zeichen kodiert."
  - q: Wie funktioniert Modbus?
    a: "Ein Client fragt, ein Server antwortet. Die Anfrage nennt das Gerät (bei seriellen Bussen über die Unit ID), einen Function Code wie 03 für Holding Register und einen Adressbereich. Der Server liefert die Werte oder eine Bestätigung zurück, oder einen Exception Code, wenn er die Anfrage nicht ausführen kann."
  - q: Was kann man mit Modbus machen?
    a: "Mit Modbus liest man Messwerte und Zustände aus Feldgeräten und schreibt Sollwerte und Schaltbefehle zurück. Typische Beispiele sind Leistung und Energie aus einem Zähler, Temperatur und Feuchte aus einem Sensor oder die Eingänge eines I/O-Moduls, und umgekehrt das Schalten eines Relais oder das Setzen eines Analogausgangs."
---
Modbus ist ein offenes Kommunikationsprotokoll für Industriegeräte, das Modicon (heute Schneider Electric) 1979 veröffentlicht hat: Ein Client fragt einen Server nach den Werten in nummerierten Registern, und der Server antwortet. Es läuft über serielle Leitungen als Modbus RTU und über Ethernet als Modbus TCP, und Peakboard liest und schreibt Modbus-TCP-Geräte direkt, ohne zusätzliche Software dazwischen.

**Kurz gefasst**

- Modbus folgt einem einfachen Frage-Antwort-Muster: Der Client (früher Master) fragt, der Server (früher Slave) antwortet.
- Jedes Modbus-Gerät stellt vier Datentabellen bereit: Coils, Discrete Inputs, Input Register und Holding Register.
- Modbus RTU läuft über RS485, Modbus TCP über Ethernet auf Port 502; ein Gateway übersetzt zwischen beiden.
- Peakboard liest Modbus TCP mit der Modbus-Datenquelle und schreibt Coils und Register aus Lua-Skripten.

## Wie funktioniert Modbus?

Ein Modbus-Austausch beginnt immer beim Client. Der Client, etwa eine SPS, ein Bediengerät oder eine Peakboard Box, sendet eine Anfrage mit dem Gerät, einem Function Code und einem Adressbereich. Der Server, etwa ein Sensor oder ein Energiezähler, führt die Anfrage aus und schickt die Werte oder eine Bestätigung zurück. Ein Server meldet sich nie von selbst; fragt niemand, bleibt er still.

Auf einem seriellen Bus teilen sich mehrere Geräte dieselben zwei Adern. Jede Anfrage trägt deshalb die **Unit ID** (auch Slave-ID) des Zielgeräts, eine Zahl zwischen 1 und 247. Bei Modbus TCP findet die IP-Adresse das Gerät, und die Unit ID zählt nur, wenn ein Gateway die Anfrage an einen seriellen Bus dahinter weitergibt.

Kann ein Gerät eine Anfrage nicht beantworten, liefert es statt Daten einen **Exception Code**. Code `0x02` (unzulässige Datenadresse) heißt zum Beispiel, dass es das Register auf diesem Gerät nicht gibt. Unser Artikel zum [Synergy Logic SLM-MX](/de/I-O-los-gehts-Synergy-Logic-SLM-MX.html) zeigt, wie hilfreich diese Codes sind, wenn ein Gerät tot zu sein scheint.

## Modbus-Register und Adressen

Modbus ordnet alle Daten eines Geräts in vier Tabellen. Jede Tabelle hat ihren eigenen Adressraum, und der Function Code einer Anfrage bestimmt, welche Tabelle gelesen oder geschrieben wird.

| Tabelle | Größe | Zugriff | Typischer Inhalt | Anzeigeadresse |
|---|---|---|---|---|
| Coils | 1 Bit | lesen und schreiben | Relais, digitale Ausgänge | 00001 bis 09999 |
| Discrete Inputs | 1 Bit | nur lesen | Schalter, digitale Eingänge | 10001 bis 19999 |
| Input Register | 16 Bit | nur lesen | Messwerte | 30001 bis 39999 |
| Holding Register | 16 Bit | lesen und schreiben | Sollwerte, Konfiguration, oft auch Messwerte | 40001 bis 49999 |

Die fünfstelligen Zahlen sind die klassische Modicon-Schreibweise, die viele Gerätehandbücher verwenden. Auf der Leitung beginnt jede Tabelle bei Adresse 0. Die Adresse `40001` aus dem Handbuch meint also Holding Register 0, und `30010` meint Input Register 9. Peakboard erwartet diese nullbasierte Protokolladresse, wir ziehen deshalb vor der Eingabe die erste Anzeigeadresse der Tabelle ab, etwa 40001. Werte mit mehr als 16 Bit, etwa 32-Bit-Gleitkommazahlen, belegen zwei aufeinanderfolgende Register, und das Handbuch sagt, in welcher Reihenfolge die beiden Hälften kommen.

## Modbus Function Codes

Der Function Code sagt dem Server, was er tun soll. Eine Handvoll Codes deckt in der Praxis fast alles ab:

| Code | Funktion |
|---|---|
| 01 | Coils lesen |
| 02 | Discrete Inputs lesen |
| 03 | Holding Register lesen |
| 04 | Input Register lesen |
| 05 | Einzelne Coil schreiben |
| 06 | Einzelnes Register schreiben |
| 15 | Mehrere Coils schreiben |
| 16 | Mehrere Register schreiben |

## Modbus RTU, Modbus TCP und RS485

**Modbus RTU** ist die ursprüngliche serielle Variante. Sie sendet kompakte Binärtelegramme über RS485 (manchmal RS232) und prüft sie mit einer CRC. Die meisten einfachen Sensoren und viele Zähler sprechen nur Modbus RTU, und alle Geräte an einem RS485-Bus brauchen dieselbe Baudrate und Parität.

**Modbus TCP** transportiert dieselben Anfragen in TCP/IP-Paketen über ein normales Ethernet-Netzwerk. Der Standardport ist 502. Statt einer CRC verlässt es sich auf TCP, und Geräte werden über ihre IP-Adresse angesprochen.

Peakboard spricht Modbus TCP. Um Modbus-RTU-Geräte zu erreichen, setzen wir ein kleines **Gateway von Modbus RTU auf Modbus TCP** an den RS485-Bus und schließen es an dasselbe Netzwerk an wie die Peakboard Box. In Peakboard tragen wir dann die IP-Adresse des Gateways und die Unit ID des Sensors ein. Ein Gateway bedient alle Geräte an seinem Bus. Unser Artikel [Modbus RTU erklärt am Beispiel eines Sensors](/de/modbus/modbus-rtu/) zeigt genau diesen Aufbau mit einem Temperatur- und Feuchtesensor.

## Wie Peakboard Modbus liest und schreibt

Zum Lesen braucht die **Modbus-Datenquelle** im Peakboard Designer die IP-Adresse des Geräts, die Unit ID, die Datentabelle (Coils, Discrete Inputs, Input Register oder Holding Register), die Startadresse und die Anzahl der Werte. Die Vorschau im Dialog der Datenquelle lädt die Werte sofort, damit lässt sich ein Gerät schnell testen. Formatierungsoptionen wie Multiplikator und Einheit machen aus Rohwerten wie `235` ohne Skript `23,5 °C`.

Zum Schreiben nutzen wir Lua auf der Modbus-Verbindung: `writesinglecoil` schaltet eine Coil, und `writesingleregister` setzt ein Holding Register. Der [Artikel zum SLM-MX](/de/I-O-los-gehts-Synergy-Logic-SLM-MX.html) nutzt beides, um Relais zu schalten und einen Analogausgang über Schaltflächen auf dem Bildschirm zu setzen.

Viele I/O-Module bieten Modbus TCP neben MQTT oder OPC UA an. Unsere [Übersicht über I/O-Geräte](/de/I-O-los-gehts-Per-Anhalter-durch-die-I-O-Geraete.html) vergleicht diese Möglichkeiten, und der Artikel zum [Advantech ADAM-6051](/de/I-O-los-gehts-Advantech-ADAM-6051.html) zeigt Modbus TCP als Alternative zu MQTT am selben Modul.

## Modbus im Vergleich mit OPC UA und MQTT

Modbus transportiert Zahlen in nummerierten Registern, sonst nichts. Welches Register welchen Wert enthält, in welcher Einheit und mit welcher Skalierung, steht nur im Gerätehandbuch. [OPC UA](/de/category/opcua.html) beschreibt Daten mit Namen, Typen und Strukturen und bringt Sicherheit von Haus aus mit, und [MQTT](/de/category/mqtt.html) verteilt Nachrichten über einen Broker an beliebig viele Abonnenten. Für einen einzelnen Zähler oder Sensor ist Modbus oft der schnellste Weg zu den Daten; in größeren Anlagen arbeiten die drei Protokolle häufig nebeneinander.

Mehr zur Modbus-Anbindung in Peakboard steht auf der [Peakboard-Seite zu Modbus](https://www.peakboard.com/datenanbindung/modbus).
