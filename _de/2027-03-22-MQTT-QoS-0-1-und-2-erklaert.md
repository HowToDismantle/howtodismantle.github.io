---
title: "MQTT QoS 0, 1 und 2 erklärt"
description: "MQTT QoS 0, 1 und 2 im Vergleich: was jede Quality-of-Service-Stufe garantiert, wie die Handshakes ablaufen und welche Stufe zu Messwerten und Zählern passt."
date: 2023-03-01 00:00:00 +0000
en_url: /mqtt/mqtt-qos/
tags: mqtt
image: /assets/2027-03-22/title.jpg
image_header: /assets/2027-03-22/title.jpg
bg_alternative: true
read_more_links:
  - name: MQTT-Broker erklärt
    url: /de/mqtt/mqtt-broker/
  - name: MQTT-Topics und Wildcards
    url: /de/mqtt/mqtt-topics/
  - name: Artikel rund um MQTT
    url: /de/mqtt/
faq:
  - q: Welche QoS-Stufen gibt es bei MQTT?
    a: "QoS 0 bedeutet höchstens einmal: Die Nachricht wird einmal gesendet und nie bestätigt. QoS 1 bedeutet mindestens einmal: Die Nachricht wird wiederholt, bis der Empfänger sie bestätigt, deshalb sind Duplikate möglich. QoS 2 bedeutet genau einmal: Ein Handshake in vier Schritten stellt sicher, dass die Nachricht genau einmal ankommt."
  - q: Welche QoS-Stufe ist die richtige?
    a: "Das hängt davon ab, was eine verlorene oder doppelte Nachricht kostet. Für häufige Messwerte reicht QoS 0, weil der nächste Wert kurz darauf folgt. Für Ereignisse und Alarme stellt QoS 1 sicher, dass nichts verloren geht, und für Zähler oder Buchungen, die nie doppelt ankommen dürfen, ist QoS 2 die sichere Wahl."
  - q: Welche QoS-Stufe ist bei MQTT voreingestellt?
    a: "Die MQTT-Spezifikation schreibt keine Voreinstellung vor, aber die meisten Clients, Bibliotheken und Tools verwenden QoS 0, solange keine andere Stufe gesetzt ist. Die Stufe wird für jede Veröffentlichung und jedes Abonnement einzeln gewählt."
permalink: /de/mqtt/mqtt-qos/
---
MQTT QoS (Quality of Service) legt fest, wie zuverlässig eine Nachricht zwischen einem Client und dem Broker übertragen wird: QoS 0 liefert höchstens einmal ohne Bestätigung, QoS 1 liefert mindestens einmal und kann Duplikate erzeugen, und QoS 2 liefert mit einem Handshake in vier Schritten genau einmal.

**Kurz gefasst**

- QoS 0, 1 und 2 tauschen Zuverlässigkeit gegen Pakete und Zeit: Je höher die Stufe, desto mehr Handshakes pro Nachricht.
- Die Stufe wird pro Veröffentlichung und pro Abonnement gesetzt, und ein Abonnent erhält eine Nachricht mit der niedrigeren der beiden Stufen.
- QoS 1 und 2 schützen Nachrichten für Clients, die offline sind, nur bei einer persistenten Session, in der der Broker sie in einer Warteschlange hält.
- In Peakboard wird die QoS eines MQTT-Abonnements in der Spalte **Quality of service** der MQTT-Datenquelle eingestellt.

## Was ist QoS bei MQTT?

MQTT läuft über TCP, und TCP sorgt bereits dafür, dass die Bytes einer offenen Verbindung vollständig und in der richtigen Reihenfolge ankommen. Verbindungen brechen aber ab: Ein Stapler fährt aus dem WLAN, ein Gateway startet neu, ein Broker wird aktualisiert. QoS entscheidet, was mit einer Nachricht passiert, die genau in diesem Moment unterwegs war. MQTT kennt drei Stufen, und jeder Client wählt die Stufe für jede Nachricht, die er veröffentlicht, und für jedes Topic, das er abonniert.

QoS gilt immer für eine Strecke: vom Sender zum [MQTT-Broker](/de/mqtt/mqtt-broker/) oder vom Broker zu einem Abonnenten. Eine durchgehende QoS vom Sensor bis zum Dashboard gibt es nicht.

## MQTT QoS 0, 1 und 2 im Vergleich

| | QoS 0 | QoS 1 | QoS 2 |
|---|---|---|---|
| Name | At most once (höchstens einmal) | At least once (mindestens einmal) | Exactly once (genau einmal) |
| Garantie | Nachricht kann verloren gehen | Nachricht kommt an, eventuell mehrfach | Nachricht kommt genau einmal an |
| Pakete pro Nachricht | 1 (`PUBLISH`) | 2 (`PUBLISH`, `PUBACK`) | 4 (`PUBLISH`, `PUBREC`, `PUBREL`, `PUBCOMP`) |
| Duplikate | Nein | Möglich | Nein |
| Aufwand | Am geringsten | Mittel | Am höchsten |
| Typischer Einsatz | Häufige Messwerte wie Temperatur oder Druck | Ereignisse und Alarme, etwa ein gedrückter Taster oder eine Maschinenstörung | Zähler, Buchungen und Mengen, die nicht doppelt ankommen dürfen |

