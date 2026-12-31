---
title: "OPC-UA-Clients für Windows im Vergleich, auch kostenlose"
description: "OPC-UA-Clients für Windows im Vergleich: kostenlose Tools wie UaExpert, Prosys OPC UA Browser und Open-Source-Clients und der Knotenbrowser in Peakboard."
date: 2023-03-01 00:00:00 +0000
en_url: /opc-ua/opc-ua-client/
tags: opcua
read_more_links:
  - name: OPC-UA-Testserver kostenlos nutzen
    url: /de/opc-ua/opc-ua-testserver/
  - name: OPC-UA-Methoden aus Peakboard aufrufen
    url: /de/opc-ua/opc-ua-methoden/
  - name: Artikel rund um OPC UA
    url: /de/opc-ua/
faq:
  - q: Was ist ein OPC-UA-Client?
    a: "Ein OPC-UA-Client ist ein Programm, das sich mit einem OPC-UA-Server verbindet, seinen Adressraum durchsucht, Knotenwerte liest und schreibt, Änderungen abonniert und Methoden aufruft. Testwerkzeuge wie UaExpert sind Clients, ebenso SCADA-Systeme, MES-Software und Dashboards wie Peakboard."
  - q: Wie richte ich einen OPC-UA-Client ein?
    a: "Der Client braucht die Server-URL, zum Beispiel opc.tcp://opcuaserver.com:48010. Dann lädt er die Endpunkte des Servers, ein Endpunkt mit Sicherheitsmodus und Sicherheitsrichtlinie wird ausgewählt, und die Anmeldung wird auf anonym, Benutzername und Passwort oder Zertifikat gesetzt. Die meisten Clients erstellen ein eigenes Client-Zertifikat, dem der Server unter Umständen erst vertrauen muss, bevor die Verbindung klappt."
  - q: Welche OPC-UA-Clients gibt es für Windows?
    a: "Verbreitete kostenlose Clients für Windows sind UaExpert von Unified Automation und der Prosys OPC UA Browser. Dazu kommen Open-Source-Clients wie der Referenz-Client des UA-.NET-Standard-Stacks der OPC Foundation, opcua-client-gui und opcua-commander. Auch der Peakboard Designer durchsucht Knoten und zeigt Live-Werte direkt in der OPC-UA-Datenquelle."
permalink: /de/opc-ua/opc-ua-client/
---
Ein OPC-UA-Client ist ein Programm, das sich mit einem OPC-UA-Server verbindet, um dessen Knoten zu durchsuchen, Werte zu lesen und zu schreiben, Änderungen zu abonnieren und Methoden aufzurufen, und für Windows gibt es mehrere kostenlose Clients zum Testen, etwa UaExpert, den Prosys OPC UA Browser und Open-Source-Tools, während der Peakboard Designer einen eigenen Knotenbrowser mit Live-Vorschau mitbringt.

**Kurz gefasst**

- Ein Test-Client ist der schnellste Weg, um zu prüfen, ob ein OPC-UA-Server erreichbar ist und welche Knoten er anbietet.
- UaExpert und der Prosys OPC UA Browser sind kostenlose grafische Clients für Windows, daneben gibt es Open-Source-Clients wie opcua-client-gui und opcua-commander.
- Jeder Client braucht dieselben Angaben: die Server-URL, einen Endpunkt mit Sicherheitsmodus, eine Anmeldung und ein Client-Zertifikat.
- Der Peakboard Designer durchsucht Knoten und zeigt Live-Werte direkt in der OPC-UA-Datenquelle, dafür muss aber zuerst eine Datenquelle mit funktionierender Verbindung angelegt sein.

## Was ist ein OPC-UA-Client?

OPC UA folgt einem Client-Server-Modell. Der Server läuft auf der SPS, einem Edge-Gateway oder der Maschine und bietet seine Daten als Hierarchie von Knoten an, seinen Adressraum. Der Client verbindet sich mit dem Server und nutzt ihn: Er **durchsucht** den Adressraum, **liest** und **schreibt** Knotenwerte, **abonniert** Knoten, damit der Server jede Änderung meldet, und **ruft Methoden auf**, also die Funktionen, die ein Server anbietet.

Test-Clients sind dazu da, in einen Server hineinzuschauen, ohne vorher eine Anwendung zu bauen: Welche Knoten gibt es, welche Datentypen haben sie, wie oft ändern sich die Werte, funktioniert die Anmeldung. Ist das geklärt, verbindet sich der eigentliche Client, etwa ein SCADA-System oder ein Peakboard-Dashboard, mit denselben Knoten.

## OPC-UA-Clients für Windows im Vergleich

