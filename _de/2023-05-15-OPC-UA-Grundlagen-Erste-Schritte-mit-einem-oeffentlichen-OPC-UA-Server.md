---
title: "OPC-UA-Testserver kostenlos mit Peakboard nutzen"
description: "Öffentliche OPC-UA-Testserver und kostenlose Simulatoren mit ihren Adressen und Schritt für Schritt die Verbindung zum Demo-Server opcuaserver.com in Peakboard."
date: 2023-05-15 12:00:00 +0200
en_url: /opc-ua/public-opc-ua-server/
tags: opcua
image: /assets/2023-05-15/title.png
read_more_links:
  - name: OPC-UA-Methoden aus Peakboard aufrufen
    url: /de/opc-ua/opc-ua-methoden/
  - name: Komplexe OPC-UA-Datentypen
    url: /de/opc-ua/opc-ua-datentypen/
  - name: Artikel rund um OPC UA
    url: /de/opc-ua/
downloads:
  - name: AirConditionMointoring.pbmx
    url: /assets/2023-05-15/AirConditionMointoring.pbmx
faq:
  - q: Wie finde ich OPC-UA-Server?
    a: "Im Werk läuft der OPC-UA-Server meist auf der SPS, einem Edge-Gateway oder der Maschine selbst, und seine Adresse steht in der Maschinendokumentation oder im SPS-Projekt. Viele Netzwerke betreiben außerdem einen Local Discovery Server auf Port 4840, der die ihm bekannten Server auflistet. Für Tests sammelt die Website opcuaserver.com öffentliche Demo-Server, und ein Simulator wie der Prosys OPC UA Simulation Server läuft lokal."
  - q: Gibt es einen kostenlosen OPC-UA-Testserver?
    a: "Ja. Mehrere OPC-UA-Demo-Server sind ohne Registrierung öffentlich zugänglich, zum Beispiel opc.tcp://opcuaserver.com:48010 mit simulierten Klimaanlagen und Öfen. Kostenlose Simulatoren wie der Prosys OPC UA Simulation Server oder Microsoft OPC PLC betreiben einen Testserver auf dem eigenen PC."
  - q: Welche Adresse hat ein öffentlicher OPC-UA-Testserver?
    a: "Ein viel genutzter öffentlicher Testserver ist opc.tcp://opcuaserver.com:48010. Weitere öffentliche Demo-Server sind opc.tcp://milo.digitalpetri.com:62541/milo aus dem Projekt Eclipse Milo und opc.tcp://opcuademo.sterfive.com:26543 aus dem Projekt node-opcua. Alle nehmen anonyme Verbindungen mit dem Sicherheitsmodus None an."
redirect_from:
  - /de/OPC-UA-Grundlagen-Erste-Schritte-mit-einem-oeffentlichen-OPC-UA-Server.html
permalink: /de/opc-ua/opc-ua-testserver/
---
Ein öffentlicher OPC-UA-Testserver ist ein Demo-Server im Internet, mit dem sich jeder ohne Hardware und ohne Registrierung verbinden kann, zum Beispiel `opc.tcp://opcuaserver.com:48010`, und er ist der schnellste Weg, OPC UA in Peakboard auszuprobieren: Eine neue OPC-UA-Datenquelle, die Server-URL, der Endpunkt None und eine anonyme Anmeldung genügen, um Live-Werte zu lesen.

**Kurz gefasst**

- Öffentliche OPC-UA-Server wie `opc.tcp://opcuaserver.com:48010` nehmen anonyme Verbindungen an und simulieren Maschinen mit wechselnden Werten.
- Kostenlose Simulatoren wie der Prosys OPC UA Simulation Server oder Microsoft OPC PLC betreiben denselben Typ Testserver lokal, unabhängig vom Internet.
- In Peakboard braucht die Verbindung die Server-URL, einen Endpunkt, eine Authentifizierungsart und ein Client-Zertifikat, das der Designer selbst erstellt.
- Öffentliche Server sind nur für Tests gedacht, weil jeder sie lesen kann und die Betreiber sie jederzeit ändern oder abschalten können.

