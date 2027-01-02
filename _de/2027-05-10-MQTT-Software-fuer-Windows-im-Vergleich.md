---
title: "MQTT-Software für Windows im Vergleich"
description: "MQTT-Software für Windows im Vergleich: kostenlose Clients wie MQTT Explorer, MQTTX und mosquitto_sub und wie der MQTT Tester in Peakboard live zeigt."
date: 2023-03-01 00:00:00 +0000
en_url: /mqtt/mqtt-client/
tags: mqtt
image: /assets/2027-05-10/title.jpg
image_header: /assets/2027-05-10/title.jpg
bg_alternative: true
read_more_links:
  - name: MQTT-Broker erklärt
    url: /de/mqtt/mqtt-broker/
  - name: MQTT-Topics und Wildcards erklärt
    url: /de/mqtt/mqtt-topics/
  - name: Artikel rund um MQTT
    url: /de/mqtt/
faq:
  - q: Welche Software zeigt MQTT-Daten an?
    a: "Jeder MQTT-Client, der ein Topic abonniert, zeigt die Nachrichten, die darauf veröffentlicht werden. Für Tests zeigen grafische Tools wie MQTT Explorer und MQTTX die Topics als Baum oder als Chat, mosquitto_sub gibt sie in der Konsole aus. Im Dauerbetrieb abonnieren Dashboards wie Peakboard, SCADA-Systeme oder Node-RED dieselben Topics und zeigen oder verarbeiten die Daten."
  - q: Gibt es einen kostenlosen MQTT-Client für Windows?
    a: "Ja. MQTT Explorer und MQTTX sind kostenlose Open-Source-Clients mit grafischer Oberfläche für Windows, macOS und Linux. Die Kommandozeilentools mosquitto_pub und mosquitto_sub kommen mit dem kostenlosen Mosquitto-Installer, und MQTT.fx gibt es als kostenlose ältere Version oder als kommerzielles MQTT.fx 5."
  - q: Was ist ein MQTT-Client?
    a: "Ein MQTT-Client ist jedes Programm oder Gerät, das sich mit einem MQTT-Broker verbindet, um Nachrichten auf Topics zu veröffentlichen, Topics zu abonnieren oder beides. Sensoren, Steuerungen und Gateways sind Clients, die veröffentlichen, Dashboards und Testtools sind Clients, die abonnieren. Clients sprechen nie direkt miteinander, jede Nachricht läuft über den Broker."
permalink: /de/mqtt/mqtt-software/
---
Ein MQTT-Client ist jedes Programm, das sich mit einem MQTT-Broker verbindet, um Nachrichten zu veröffentlichen oder zu abonnieren, und für Windows gibt es kostenlose Testclients wie MQTT Explorer, MQTTX und die Kommandozeilentools mosquitto_pub und mosquitto_sub, während der Peakboard Designer eingehende Nachrichten je Topic live in seinem MQTT Tester zeigt.

**Kurz gefasst**

- Ein Testclient ist der schnellste Weg zu prüfen, ob ein Broker erreichbar ist und welche Topics und Nutzdaten ankommen.
- MQTT Explorer zeigt alle Topics als Baum, MQTTX funktioniert wie eine Chat-App mit einem Fenster pro Verbindung, und mosquitto_sub gibt Nachrichten in der Konsole aus.
- Jeder Client braucht dieselben Angaben: Brokeradresse, Port, Client ID, Anmeldung und den Topic-Filter für das Abonnement.
- Der Peakboard Designer zeigt eingehende Nachrichten im MQTT Tester der Datenquelle, vorher muss aber eine Datenquelle mit funktionierender Verbindung angelegt sein.

## Was ist ein MQTT-Client?

MQTT folgt einem Publish-Subscribe-Modell mit einem Broker in der Mitte. Ein **Client** verbindet sich mit dem [MQTT-Broker](/de/mqtt/mqtt-broker/) und tut eines von zwei Dingen oder beides: Er **veröffentlicht** Nachrichten auf einem Topic, etwa ein Sensor, der seine Temperatur an `halle1/linie2/temperatur` schickt, oder er **abonniert** einen Topic-Filter und empfängt jede passende Nachricht. Clients sprechen nie direkt miteinander.

Ein Temperatursensor, eine Steuerung mit MQTT-Modul und ein Dashboard sind also alle MQTT-Clients. Testclients sind dafür da, in einen Broker zu schauen, bevor eine Anwendung entsteht: Klappt die Verbindung, welche Topics gibt es, wie sehen die Nutzdaten aus und wie oft kommen sie. Ist das geklärt, abonniert der Client im Dauerbetrieb, etwa ein Peakboard-Dashboard, dieselben Topics.

## MQTT-Clients für Windows im Vergleich

