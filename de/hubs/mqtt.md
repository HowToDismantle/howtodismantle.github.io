---
title: MQTT
heading: Was ist MQTT und wie lässt es sich mit Peakboard nutzen
seo_title: Was ist MQTT und wie lässt es sich mit Peakboard nutzen
description: "Was ist MQTT? Das Publish-Subscribe-Protokoll, Broker, Topics und QoS für die Fertigung erklärt, und wie Peakboard MQTT-Nachrichten empfängt und sendet."
category: mqtt
layout: category
hub: true
weight: 1300
icon: fa-broadcast-tower
lang: de
en_url: /mqtt/
permalink: /de/mqtt/
redirect_from:
  - /de/category/mqtt.html
faq:
  - q: Was kann man mit MQTT machen?
    a: "Mit MQTT verteilen Geräte und Programme Nachrichten über einen zentralen Broker. In der Fertigung melden Sensoren Messwerte, I/O-Module ihre Eingänge, Scanner ihre Barcodes und Gateways die Daten von Maschinen, und Dashboards, Datenbanken oder Workflows abonnieren genau die Werte, die sie brauchen. Umgekehrt lassen sich Befehle und Rückmeldungen an Geräte schicken."
  - q: Was benötigt man für MQTT?
    a: "Einen MQTT-Broker, mindestens zwei Clients und eine Netzwerkverbindung dazwischen. Als Broker eignen sich zum Beispiel Eclipse Mosquitto, HiveMQ oder EMQX, für erste Versuche auch ein öffentlicher Test-Broker. Clients sind Sensoren, Gateways, Programme oder eine Peakboard-Anwendung mit MQTT-Datenquelle. Eine Peakboard Box kann den Broker auch selbst betreiben."
  - q: Ist MQTT kostenlos?
    a: "Ja. MQTT ist ein offener, lizenzfreier Standard der OASIS und als ISO/IEC 20922 veröffentlicht. Verbreitete Broker wie Eclipse Mosquitto gibt es als freie Open-Source-Software. Kosten entstehen nur für kommerzielle Broker-Editionen, Support oder Cloud-Dienste."
  - q: Ist MQTT TCP oder UDP?
    a: "MQTT läuft über TCP, standardmäßig auf Port 1883 und verschlüsselt mit TLS auf Port 8883. Über WebSockets lässt es sich auch im Browser nutzen. Für sehr einfache Sensornetze mit UDP gibt es die eigene Variante MQTT-SN."
  - q: Welche Nachteile hat das MQTT-Protokoll?
    a: "Alle Clients hängen vom Broker ab, er muss also zuverlässig laufen. MQTT legt nicht fest, was in einer Nachricht steht, deshalb sendet jedes Gerät sein eigenes JSON- oder Binärformat. Sicherheit ist nicht voreingestellt: TLS, Benutzer und Zugriffsregeln müssen am Broker eingerichtet werden. Ein Frage-Antwort-Muster gibt es erst ab MQTT 5.0."
---
MQTT ist ein schlankes Publish-Subscribe-Protokoll, bei dem Geräte ihre Nachrichten unter einem Topic an einen zentralen Broker schicken, und der Broker jede Nachricht an alle Clients weiterleitet, die dieses Topic abonniert haben, sodass Sender und Empfänger nie direkt miteinander verbunden sind. In der Fertigung veröffentlichen Sensoren, I/O-Module, Scanner und Gateways ihre Werte per MQTT, und Peakboard abonniert diese Topics mit seiner MQTT-Datenquelle und schickt Nachrichten an den Broker zurück.

**Kurz gefasst**

- MQTT entkoppelt Sender und Empfänger: Jeder Client spricht nur mit dem Broker.
- Topics wie `werk1/linie2/presse/temperatur` ordnen die Nachrichten in einer Hierarchie, Wildcards abonnieren viele Topics auf einmal.
- MQTT läuft über TCP auf Port 1883, mit TLS auf Port 8883, und bietet drei QoS-Stufen.
- Peakboard liest MQTT-Topics als Datenquelle, sendet Nachrichten über Bausteine oder Skripte, und eine Peakboard Box kann sogar selbst der Broker sein.

