---
title: OPC UA
heading: OPC-UA-Schnittstelle erklärt und mit Peakboard genutzt
seo_title: OPC-UA-Schnittstelle erklärt und mit Peakboard genutzt
description: "Die OPC-UA-Schnittstelle erklärt: Informationsmodell, OPC-UA-Server, Sicherheit und der Vergleich mit MQTT, und wie Peakboard OPC UA liest, schreibt und nutzt."
category: opcua
layout: category
hub: true
weight: 1600
icon: fa-network-wired
lang: de
en_url: /opc-ua/
permalink: /de/opc-ua/
redirect_from:
  - /de/category/opcua.html
faq:
  - q: Was ist der Unterschied zwischen OPC und OPC UA?
    a: "OPC, heute OPC Classic genannt, ist die ältere Normenfamilie mit Standards wie OPC DA von 1996. Sie baut auf Microsoft COM und DCOM auf, läuft deshalb nur unter Windows und lässt sich schwer über Netzwerke und Firewalls hinweg nutzen. OPC UA, erstmals 2008 veröffentlicht, ist plattformunabhängig, läuft auf SPSen, Linux und Embedded-Geräten, bringt Sicherheit mit Zertifikaten und Verschlüsselung mit und beschreibt Daten in einem Informationsmodell statt in einer flachen Liste von Variablen."
  - q: Ist OPC UA sicher?
    a: "Ja, wenn die Sicherheitsfunktionen genutzt werden. Client und Server weisen sich mit Zertifikaten aus, Nachrichten werden signiert oder signiert und verschlüsselt, und Benutzer melden sich mit Name und Passwort oder Zertifikat an. Das Bundesamt für Sicherheit in der Informationstechnik (BSI) hat die Spezifikation untersucht und keine systematischen Sicherheitslücken gefunden. Unsicher wird es, wenn ein Server im Modus None ohne Anmeldung betrieben wird."
  - q: Ist OPC UA kostenlos?
    a: "Für das Protokoll selbst fallen keine Lizenzgebühren an. Die Spezifikationen stehen bei der OPC Foundation zum Download bereit, es gibt Open-Source-Stacks wie open62541, und Werkzeuge wie UaExpert sind kostenlos. Kosten entstehen für kommerzielle SDKs, Gateways oder Software-Server für ältere Steuerungen und für die Zertifizierung von Produkten."
  - q: Was macht ein OPC-UA-Server?
    a: "Ein OPC-UA-Server stellt die Daten und Funktionen einer Maschine als Adressraum aus Knoten bereit, verwaltet die Sitzungen der Clients und prüft, wer was lesen, schreiben oder aufrufen darf. Er meldet geänderte Werte an abonnierte Clients und führt Methoden aus. Viele SPSen haben einen Server eingebaut, ältere Steuerungen bekommen ihn über ein Gateway."
---
OPC UA (Open Platform Communications Unified Architecture) ist eine plattformunabhängige Industrieschnittstelle, bei der ein Server die Daten und Funktionen einer Maschine als Adressraum aus Knoten mit Namen, Datentypen und Einheiten bereitstellt, und Clients diese Knoten über eine gesicherte Verbindung durchsuchen, lesen, abonnieren und aufrufen. Die meisten modernen SPSen, I/O-Module und MES-Systeme bieten eine OPC-UA-Schnittstelle, und Peakboard verbindet sich mit seiner OPC-UA-Datenquelle direkt damit, ohne Gateway oder Zusatzsoftware.

**Kurz gefasst**

- OPC UA beschreibt Daten mit Bedeutung: Jeder Wert ist ein Knoten mit Namen, Datentyp, Einheit und Platz in einer Hierarchie.
- Ein OPC-UA-Server stellt diesen Adressraum bereit, Clients durchsuchen ihn, lesen und schreiben Werte, abonnieren Änderungen und rufen Methoden auf.
- Sicherheit ist eingebaut: Zertifikate, signierte und verschlüsselte Nachrichten und Benutzeranmeldung.
- Peakboard liest und abonniert OPC-UA-Knoten, schreibt Werte, ruft Methoden per Baustein auf und verarbeitet komplexe Datentypen.