| Client | Lizenz | Oberfläche | Besonderheiten |
|---|---|---|---|
| MQTT Explorer | Kostenlos, Open Source | Grafisch, Windows, macOS, Linux | Zeigt alle Topics eines Brokers als Baum, mit Verlauf, Vergleich von JSON-Nutzdaten und einfachen Diagrammen für Zahlenwerte |
| MQTTX (EMQ) | Kostenlos, Open Source | Grafisch, Windows, macOS, Linux; auch als CLI und Webversion | Funktioniert wie eine Chat-App: ein Fenster pro Verbindung, Nachrichten als Sprechblasen, mehrere Verbindungen nebeneinander |
| mosquitto_pub und mosquitto_sub | Kostenlos, Open Source | Kommandozeile | Kommen mit dem Mosquitto-Broker; ideal für Skripte, schnelle Tests und Rechner ohne Desktop |
| MQTT.fx (Softblade) | Ältere Version kostenlos, MQTT.fx 5 kommerziell | Grafisch, Windows, macOS, Linux | Lange etablierter Client mit Skripting und Ansichten zum Brokerstatus |
| Peakboard Designer | Teil von Peakboard | Grafisch, Windows | MQTT Tester in der MQTT-Datenquelle, direkt mit dem Dashboard verbunden |

Für einen ersten Blick auf einen unbekannten Broker ist MQTT Explorer die übliche Wahl, weil der Topic-Baum auf einen Blick zeigt, was los ist. MQTTX passt besser, um das Zusammenspiel mehrerer Clients zu testen. Auf einem Gateway oder Server ohne Desktop erledigt mosquitto_sub die Arbeit:

```
mosquitto_sub -h 192.168.1.50 -p 1883 -t "halle1/#" -v
```

Die Wildcard `#` abonniert alles unterhalb von `halle1`, und `-v` gibt vor jeder Nachricht das Topic aus. Wie Topic-Filter und Wildcards funktionieren, erklärt [MQTT-Topics und Wildcards erklärt](/de/mqtt/mqtt-topics/).

## Was jeder MQTT-Client braucht

Die Einstellungen sind in jedem Tool dieselben:

1. **Brokeradresse und Port:** Hostname oder IP-Adresse des Brokers, Port 1883 für einfaches MQTT oder 8883 für MQTT über TLS.
2. **Client ID:** ein eindeutiger Name pro Verbindung. Zwei Clients mit derselben ID werfen sich gegenseitig vom Broker, deshalb erzeugen die meisten Tools eine zufällige ID.
3. **Anmeldung:** anonym, Benutzername und Passwort oder ein Client-Zertifikat, je nachdem, was der Broker erlaubt.
4. **Topic-Filter:** was abonniert wird, etwa `halle1/+/temperatur` oder `#` für alles. Ein Abonnement auf `#` erzeugt auf einem vollen Broker viel Verkehr, außerhalb erster Tests ist ein engerer Filter besser.
5. **QoS:** die Zustellgarantie für das Abonnement. Für einen Testclient reicht meist QoS 0; [MQTT QoS 0, 1 und 2 erklärt](/de/mqtt/mqtt-qos/) beschreibt die Unterschiede.

Kann ein Client sich gar nicht verbinden, liegt das Problem bei Adresse, Port, einer Firewall oder der Anmeldung. Verbindet er sich, aber es kommt nichts an, passt der Topic-Filter nicht zu den Topics, auf denen die Geräte veröffentlichen.

## Der Peakboard Designer als MQTT-Client

Auch Peakboard ist ein MQTT-Client, und die MQTT-Datenquelle im Designer bietet, was ein Testclient braucht. Im Dialog der Datenquelle tragen wir Broker, Port, Anmeldung und ein oder mehrere Abonnements mit Topic-Filter und QoS ein. **Enable listener** öffnet dann neben den Einstellungen den **MQTT Tester**, der die eingehenden Nachrichten je Topic live zeigt, ohne Control auf der Fläche und ohne laufende Anwendung.

![Peakboard-MQTT-Datenquelle mit Broker, Port 1883, einem Abonnement mit Wildcard im Topic-Filter und dem MQTT Tester](/assets/2025-02-21/060.png)

Die Einschränkung: Der MQTT Tester sitzt in einer Datenquelle, bevor die erste Nachricht sichtbar ist, muss also eine Datenquelle mit funktionierender Verbindung und einem Abonnement existieren. Für einen schnellen Blick auf alles, was auf einem völlig unbekannten Broker passiert, ist ein eigenständiger Client wie MQTT Explorer schneller. Sind die Topics bekannt, hat der Designer den Vorteil, dass die Abonnements schon in der Anwendung sind.

## Weitere Artikel zu MQTT

Wie ein Broker funktioniert und wie er direkt auf einer Peakboard Box läuft, erklärt [MQTT-Broker erklärt und auf einer Peakboard Box betreiben](/de/mqtt/mqtt-broker/). Alle Artikel zu MQTT sammelt unsere Seite zu [MQTT](/de/mqtt/), und die MQTT-Datenquelle selbst beschreibt die [MQTT-Seite von Peakboard](https://www.peakboard.com/datenanbindung/mqtt).