| Client | Lizenz | Plattform | Besonderheiten |
|---|---|---|---|
| UaExpert (Unified Automation) | Kostenlos, Download nach Registrierung | Windows, Linux | Der verbreitetste Test-Client, mit Adressraum-Browser, Data-Access-Ansicht, Methodenaufrufen, Event-Ansicht und Plugins wie einem Performance-Test |
| Prosys OPC UA Browser | Kostenlos | Windows, Linux, macOS | Grafischer Client vom Hersteller des Prosys-Simulationsservers, mit Durchsuchen, Lesen, Schreiben, Abonnements und Methodenaufrufen |
| Referenz-Client des UA .NET Standard (OPC Foundation) | Open Source | Windows (.NET) | Beispiel-Client des offiziellen Stacks der OPC Foundation, vor allem für Entwickler, die auf diesem Stack aufbauen |
| opcua-client-gui (FreeOpcUa) | Open Source | Windows, Linux, macOS (Python) | Kleiner grafischer Client zum Durchsuchen, Abonnieren und Aufrufen von Methoden |
| opcua-commander (node-opcua) | Open Source | Windows, Linux, macOS (Node.js) | Client für die Konsole, nützlich auf Servern und Gateways ohne Desktop |
| Peakboard Designer | Teil von Peakboard | Windows | Knotenbrowser und Live-Vorschau in der OPC-UA-Datenquelle, direkt mit dem Dashboard verbunden |

Für einen ersten Blick in einen unbekannten Server sind UaExpert oder der Prosys OPC UA Browser die übliche Wahl. Auf einem Rechner ohne Desktop, etwa einem Linux-Gateway, erledigt opcua-commander die Aufgabe im Terminal.

## Einen OPC-UA-Client einrichten

Die Schritte sind in jedem Client gleich:

1. **Server-URL:** die Adresse des Servers, etwa `opc.tcp://opcuaserver.com:48010`. Port 4840 ist der Standardport für OPC UA über TCP, viele Server verwenden aber einen eigenen.
2. **Endpunkt:** Der Client lädt die Endpunkte des Servers. Jeder Endpunkt kombiniert einen Sicherheitsmodus (`None`, `Sign` oder `SignAndEncrypt`) mit einer Sicherheitsrichtlinie wie `Basic256Sha256`.
3. **Anmeldung:** anonym, Benutzername und Passwort oder ein Benutzerzertifikat, je nachdem, was der Server erlaubt.
4. **Client-Zertifikat:** Jeder Client weist sich mit einem Anwendungszertifikat aus. Die meisten Clients erstellen beim ersten Start eines. Bei einem sicheren Endpunkt lehnt der Server die erste Verbindung oft ab, bis ein Administrator das Client-Zertifikat in die Liste der vertrauenswürdigen Zertifikate verschiebt.

Für erste Tests vermeidet ein [öffentlicher OPC-UA-Testserver](/de/opc-ua/opc-ua-testserver/) mit dem Sicherheitsmodus `None` und anonymer Anmeldung alle Fragen rund um Zertifikate.

## Der Peakboard Designer als OPC-UA-Client

Auch Peakboard ist ein OPC-UA-Client, und die OPC-UA-Datenquelle im Designer bietet die Funktionen, die ein Test-Client braucht. Ist die Verbindung eingerichtet, öffnet **Manage subscriptions** einen Knotenbrowser. Ein ausgewählter Knoten zeigt seine Attribute wie Node-ID, Knotenklasse und Datentyp, und die angehakten Knoten werden zu Spalten der Datenquelle.

![Peakboard-Knotenbrowser einer OPC-UA-Datenquelle mit dem Adressraum des Servers, ausgewählten Knoten und den Attributen](/assets/2023-05-15/040.png)

Zurück im Dialog der Datenquelle zeigt **Enable listener** in der Vorschau die eingehenden Werte live, sodass gut zu sehen ist, wie oft sich ein Knoten ändert, ohne ein einziges Control auf den Screen zu setzen.

![Peakboard-Vorschau einer OPC-UA-Datenquelle mit aktivem Listener, die Live-Werte der abonnierten Knoten beim Ändern zeigt](/assets/2023-05-15/050.gif)

Die Einschränkung: Der Browser steckt in einer Datenquelle. Bevor der erste Knoten sichtbar ist, muss eine Datenquelle mit funktionierender Verbindung existieren. Für einen schnellen Blick in einen völlig unbekannten Server ist ein eigenständiger Client wie UaExpert schneller. Sind die Knoten bekannt, hat der Designer den Vorteil, dass die ausgewählten Knoten schon in der Anwendung sind, und Methoden lassen sich mit den Bausteinen aufrufen, die unser Artikel zu [OPC-UA-Methoden](/de/opc-ua/opc-ua-methoden/) zeigt.

## Weitere Artikel zu OPC UA

Öffentliche Server und kostenlose Simulatoren, mit denen sich jeder dieser Clients testen lässt, sammelt [OPC-UA-Testserver kostenlos mit Peakboard nutzen](/de/opc-ua/opc-ua-testserver/). Was OPC UA ist und welche Artikel es behandeln, sammelt unsere Seite zu [OPC UA](/de/opc-ua/), und die OPC-UA-Datenquelle selbst beschreibt die [OPC-UA-Seite von Peakboard](https://www.peakboard.com/datenanbindung/opc-ua).