## Wie funktioniert die OPC-UA-Schnittstelle?

OPC UA folgt einem Client-Server-Modell. Der **Server** läuft auf der Maschine, in der SPS oder in einem Gateway und bietet seine Daten an. Der **Client**, zum Beispiel ein SCADA-System, ein MES oder eine Peakboard Box, verbindet sich mit einem Endpunkt wie `opc.tcp://192.168.1.10:4840`, wählt einen Sicherheitsmodus und öffnet eine Sitzung.

Innerhalb der Sitzung kann ein Client vier Dinge tun:

| Dienst | Was passiert | Typischer Einsatz |
|---|---|---|
| Browse | die Hierarchie der Knoten durchsuchen | die richtigen Datenpunkte finden |
| Read und Write | den Wert eines Knotens einmal lesen oder setzen | einen Zähler lesen, einen Sollwert setzen |
| Subscribe | der Server meldet Änderungen von sich aus | Live-Dashboards und Alarme |
| Call | eine Methode an einem Objekt ausführen | einen Auftrag starten, einen Alarm quittieren |

Die Subscriptions machen OPC UA effizient: Statt einen Wert immer wieder abzufragen, teilt der Client dem Server mit, welche Knoten er beobachtet, und der Server schickt nur Änderungen.

## Informationsmodell und Knoten

Das Herz von OPC UA ist das **Informationsmodell**. Alles auf einem Server ist ein Knoten: Objekte fassen zusammengehörige Knoten zusammen (zum Beispiel eine Maschine), Variablen enthalten Werte, und Methoden sind Funktionen an einem Objekt. Jeder Knoten hat eine **Node-ID** wie `ns=3;s=AirConditioner_1.Temperature` aus Namespace-Index und Bezeichner, dazu Attribute wie Anzeigename, Datentyp und aktuellen Wert.

Weil die Knoten ihre eigene Beschreibung mitbringen, versteht ein Client, was `Temperature` bedeutet und in welcher Einheit gemessen wird, ganz ohne Registerliste aus einem Handbuch. Branchenverbände gehen mit **Companion Specifications** noch einen Schritt weiter: Standardmodelle für Maschinentypen wie Spritzgießmaschinen oder Werkzeugmaschinen sorgen dafür, dass dieselben Daten bei jedem Hersteller unter denselben Namen erscheinen.

Werte können einfache Zahlen, Texte und Wahrheitswerte sein oder komplexe Strukturen mit Arrays und verschachtelten Objekten. Wie Peakboard damit umgeht, zeigt [Komplexe OPC-UA-Datentypen](/de/opc-ua/opc-ua-datentypen/). Wie Methoden funktionieren, erklärt [OPC-UA-Methoden](/de/opc-ua/opc-ua-methoden/).

## Was macht ein OPC-UA-Server?

Ein OPC-UA-Server stellt den Adressraum bereit, verwaltet die Sitzungen der Clients und prüft, wer was lesen, schreiben oder aufrufen darf. Viele SPSen, etwa die Siemens S7-1500, haben einen Server eingebaut, der nur eingeschaltet und mit den freigegebenen Variablen gefüllt werden muss. Ältere Steuerungen bekommen einen OPC-UA-Server über ein Gateway oder einen Software-Server auf einem PC, der ihr eigenes Protokoll übersetzt. Auch I/O-Module wie die [ICP DAS U-7500-Serie](/de/I-O-los-gehts-Die-ICP-DAS-U-7500-Serie-mit-OPC-UA-entfesseln.html) und der [IO-Link-Master von Pepperl+Fuchs](/de/I-O-los-gehts-Ganz-verrueckt-nach-dem-Pepperl-Fuchs-IO-Link-Master-ICE2-8IOL-G65L-V1D.html) bringen ihren eigenen Server mit.

Für erste Versuche reicht ein [öffentlicher OPC-UA-Server](/de/OPC-UA-Grundlagen-Erste-Schritte-mit-einem-oeffentlichen-OPC-UA-Server.html): Er simuliert Klimaanlagen mit Temperatur, Sollwert und Stromverbrauch und braucht keinerlei Hardware.

