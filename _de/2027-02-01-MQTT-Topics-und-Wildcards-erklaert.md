---
title: "MQTT-Topics und Wildcards erklärt"
description: "MQTT-Topics erklärt: wie Topic-Ebenen funktionieren, wie die Wildcards + und # viele Topics auf einmal abdecken und wie eine gute Topic-Struktur aussieht."
date: 2023-03-01 00:00:00 +0000
en_url: /mqtt/mqtt-topics/
tags: mqtt
image: /assets/2027-02-01/title.jpg
image_header: /assets/2027-02-01/title.jpg
bg_alternative: true
read_more_links:
  - name: MQTT QoS erklärt
    url: /de/mqtt/mqtt-qos/
  - name: MQTT-Broker erklärt
    url: /de/mqtt/mqtt-broker/
  - name: Artikel rund um MQTT
    url: /de/mqtt/
faq:
  - q: Was ist ein MQTT-Topic?
    a: "Ein MQTT-Topic ist eine Zeichenkette wie plant1/line2/press/temperature, die jede Nachricht kennzeichnet. Sender veröffentlichen Nachrichten unter einem Topic, Abonnenten teilen dem Broker mit, welche Topics sie interessieren, und der Broker leitet jede Nachricht an alle passenden Abonnenten weiter. Topics werden nicht vorab angelegt, ein Topic existiert, sobald ein Client darauf veröffentlicht."
  - q: Wie funktionieren Wildcards in MQTT?
    a: "Wildcards sind nur in Abonnements erlaubt. Das Pluszeichen + steht für genau eine Topic-Ebene, plant1/+/press/temperature liefert also die Pressentemperatur jeder Linie. Die Raute # steht für alle restlichen Ebenen und muss das letzte Zeichen sein, plant1/line2/# liefert also jede Nachricht von Linie 2."
  - q: Unterscheiden MQTT-Topics Groß- und Kleinschreibung?
    a: "Ja. MQTT-Topics unterscheiden Groß- und Kleinschreibung, plant1/Line2 und plant1/line2 sind also zwei verschiedene Topics. Auch Leerzeichen sind erlaubt und zählen zum Namen, deshalb vermeidet eine einheitliche Schreibweise in Kleinbuchstaben ohne Leerzeichen Abonnements, die stillschweigend nichts erhalten."
permalink: /de/mqtt/mqtt-topics/
---
Ein MQTT-Topic ist eine Zeichenkette wie `plant1/line2/press/temperature`, die jede Nachricht kennzeichnet: Sender veröffentlichen unter einem Topic, Abonnenten melden sich für Topics an, und der Broker leitet jede Nachricht an alle Abonnenten weiter, deren Topic-Filter passt, mit den Wildcards `+` für eine Ebene und `#` für alle restlichen Ebenen.

**Kurz gefasst**

- Topics sind hierarchisch aufgebaut, die Ebenen werden durch einen Schrägstrich getrennt, und sie existieren, sobald ein Client darauf veröffentlicht.
- Topics unterscheiden Groß- und Kleinschreibung, und Leerzeichen zählen zum Namen.
- Die Wildcard `+` steht für genau eine Ebene und `#` für alle restlichen Ebenen, beide sind nur in Abonnements erlaubt.
- Eine klare Struktur wie Standort, Bereich, Linie, Maschine und Wert hält ein wachsendes Werk übersichtlich und macht Wildcards erst richtig nützlich.

## Was ist ein MQTT-Topic?

Jede MQTT-Nachricht trägt ein Topic. Das Topic sagt dem [MQTT-Broker](/de/mqtt/mqtt-broker/), wer sich für die Nachricht interessiert: Der Broker vergleicht das Topic mit den Topic-Filtern aller Abonnements und leitet die Nachricht an jeden Client mit passendem Filter weiter. Der Sender weiß nicht, wer seine Nachrichten erhält, und der Abonnent weiß nicht, wer sie schickt. Das Topic ist die einzige Verbindung zwischen beiden.

Topics werden nicht auf dem Broker konfiguriert. Ein Temperatursensor, der unter `plant1/line2/press/temperature` veröffentlicht, legt dieses Topic mit seiner ersten Nachricht an, und ein Dashboard kann es vorher oder nachher abonnieren.

## Regeln für MQTT-Topics

| Regel | Beispiel |
|---|---|
| Ebenen werden durch einen Schrägstrich getrennt | `plant1/line2/press/temperature` hat vier Ebenen |
| Topics unterscheiden Groß- und Kleinschreibung | `Line2` und `line2` sind zwei verschiedene Topics |
| Leerzeichen sind erlaubt und zählen zum Namen | `line 2` und `line2` sind zwei verschiedene Ebenen |
| Ein führender Schrägstrich erzeugt eine leere erste Ebene | `/plant1` und `plant1` sind zwei verschiedene Topics |
| Topics, die mit `$` beginnen, sind für den Broker reserviert | `$SYS/broker/clients/connected` |
| `+` und `#` sind beim Veröffentlichen nicht erlaubt | Nur Abonnements verwenden Wildcards |