## Wie funktioniert MQTT?

MQTT kennt zwei Rollen: Clients und den Broker. Ein Client, der Daten sendet, **veröffentlicht** (publish) eine Nachricht unter einem Topic. Ein Client, der Daten haben möchte, **abonniert** (subscribe) ein oder mehrere Topics. Der [MQTT-Broker](/de/mqtt/mqtt-broker/) sitzt in der Mitte, nimmt jede Nachricht an und gibt sie an alle Abonnenten des Topics weiter. Ein Temperatursensor muss also nicht wissen, ob sich ein Dashboard, drei Dashboards oder eine Datenbank für seine Werte interessieren; er veröffentlicht einmal, den Rest übernimmt der Broker.

Jeder Client baut eine TCP-Verbindung zum Broker auf und hält sie offen. Ein kleines Keep-Alive-Paket zeigt dem Broker, dass der Client noch da ist. Fällt ein Client unerwartet aus, kann der Broker dessen **Last Will** veröffentlichen, eine Nachricht, die der Client beim Verbinden hinterlegt hat, zum Beispiel `offline` unter `werk1/linie2/presse/status`. Eine **Retained Message** speichert der Broker und liefert sie jedem neuen Abonnenten sofort aus, damit ein später gestartetes Dashboard trotzdem den letzten bekannten Wert sieht.

Entwickelt wurde MQTT 1999 von Andy Stanford-Clark (IBM) und Arlen Nipper, um Ölpipelines über teure Satellitenverbindungen zu überwachen. Daher geht es so sparsam mit Bandbreite um. Heute sind MQTT 3.1.1 und MQTT 5.0 im Einsatz, beide offene OASIS-Standards.

## Topics und Wildcards

Ein Topic ist eine Zeichenkette mit Ebenen, die durch Schrägstriche getrennt sind, etwa `werk1/linie2/presse/temperatur`. Topics müssen nicht vorher angelegt werden; der Broker nimmt jedes Topic an, auf das ein Client veröffentlicht. Groß- und Kleinschreibung zählt, `Linie2` und `linie2` sind also zwei verschiedene Topics.

Abonnenten können zwei Wildcards nutzen:

| Wildcard | Bedeutung | Beispiel | Trifft |
|---|---|---|---|
| `+` | genau eine Ebene | `werk1/+/presse/temperatur` | die Pressentemperatur jeder Linie in Werk 1 |
| `#` | alle folgenden Ebenen | `werk1/linie2/#` | jede Nachricht von Linie 2 |

Eine klare Topic-Struktur, zum Beispiel Standort, Bereich, Linie, Maschine und Wert, hält auch eine wachsende Zahl von Geräten übersichtlich. Unser [Shelly-Dashboard für Temperatur und Luftfeuchte](/de/mqtt/shelly-mqtt/) zeigt, wie ein echtes Gerät seine Topics aufbaut.

## QoS-Stufen

Bei MQTT legen Sender und Abonnent fest, wie zuverlässig eine Nachricht ankommt:

| QoS | Name | Zustellung | Typischer Einsatz |
|---|---|---|---|
| 0 | höchstens einmal | einmal gesendet, ohne Bestätigung | häufige Messwerte, bei denen ein verlorener Wert nicht stört |
| 1 | mindestens einmal | wiederholt bis zur Bestätigung, Duplikate möglich | Ereignisse und Alarme |
| 2 | genau einmal | vierstufiger Handshake, keine Duplikate | Zähler und Buchungen, die nicht doppelt ankommen dürfen |

Höhere Stufen kosten mehr Pakete und Zeit. Für die meisten Dashboard-Werte reicht QoS 0 oder 1.

## Was wird für MQTT benötigt?

Ein MQTT-Aufbau braucht drei Dinge: einen Broker, Clients und eine Netzwerkverbindung dazwischen. Broker wie Eclipse Mosquitto, HiveMQ oder EMQX gibt es als freie Open-Source-Ausgaben, und öffentliche Test-Broker wie `test.mosquitto.org` helfen bei ersten Versuchen. MQTT selbst ist ein offener, lizenzfreier Standard und kostet nichts; Kosten entstehen nur für kommerzielle Broker-Editionen oder Cloud-Dienste. Für Produktionsdaten ist ein eigener Broker mit TLS und Benutzerkonten die richtige Wahl.

