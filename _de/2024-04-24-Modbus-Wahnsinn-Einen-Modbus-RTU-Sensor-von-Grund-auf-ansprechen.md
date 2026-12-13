---
title: "Modbus RTU erklärt am Beispiel eines Sensors"
description: "Modbus RTU erklärt an einem echten RS485-Sensor: Input Register, Unit ID und ein Gateway auf Modbus TCP, damit Peakboard Temperatur und Feuchte ohne Code liest."
date: 2024-04-24 12:00:00 +0200
en_url: /modbus/modbus-rtu/
tags: modbus hardware
image: /assets/2024-04-24/title.png
read_more_links:
  - name: Modbus auf Wikipedia (Englisch)
    url: https://en.wikipedia.org/wiki/Modbus
  - name: Temperatur- und Feuchtigkeitstransmitter
    url: https://www.amazon.de/dp/B09FPSHXD5?psc=1&ref=ppx_yo2ov_dt_b_product_details
  - name: TCP-Gateway, Seriell-zu-Ethernet-Konverter
    url: https://www.amazon.de/dp/B0BR4RX4CX?psc=1&ref=ppx_yo2ov_dt_b_product_details
downloads:
  - name: ModbusHumidityAndTemperature.pbmx
    url: /assets/2024-04-24/ModbusHumidityAndTemperature.pbmx
redirect_from:
  - /de/Modbus-Wahnsinn-Einen-Modbus-RTU-Sensor-von-Grund-auf-ansprechen.html
permalink: /de/modbus/modbus-rtu/
---

Modbus RTU ist die serielle Variante des Modbus-Protokolls: Geräte an einem RS485-Bus tauschen kompakte Binärtelegramme aus, und jede Anfrage spricht ein Gerät über seine Unit ID an. In diesem Artikel binden wir einen Modbus-RTU-Sensor für Temperatur und Feuchte über ein Gateway von Modbus RTU auf Modbus TCP an Peakboard an und lesen seine Input Register mit der Modbus-Datenquelle, ganz ohne Skript. Alle Modbus-Grundlagen stehen auf unserer [Modbus-Übersichtsseite](/de/modbus/).

Modbus ist ein standardisiertes Protokoll, um Sensoren anzusprechen. Schneider Electric hat es schon Ende der 70er-Jahre erfunden, aber es ist nach wie vor weit verbreitet. In diesem Artikel sehen wir uns an, wie wir mit der Modbus-Datenquelle von Peakboard einen Sensor ansprechen, seine Werte abfragen und etwas Sinnvolles damit anfangen.

## Die Grundidee hinter Modbus

Die Grundidee ist, mehrere Sensoren in ein Bussystem einzubinden, in dem jeder Sensor eine Adresse hat. Jedes Mal, wenn der Master (zum Beispiel eine SPS) einen Wert von den Sensoren abfragen will, schickt er ein Anfragepaket mit der Adresse des Sensors auf den Bus.

Der Sensor schickt dann seine Antwort zurück. Je nach Art der Antwort gibt es vier wesentliche *Strukturen*, nach denen der Datenaustausch organisiert ist:
* Ein diskreter Eingang (Discrete Input).
* Ein diskreter Ausgang (Discrete Output).
* Ein Holding Register für Befehls- und Konfigurationswerte.
* Ein Input Register, das die eigentlichen Messwerte oder Werte des Sensors enthält.

Da wir Sensorwerte abfragen wollen, entscheiden wir uns für das Input Register. Mehr zu den Details des Protokolls findet sich auf der [Wikipedia-Seite zu Modbus](https://en.wikipedia.org/wiki/Modbus).

## RTU und TCP und die Hardware, die wir brauchen

Die meisten Modbus-Sensoren sind RTU-Sensoren, die nur serielle Kommunikation anbieten. Dieser Standard heißt RS485. Für unser Beispiel verwenden wir einen [Jiaminye Temperature and Humidity Transmitter RS485 Serial Communication Temperature Sensor](https://www.amazon.de/dp/B09FPSHXD5?psc=1&ref=ppx_yo2ov_dt_b_product_details). Das folgende Bild zeigt, wie dieser Sensor aussieht. Neben den beiden Stromleitungen gibt es zwei Kommunikationsleitungen.

![Bild](/assets/2024-04-24/010.jpeg)

Das Problem ist allerdings: Peakboard funktioniert am besten, wenn wir es einfach an ein modernes Netzwerk anschließen können und uns nicht mit einzelnen Kabeln und serieller Kommunikation aus den 80ern herumschlagen müssen. Deshalb brauchen wir ein zweites Stück Hardware: einen [Modbus RTU to Modbus TCP Gateway Serial to Ethernet Converter](https://www.amazon.de/dp/B0BR4RX4CX?psc=1&ref=ppx_yo2ov_dt_b_product_details), der die serielle Kommunikation in etwas übersetzt, das sich über ein modernes LAN-Kabel ansprechen lässt.

Das eigentliche Protokoll bleibt dasselbe; es ist nur ein physischer Konverter. Üblicherweise sprechen wir bei der alten Variante von *Modbus RTU* und bei der neuen von *Modbus TCP*. Peakboard unterstützt nur Modbus TCP, und dieser RTU/TCP-Konverter sorgt dafür, dass sich jeder Modbus-Sensor von Peakboard aus erreichen und ansprechen lässt.

![Bild](/assets/2024-04-24/020.jpeg)

Wir schließen den Sensor an den Konverter an, und der Konverter ist im selben LAN erreichbar wie die Peakboard Box (und natürlich der Peakboard Designer).

## Die Datenquelle konfigurieren

Verglichen mit dem Hardware-Aufbau, den wir gerade hinter uns haben, ist die Konfiguration der Datenquelle nicht besonders kompliziert. Wir müssen zwei Dinge angeben:

* Die IP-Adresse des RTU/TCP-Konverters.
* Die Busadresse unseres Sensors im Modbus-Bussystem (Unit ID). In unserem Fall ist das einfach `1`.

Außerdem legen wir fest, dass wir mehrere Input Register und zwei Datenpunkte lesen wollen. Im Idealfall funktioniert die Vorschau sofort (siehe rechte Seite) und zeigt die Temperatur- und Feuchtigkeitsdaten. Die Temperatur wird in Zehntelgrad angegeben, die Feuchtigkeit in Zehntelprozent.

![Bild](/assets/2024-04-24/030.png)

Der folgende Screenshot zeigt, wie die Zahlen richtig formatiert werden. Dafür ist kein Skript nötig. Wir nutzen einfach die Standard-Formatierungsoptionen, um den Multiplikator, die Maßeinheit und die Anzahl der Nachkommastellen einzustellen. Das war's.

![Bild](/assets/2024-04-24/040.png)

## Ergebnis und Fazit

Wie dieser Artikel gezeigt hat, ist Modbus mit TCP und RTU nicht allzu schwer zu beherrschen, solange wir die Hardware-Seite verstehen und zumindest Grundkenntnisse darüber haben, wie Modbus funktioniert. Noch wichtiger ist es, zu wissen, wie sich der Sensor im Rahmen der seriellen Kommunikation tatsächlich verhält.

Leider führt kein Weg daran vorbei, die Dokumentation jedes einzelnen Sensors zu lesen. Es gibt keinen Standard dafür, wie die Werte adressiert und interpretiert werden. Jeder Hersteller hat seine eigene Implementierung.

![Bild](/assets/2024-04-24/050.png)