Technisch ist fast jede UTF-8-Zeichenkette ein gültiges Topic. In der Praxis vermeiden Kleinbuchstaben, keine Leerzeichen und kein führender Schrägstrich die meisten Fehler, die zu Abonnements ohne Nachrichten führen.

## MQTT-Wildcards: + und #

Ein Abonnement muss kein einzelnes Topic nennen. Mit zwei Wildcards erhält ein Abonnement viele Topics auf einmal:

| Topic-Filter | Passt auf | Passt nicht auf |
|---|---|---|
| `plant1/line2/press/temperature` | genau dieses Topic | `plant1/line2/press/pressure` |
| `plant1/+/press/temperature` | `plant1/line1/press/temperature`, `plant1/line2/press/temperature` | `plant1/line2/press/die/temperature` |
| `plant1/line2/+/status` | den Status jeder Maschine an Linie 2 | `plant1/line2/press/die/status` |
| `plant1/line2/#` | `plant1/line2`, `plant1/line2/press/temperature` und jede tiefere Ebene | `plant1/line3/press/temperature` |
| `#` | jedes Topic außer denen, die mit `$` beginnen | `$SYS/broker/uptime` |

Die Wildcard `+` ersetzt genau eine Ebene und darf mehrfach vorkommen, etwa in `+/+/press/temperature`. Die Wildcard `#` muss das letzte Zeichen des Filters sein und passt auch auf die übergeordnete Ebene selbst. Wildcards passen nie auf Topics, die mit `$` beginnen, die Broker-Statistiken unter `$SYS` müssen also ausdrücklich abonniert werden.

## Eine Topic-Struktur für die Fertigung

Eine gute Topic-Struktur folgt dem physischen Aufbau des Werks, vom Allgemeinen zum Speziellen. Ein verbreitetes Muster ist:

```
standort/bereich/linie/maschine/wert
```

Einige Topics in dieser Struktur:

| Topic | Inhalt |
|---|---|
| `hamburg/montage/linie2/presse/temperatur` | Temperatur der Presse an Linie 2 |
| `hamburg/montage/linie2/presse/status` | Maschinenstatus, zum Beispiel `laeuft` oder `stoerung` |
| `hamburg/montage/linie2/zaehler/gut` | Gutteile von Linie 2 |
| `hamburg/montage/linie2/andon/anforderung` | Andon-Ruf von Linie 2 |

Mit dieser Struktur werden die Wildcards aussagekräftig: `hamburg/montage/+/presse/status` zeigt den Pressenstatus jeder Linie in der Montage, und `hamburg/montage/linie2/#` sammelt alles, was ein Dashboard für Linie 2 braucht. Dieselbe Idee, konsequent über ein ganzes Unternehmen angewandt, ist die Grundlage des Unified Namespace.

Geräte mit eigenem Topic-Schema passen nicht immer in dieses Muster. Ein Shelly-Gerät veröffentlicht zum Beispiel unter `shellies/<geraete-id>/...`, wie unser [Shelly-Dashboard für Temperatur und Luftfeuchte](/de/mqtt/shelly-mqtt/) zeigt. In solchen Fällen lässt sich das Topic des Geräts direkt verwenden, oder ein Gateway veröffentlicht die Werte erneut unter der Struktur des Werks. Umlaute vermeiden wir in Topics, damit alle Geräte und Tools sie gleich darstellen.

## Topics in Peakboard

In der MQTT-Datenquelle von Peakboard enthält jede Zeile der Tabelle **Subscriptions** einen Topic-Filter, und Wildcards funktionieren wie oben beschrieben. Der folgende Screenshot aus unserem [Artikel zum MQTT-Broker](/de/mqtt/mqtt-broker/) abonniert `shellies/shellybutton1-C45BBE6A356F/input_event/#`, sodass jedes Ereignis, das der Shelly Button unterhalb von `input_event` veröffentlicht, in der Datenquelle ankommt.

![Peakboard-MQTT-Datenquelle mit einem Topic-Filter, der mit der Wildcard # endet, für alle Ereignisse des Shelly Buttons](/assets/2025-02-21/060.png)

Die Spalte **Title** gibt jedem Abonnement einen Spaltennamen in der Datenquelle, sodass mehrere Topics nebeneinander in derselben Tabelle stehen können. Die Spalte **Quality of service** daneben erklärt [MQTT QoS 0, 1 und 2 erklärt](/de/mqtt/mqtt-qos/).

## Weitere Artikel zu MQTT

Den Broker, der Topics und Filter abgleicht, erklärt [MQTT-Broker erklärt](/de/mqtt/mqtt-broker/), und die Zustellgarantien pro Abonnement [MQTT QoS 0, 1 und 2 erklärt](/de/mqtt/mqtt-qos/). Alle Artikel zu MQTT sammelt unsere Seite zu [MQTT](/de/mqtt/), und die MQTT-Datenquelle selbst beschreibt die [MQTT-Seite von Peakboard](https://www.peakboard.com/datenanbindung/mqtt).