## Sicherheit bei OPC UA

Jeder Client und jeder Server weist sich mit einem X.509-Zertifikat aus, und beide Seiten entscheiden, welchen Zertifikaten sie vertrauen. Der Sicherheitsmodus legt fest, ob Nachrichten nur signiert oder signiert und verschlüsselt werden, und eine Security Policy wie `Basic256Sha256` bestimmt die Algorithmen. Dazu melden sich Benutzer anonym, mit Name und Passwort oder mit einem Benutzerzertifikat an. Das BSI hat die Spezifikation untersucht und keine systematischen Sicherheitslücken gefunden; in der Praxis hängt die Sicherheit einer Anlage davon ab, diese Möglichkeiten auch zu nutzen, statt des bequemen Modus `None`.

## OPC UA im Vergleich mit MQTT und Modbus

[MQTT](/de/mqtt/) transportiert nur Nachrichten über einen Broker und überlässt ihre Bedeutung dem Inhalt. Es ist schlank und verteilt Daten an viele Empfänger gleichzeitig, aber ein Empfänger muss wissen, was in einer Nachricht steht. OPC UA liefert die Bedeutung mit den Daten, bietet Methoden und fein abgestufte Sicherheit und braucht auf beiden Seiten mehr Ressourcen. [Modbus](/de/modbus/) ist das einfachste der drei Protokolle: nummerierte Register ohne Namen oder Einheiten. In der Praxis treffen sich die Protokolle: OPC UA PubSub kann seine Nachrichten über einen MQTT-Broker schicken, und Gateways übersetzen Modbus-Geräte in OPC-UA-Knoten.

## Wie Peakboard OPC UA nutzt

Die **OPC-UA-Datenquelle** in Peakboard verbindet sich mit einem Server-Endpunkt, bietet die verfügbaren Sicherheitsmodi an und erstellt bei Bedarf ein Client-Zertifikat. Im Knoten-Browser wählen wir die Knoten aus, die wir abonnieren; die Attribute zeigen den aktuellen Wert, und **Enable listener** zeigt die eingehenden Werte live. Abonnierte Werte aktualisieren die Controls automatisch.

Bausteine schreiben Werte zurück in Knoten und rufen seit Peakboard 4.2 [OPC-UA-Methoden](/de/opc-ua/opc-ua-methoden/) mit oder ohne Rückgabewert auf. Arrays und verschachtelte Strukturen kommen als JSON an und werden mit Datenflüssen in Tabellen und Einzelwerte zerlegt, wie [Komplexe OPC-UA-Datentypen](/de/opc-ua/opc-ua-datentypen/) zeigt.

## Beispiele aus diesem Blog

- **Erste Schritte:** ein [öffentlicher OPC-UA-Server](/de/OPC-UA-Grundlagen-Erste-Schritte-mit-einem-oeffentlichen-OPC-UA-Server.html) mit simulierten Klimaanlagen und eine Kaffeemaschine, gesteuert über [OPC-UA-Methoden](/de/opc-ua/opc-ua-methoden/).
- **Datentypen:** dynamische Arrays und der verschachtelte Serverstatus in [Komplexe OPC-UA-Datentypen](/de/opc-ua/opc-ua-datentypen/).
- **I/O-Module:** die [ICP DAS U-7500-Serie](/de/I-O-los-gehts-Die-ICP-DAS-U-7500-Serie-mit-OPC-UA-entfesseln.html), der [IO-Link-Master von Pepperl+Fuchs](/de/I-O-los-gehts-Ganz-verrueckt-nach-dem-Pepperl-Fuchs-IO-Link-Master-ICE2-8IOL-G65L-V1D.html), das [Advantech ADAM-6051](/de/I-O-los-gehts-Advantech-ADAM-6051.html) und der [Überblick über I/O-Geräte](/de/I-O-los-gehts-Per-Anhalter-durch-die-I-O-Geraete.html).

Mehr zur OPC-UA-Anbindung in Peakboard steht auf der [OPC-UA-Seite von Peakboard](https://www.peakboard.com/datenanbindung/opc-ua).