## So arbeiten die QoS-Stufen

### QoS 0: höchstens einmal

Der Sender veröffentlicht die Nachricht einmal und vergisst sie. Es gibt keine Bestätigung und keine Wiederholung. Bricht die Verbindung ab, während die Nachricht unterwegs ist, ist sie verloren. Das klingt riskant, aber bei einer Temperatur, die jede Sekunde veröffentlicht wird, spielt ein verlorener Wert keine Rolle: Der nächste ist schon unterwegs.

### QoS 1: mindestens einmal

Der Sender hält die Nachricht vor und wartet auf ein `PUBACK`-Paket des Empfängers. Kommt die Bestätigung nicht, veröffentlicht er die Nachricht erneut mit gesetztem Duplikat-Kennzeichen. Die Nachricht kann nicht verloren gehen, aber wenn das erste `PUBLISH` angekommen ist und nur das `PUBACK` verloren ging, erhält der Empfänger sie zweimal. Anwendungen mit QoS 1 sollten deshalb mit doppelten Nachrichten umgehen können, zum Beispiel indem sie ein Ereignis mit bereits bekannter ID ignorieren.

### QoS 2: genau einmal

QoS 2 fügt eine zweite Runde hinzu. Der Empfänger bestätigt das `PUBLISH` mit `PUBREC` und merkt sich die Paket-ID. Der Sender antwortet mit `PUBREL`, der Empfänger gibt die Nachricht an die Anwendung weiter und schließt den Austausch mit `PUBCOMP` ab. Weil sich der Empfänger die Paket-ID bis zum Ende des Handshakes merkt, erkennt er ein wiederholtes `PUBLISH` und liefert es nicht doppelt aus. Der Preis sind vier Pakete pro Nachricht und eine höhere Latenz.

## QoS beim Sender und beim Abonnenten

Der Sender wählt die QoS für den Weg zum Broker, und jeder Abonnent wählt mit seinem Abonnement die QoS für den Weg vom Broker. Der Broker liefert jede Nachricht mit der niedrigeren der beiden Stufen aus. Veröffentlicht ein Sensor mit QoS 2 und abonniert ein Dashboard mit QoS 0, erhält das Dashboard die Nachricht mit QoS 0. Veröffentlicht der Sensor mit QoS 0, macht ein Abonnement mit QoS 2 die Nachricht nicht zuverlässiger.

## QoS, persistente Sessions und Retained Messages

QoS 1 und 2 spielen auch eine Rolle, wenn ein Abonnent offline ist. Verbindet sich der Client mit einer persistenten Session (Clean Session aus bei MQTT 3.1.1 oder ein Session Expiry Interval größer null bei MQTT 5), merkt sich der Broker seine Abonnements und sammelt alle QoS-1- und QoS-2-Nachrichten, die in der Zwischenzeit eintreffen. Verbindet sich der Client wieder, liefert der Broker die gesammelten Nachrichten aus. Bei einer Clean Session oder bei QoS-0-Nachrichten wird nichts gesammelt.

Davon unabhängig sind Retained Messages: Der Broker hält die letzte als retained markierte Nachricht eines Topics vor und schickt sie jedem neuen Abonnenten, egal mit welcher QoS-Stufe.

## Die QoS in Peakboard einstellen

In der MQTT-Datenquelle von Peakboard hat jedes Abonnement in der Tabelle **Subscriptions** eine eigene Spalte **Quality of service**, neben dem Topic-Filter und dem Titel. Die Werte `AtMostOnce`, `AtLeastOnce` und `ExactlyOnce` stehen für QoS 0, 1 und 2.

![Peakboard-MQTT-Datenquelle mit einem Abonnement, dessen Spalte Quality of service auf AtMostOnce steht, also auf QoS 0](/assets/2025-02-21/060.png)

Für ein Dashboard, das die aktuellen Werte einer Linie zeigt, reicht meist `AtMostOnce`. Für ein Abonnement, das Stückzahlen zählt oder für jede Nachricht eine Aktion auslöst, ist `AtLeastOnce` oder `ExactlyOnce` die bessere Wahl, und das Kontrollkästchen **Clean session** im selben Dialog entscheidet, ob der Broker Nachrichten aufbewahrt, während die Peakboard-Anwendung offline ist.

## Weitere Artikel zu MQTT

Wie der Broker arbeitet, der all diese Handshakes abwickelt, und wie eine Peakboard Box selbst einen betreibt, zeigt [MQTT-Broker erklärt](/de/mqtt/mqtt-broker/). Wie Topics und Wildcards bestimmen, welche Nachrichten ein Abonnement erhält, behandelt [MQTT-Topics und Wildcards erklärt](/de/mqtt/mqtt-topics/). Alle Artikel zu MQTT sammelt unsere Seite zu [MQTT](/de/mqtt/), und die MQTT-Datenquelle selbst beschreibt die [MQTT-Seite von Peakboard](https://www.peakboard.com/datenanbindung/mqtt).
