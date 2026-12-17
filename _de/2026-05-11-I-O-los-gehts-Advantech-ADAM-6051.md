---
title: "ADAM-6051 erklärt und mit Peakboard verbunden"
description: "Das Advantech ADAM-6051 ist ein Ethernet-I/O-Modul mit 12 Eingängen, 2 Ausgängen und 2 Zählern. Wir richten es ein und bauen ein Peakboard-Dashboard per MQTT."
date: 2026-05-11 02:00:00 +0200
en_url: /hardware/io-modules/adam-6051/
tags: hardware mqtt api opcua modbus
image: /assets/2026-05-11/title.png
bg_alternative: true
read_more_links:
  - name: I/O, los geht's - Per Anhalter durch die I/O-Geräte
    url: /de/hardware/io-module/io-module-ueberblick/
  - name: Advantech ADAM-6051 (Englisch)
    url: https://www.advantech.com/en-us/products/a67f7853-013a-4b50-9b20-01798c56b090/adam-6051/mod_553e7ce9-ca10-4990-a130-0033d1b28566
  - name: Handbuch der Advantech-ADAM-Serie (Englisch)
    url: https://advdownload.advantech.com/productfile/Downloadfile4/1-2B6FKTG/ADAM-6000_User_Manaul_Ed.12-FINAL.pdf
  - name: Advantech ADAM Discovery-Tool (Englisch)
    url: https://www.advantech.com/en-us/support/details/utility?id=1-9VJDY
downloads:
  - name: Adam6051TestBoard.pbmx
    url: /assets/2026-05-11/Adam6051TestBoard.pbmx
redirect_from:
  - /de/I-O-los-gehts-Advantech-ADAM-6051.html
permalink: /de/hardware/io-module/adam-6051/
---
Das Advantech ADAM-6051 ist ein kompaktes Ethernet-I/O-Modul mit 12 digitalen Eingängen, 2 digitalen Ausgängen und 2 Zählern, das [Modbus](/de/modbus/) TCP, MQTT und SNMP spricht. In diesem Artikel richten wir es mit dem Desktop-Werkzeug von Advantech ein und bauen ein Peakboard-Dashboard, das die Eingänge liest und die Ausgänge über [MQTT](/de/mqtt/) schaltet.

In diesem Blog haben wir bereits einige verschiedene Wege besprochen, Sensoren in eine Peakboard-Anwendung einzubinden. Einen Überblick über diese Artikel gibt [Per Anhalter durch die I/O-Geräte](/de/hardware/io-module/io-module-ueberblick/).

Im heutigen Artikel sehen wir uns den ADAM-6051 von Advantech an. Der ADAM-6051 ist ein kompaktes, Ethernet-basiertes I/O-Modul mit 12 digitalen Eingangskanälen und 2 digitalen Ausgangskanälen sowie 2 eingebauten Zählern. Er unterstützt die Protokolle Modbus/TCP, MQTT und SNMP. In diesem Artikel gehen wir die grundlegenden Konfigurationsschritte durch und nutzen dann hauptsächlich die MQTT-Schnittstelle, um ein Demo-Dashboard zu bauen, das die Zustände der Eingänge liest und die Ausgangskanäle steuert.

## Konfiguration