## Wie Peakboard MQTT nutzt

Die **MQTT-Datenquelle** in Peakboard verbindet sich mit Adresse, Port und bei Bedarf Benutzername, Passwort und TLS zu einem Broker. Sie abonniert ein oder mehrere Topics, und ein Datenpfad holt den benötigten Wert aus einer JSON-Nachricht, ganz ohne Skript zum Auspacken. Mit **Enable listener** öffnet der Dialog der Datenquelle den MQTT Tester, der eingehende Nachrichten je Topic live anzeigt, noch bevor ein einziges Control platziert ist.

Senden funktioniert umgekehrt: Ein Baustein oder ein Skript veröffentlicht über dieselbe Verbindung eine Nachricht auf einem Topic. Unser Artikel zur [Rückmeldung an ProGlove-Scanner](/de/Barcode-Glueck-Teil-II-Rueckmeldung-an-ProGlove-Scanner-senden.html) schickt auf diese Weise einen JSON-String an einen Scanner.

In kleinen Szenarien kann eine Peakboard Box mit der Erweiterung MQTT Server auch selbst der Broker sein, wie in [MQTT-Broker erklärt](/de/mqtt/mqtt-broker/) beschrieben. Eingehende Nachrichten lassen sich für spätere Auswertungen speichern, wie [Hub Flows I](/de/Hub-Flows-I-Erste-Schritte-und-MQTT-Nachrichten-historisieren.html) zeigt.

## Beispiele aus diesem Blog

- **Taster und Alarme:** ein [MQTT-Button mit dem Shelly Button1](/de/mqtt/mqtt-button/) schaltet zwischen drei Alarmstufen um, und der [smart.click Button](/de/smartclick-Button-zerlegt-Ein-Bestell-und-Alarmsystem-mit-einem-Narrowband-IoT-Button-bauen.html) wird zum Bestell- und Alarmsystem.
- **Sensoren:** der [Shelly H&T Gen3](/de/mqtt/shelly-mqtt/) liefert Temperatur und Luftfeuchte, und [LoRaWAN-Sensoren](/de/Vom-Sensor-auf-den-Bildschirm-LoRaWAN-ueber-The-Things-Network-an-Peakboard-anbinden.html) kommen über The Things Network.
- **I/O-Module:** das [ICP DAS ET-2254](/de/I-O-los-gehts-Den-ICP-DAS-ET-2254-mit-MQTT-und-Peakboard-entfesseln.html) und das [Advantech WISE-4012](/de/I-O-los-gehts-Das-Advantech-WISE-4012-Modul-verstehen-und-mit-Peakboard-ein-bisschen-zaubern.html) veröffentlichen ihre Eingänge per MQTT.
- **Workflows:** [n8n](/de/mqtt/n8n-mqtt/) und [Node-RED](/de/Node-RED-und-Peakboard-integrieren-Teil-II-Alarme-an-eine-Peakboard-Anwendung-senden.html) reichen Daten über einen Broker an Peakboard weiter.

## MQTT im Vergleich mit Modbus und OPC UA

[Modbus](/de/modbus/) ist ein einfaches Frage-Antwort-Protokoll: Der Client fragt ein Gerät nach nummerierten Registern, und die Werte tragen weder Namen noch Einheiten. [OPC UA](/de/category/opcua.html) bietet ein durchsuchbares Informationsmodell mit Datentypen, Methoden und Sicherheit, braucht aber auf beiden Seiten mehr Ressourcen. MQTT transportiert nur Nachrichten und überlässt ihre Bedeutung dem Inhalt. Damit ist es das schlankeste der drei Protokolle und der einfachste Weg, viele Geräte zusammenzubringen. In der Praxis werden die Protokolle kombiniert: Ein Gateway liest Modbus oder OPC UA und veröffentlicht die Werte auf einem MQTT-Broker.

Mehr zur MQTT-Anbindung in Peakboard steht auf der [MQTT-Seite von Peakboard](https://www.peakboard.com/datenanbindung/mqtt).