## Öffentliche OPC-UA-Testserver

Die folgenden Demo-Server haben bei der Überarbeitung dieses Artikels anonyme Verbindungen angenommen. Die Website [opcuaserver.com](http://opcuaserver.com/) führt eine Liste öffentlicher Server.

| Server-URL | Betreiber oder Projekt | Inhalt |
|---|---|---|
| `opc.tcp://opcuaserver.com:48010` | Demo-Server aus der Liste von opcuaserver.com | Gebäudeautomation mit Klimaanlagen und Öfen sowie Demo-Knoten aller Datentypen |
| `opc.tcp://milo.digitalpetri.com:62541/milo` | Eclipse Milo | Demo-Server des Open-Source-Stacks für Java |
| `opc.tcp://opcuademo.sterfive.com:26543` | node-opcua (Sterfive) | Demo-Server des Open-Source-Stacks für Node.js |

Öffentliche Server teilen sich alle, die sich mit ihnen verbinden. Andere Nutzer können Werte ändern, Adresse oder Knotenstruktur können sich ändern, und ein Server kann ohne Ankündigung verschwinden. Für alles, was morgen noch funktionieren muss, ist ein lokaler Simulator die bessere Wahl.

## OPC-UA-Server-Simulatoren

Ein OPC-UA-Simulator betreibt einen Testserver auf dem eigenen PC oder in einem Container. Er braucht keinen Internetzugang, und Knoten und Werte lassen sich so einrichten, dass sie der echten Maschine ähneln:

| Simulator | Lizenz | Plattform | Besonderheiten |
|---|---|---|---|
| [Prosys OPC UA Simulation Server](https://www.prosysopc.com/products/opc-ua-simulation-server/) | Kostenlos | Windows, Linux, macOS | Grafische Oberfläche, eigene Knoten mit simulierten Signalen wie Sinus, Rampe oder Zufallswerten |
| [Microsoft OPC PLC](https://github.com/Azure-Samples/iot-edge-opc-plc) | Open Source (MIT) | Docker-Container, Windows, Linux | Simulierte SPS mit konfigurierbaren Knoten, schnell und langsam wechselnden Werten, Alarmen und Methoden |

Beide Simulatoren zeigen nach dem Start ihre Server-URL an, beim Prosys-Server zum Beispiel `opc.tcp://localhost:53530/OPCUA/SimulationServer`. In Peakboard ersetzt diese URL in den folgenden Schritten die öffentliche Adresse, alles andere bleibt gleich.

## Peakboard mit einem öffentlichen OPC-UA-Server verbinden

Im Rest dieses Artikels verbinden wir Peakboard mit `opc.tcp://opcuaserver.com:48010` und bauen ein kleines Dashboard für Klimaanlagen. Die fertige PBMX-Datei steht am Ende des Artikels zum Download bereit.

### Die OPC-UA-Datenquelle anlegen

Im Peakboard Designer legen wir eine neue OPC-UA-Datenquelle an.

![Explorer im Peakboard Designer mit geöffnetem Menü Datenquelle hinzufügen und markierter OPC-UA-Datenquelle in der Liste](/assets/2023-05-15/010.png)

Wir geben einen Namen und die Server-URL `opc.tcp://opcuaserver.com:48010` ein und klicken auf den Aktualisieren-Button neben dem Endpunkt, um die Endpunkte des Servers abzurufen. Es gibt mehrere Endpunkte, weil der Server verschiedene Sicherheitsstufen anbietet: mit oder ohne Authentifizierung und mit unterschiedlich starker Verschlüsselung. Für einen ersten Test nehmen wir die einfachste Variante, den Sicherheitsmodus `None`, und belassen die Authentifizierung auf `Anonymous`.

![Peakboard-Verbindung für OPC UA mit der Server-URL von opcuaserver.com, dem Endpunkt None und anonymer Anmeldung](/assets/2023-05-15/020.png)

### Ein Client-Zertifikat erstellen

Jeder OPC-UA-Client weist sich mit einem Zertifikat aus. Ist noch keines vorhanden, erstellt der Designer eines: Wir klicken auf **Load client certificate**, dann auf **Create**, füllen die grundlegenden Angaben wie den Common Name aus und klicken noch einmal auf **Create**.

![Peakboard-Dialog für ein neues OPC-UA-Client-Zertifikat mit Common Name, Organisation, Gültigkeit und Schlüssellänge](/assets/2023-05-15/030.png)

### Knoten durchsuchen und abonnieren

Mit dem Button **Connect** prüfen wir die Verbindung. Anschließend klicken wir auf **Manage subscriptions**. Wenn alles funktioniert, erscheint die Hierarchie der Knoten. Jeder OPC-UA-Server ordnet seine Datenpunkte in einer solchen Hierarchie, und dieser Demo-Server bietet alle möglichen Demodaten mit unterschiedlichen Datentypen zum Experimentieren.

Unter `BuildingAutomation` gibt es mehrere `AirConditioner_X`-Knoten. Jeder steht für eine Klimaanlage mit einigen Variablen: `State` gibt an, ob sie ein- oder ausgeschaltet ist, `Temperature` ist die aktuelle Temperatur, und `TemperatureSetPoint` ist die Solltemperatur. Die letzte Variable, die wir brauchen, ist `PowerConsumption`: Ist sie größer als null, kühlt die Klimaanlage tatsächlich. Wir wählen diese vier Knoten aus und kehren zum Hauptdialog zurück.

![Peakboard-Knotenbrowser des öffentlichen OPC-UA-Servers mit Status, Temperatur, Sollwert und Verbrauch von AirConditioner_1](/assets/2023-05-15/040.png)

### Die Live-Werte beobachten

Jetzt holen wir echte Werte vom Server. Ein Klick auf **Enable listener** startet den Datenfluss. Die aktuelle Temperatur wird alle paar Sekunden aktualisiert, und sobald sie über den Sollwert steigt, geht der Stromverbrauch nach oben, weil die Klimaanlage wieder zu kühlen beginnt.

![Peakboard-Vorschau mit Live-Werten der simulierten Klimaanlage, die alle paar Sekunden vom öffentlichen OPC-UA-Server kommen](/assets/2023-05-15/050.gif)

## Das Dashboard bauen

Mit den Daten zeigt das Dashboard in einigen Kacheln Ist- und Solltemperatur. Es enthält außerdem eine zweite Klimaanlage, nach demselben Muster mit anderen Knoten, und ein Schneeflocken-Icon, das seine Farbe über bedingte Formatierung ändert, ganz ohne Skript. Wie das funktioniert, zeigt unser Artikel zur [bedingten Formatierung](/de/grundlagen/bedingte-formatierung/). Jedes Mal, wenn der Stromverbrauch steigt, leuchtet die Schneeflocke auf.

![Peakboard Designer mit zwei OPC-UA-Datenquellen und dem Screen zur Überwachung der Klimaanlagen mit Kacheln und Icons](/assets/2023-05-15/060.png)

Und so sieht das Dashboard zur Laufzeit aus.

![Peakboard-Dashboard zur Klimaanlagen-Überwachung zur Laufzeit mit Ist- und Solltemperatur zweier Anlagen aus OPC UA](/assets/2023-05-15/title.png)

## Weitere Artikel zu OPC UA

Derselbe Demo-Server bietet auch Methoden, um die Klimaanlagen ein- und auszuschalten, die unser Artikel zu [OPC-UA-Methoden](/de/opc-ua/opc-ua-methoden/) nutzt, und strukturierte Knoten mit Arrays und verschachtelten Objekten behandelt [Komplexe OPC-UA-Datentypen](/de/opc-ua/opc-ua-datentypen/). Was OPC UA ist und welche Artikel es behandeln, sammelt unsere Seite zu [OPC UA](/de/opc-ua/), und die OPC-UA-Datenquelle selbst beschreibt die [OPC-UA-Seite von Peakboard](https://www.peakboard.com/datenanbindung/opc-ua).