Es gibt zwei Wege, das Gerät zu konfigurieren: über eine Weboberfläche, wie bei den meisten anderen I/O-Adaptern, und über ein Desktop-Tool. Wir sehen uns das Desktop-Tool an, das [hier](https://www.advantech.com/en-us/support/details/utility?id=1-9VJDY) heruntergeladen werden kann. Es benötigt eine .NET Runtime 2.0, was sich ein wenig wie eine Zeitreise in die 90er anfühlt. Nach der Installation klicken wir mit der rechten Maustaste auf den Ethernet-Knoten und wählen `Find Devices`. Die Chancen stehen gut, dass das Tool unser ADAM-Gerät automatisch findet und dem Baum hinzufügt. Auf der rechten Seite gibt es mehrere Konfigurations-Tabs.

![Advantech I/O Module Utility mit dem gefundenen ADAM-6051 im Ethernet-Baum und dem Tab Information, vorbereitet für Peakboard](/assets/2026-05-11/advantech-adam-6051-desktop-discovery-tool.png)

Als Erstes prüfen wir, ob das Gerät eine statische IP-Adresse verwenden oder eine dynamische IP-Adresse per DHCP beziehen soll. Wenn wir nicht sicher sind, welche Konfiguration für unser Netzwerk die richtige ist, fragen wir den Systemadministrator oder probieren einfach beide Varianten aus und sehen, welche funktioniert.

![Tab Network des ADAM-6051 mit IP-Adresse, Subnetz, Gateway und IP Mode auf DHCP, um das Modul für Peakboard vorzubereiten](/assets/2026-05-11/advantech-adam-6051-static-dhcp-ip-configuration.png)

Für die MQTT-Verbindung wählen wir den Tab `Cloud`, stellen den Service auf `MQTT` um und tragen die Adresse unseres MQTT-Brokers ein. Es lässt sich einstellen, wie und welche MQTT-Topics veröffentlicht werden, wenn sich der I/O-Status ändert. Für unsere Experimente funktioniert der Standardmodus aber wunderbar.

![Tab Cloud des ADAM-6051 mit Pub/Sub Service ADAM MQTT, Port 1883 und Publish-Topics wie data, die Peakboard später abonniert](/assets/2026-05-11/advantech-adam-6051-mqtt-broker-cloud-tab-configuration.png)

Wechseln wir auf die Peakboard-Seite. Als Datenquelle verwenden wir einfach eine normale MQTT-Datenquelle und abonnieren das Topic `Advantech/74FE48BE369F/data`, wobei `74FE48BE369F` die MAC-Adresse unseres Geräts ist. Jedes Mal, wenn das ADAM-Modul ein Update veröffentlicht, liefert es einen JSON-String mit den Werten aller Ein- und Ausgangskanäle sowie einigen zusätzlichen Statusinformationen.

![Peakboard-Dialog Edit MQTT data mit Broker test.mosquitto.org, Subscription auf das Daten-Topic des ADAM-6051 und MQTT Tester](/assets/2026-05-11/peakboard-mqtt-data-source-subscribing-adam-6051-topic.png)

Das JSON müssen wir nicht von Hand parsen. Wir fügen einfach einen Dataflow hinzu, der mit der Aktivität `Parse JSON` den rohen Payload in eine brauchbare Peakboard-Tabelle mit genau einer Zeile und einer Spalte pro Attribut umwandelt. So können wir einzelne Kanalwerte direkt an visuelle Elemente auf unserer Arbeitsfläche binden.

![Peakboard Edit dataflow Adam6051Data mit Schritt Parse table from JSON, Vorschau mit einer Zeile samt ipaddr und di1](/assets/2026-05-11/peakboard-dataflow-parse-json-adam-6051-payload.png)

Für unser Demo-Board färben wir die Anzeigekreise per bedingter Formatierung standardmäßig rot und schalten sie auf Grün um, wenn der Kanalwert `True` ist. So sehen wir sofort, welche Eingänge gerade aktiv sind.

![Peakboard-Dashboard mit bedingter Formatierung, die die Zustände der digitalen Eingangskanäle als farbige Anzeigen darstellt](/assets/2026-05-11/peakboard-dashboard-conditional-formatting-digital-inputs.png)

## Ausgangswerte setzen

Die Ausgangskanäle zu setzen ist eigentlich unkompliziert. Das MQTT-Topic für einen Kanal folgt dem Muster `Advantech/<MAC>/ctl/sensor/do_value/<channel>`. Knifflig ist der JSON-Payload. Aus Gründen, die nur die Ingenieure von Advantech kennen, lautet der JSON-Wert, um den Ausgang auf `true` zu setzen, `{"Ch":0,"En":1,"Md":0,"Stat":1,"Val":1,"PsCtn":0,"PsIV":0}`. Um ihn wieder auf `false` zu setzen, müssen wir sowohl das Feld `Stat` als auch das Feld `Val` anpassen: `{"Ch":0,"En":1,"Md":0,"Stat":0,"Val":0,"PsCtn":0,"PsIV":0}`. Der Screenshot unten zeigt die Building-Blocks-Logik, mit der wir den Ausgang umschalten:

![Peakboard-Building-Blocks-Logik, die einen digitalen Ausgang des ADAM-6051 per MQTT-Publish umschaltet](/assets/2026-05-11/peakboard-building-blocks-mqtt-toggle-digital-output.png)

## Alternative zu MQTT: Modbus

Wenn wir kein MQTT verwenden wollen - zum Beispiel, weil wir keinen MQTT-Broker im Einsatz haben - können wir stattdessen ganz einfach per Modbus/TCP mit unserem ADAM-6051 kommunizieren. Die Modbus-Registeradressen lassen sich im Modbus-Tab des Admin-Tools nachschlagen. Sehen wir uns als Beispiel den ersten Ausgangskanal an. Dort steht, dass die Ausgangskanäle bei Base 17 beginnen, wir müssen in der Peakboard-Datenquelle also die Ordinalzahl 16 adressieren (weil die Modbus-Adressierung nullbasiert ist).

![Tab Modbus Address des ADAM-6051 mit Basisadressen für Coils und Holding Register, DO status bei 0017, genutzt in Peakboard](/assets/2026-05-11/advantech-adam-6051-modbus-register-address-configuration.png)

Und so ist die entsprechende Modbus-Datenquelle im Peakboard Designer konfiguriert. Wir richten sie einfach auf die IP-Adresse unseres ADAM-Geräts und geben den Registerbereich an, den wir lesen wollen.

![Peakboard-Dialog Edit modbus data für AdamModbus mit Port 502, Funktionscode Read coils, Startadresse 16 und einem Datenpunkt](/assets/2026-05-11/peakboard-modbus-tcp-data-source-adam-6051.png)

## Ergebnis

Das Video zeigt das Endergebnis in Aktion. Schalten wir den Ausgang über MQTT um, ändert sich die Farbe des Buttons entsprechend. Das passiert, weil das ADAM-Gerät nach dem Setzen des Ausgangswerts eine neue MQTT-Nachricht mit dem aktualisierten Zustand veröffentlicht, die wiederum die bedingte Formatierung auf unserem Dashboard auslöst. Wenn sich die Farbe tatsächlich ändert, können wir also sicher sein, dass das Gerät den Befehl empfangen und bestätigt hat - eine schöne eingebaute Rückmeldeschleife.

![Demo eines Peakboard-Dashboards, das digitale Ausgänge des ADAM-6051 per MQTT mit Echtzeit-Rückmeldung umschaltet](/assets/2026-05-11/advantech-adam-6051-peakboard-mqtt-toggle-demo.gif)
