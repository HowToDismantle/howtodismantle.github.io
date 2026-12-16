---
title: "ICP DAS ET-2254 über MQTT mit Peakboard verbinden"
description: "Das ICP DAS ET-2254 ist ein digitales I/O-Modul mit 16 Kanälen und MQTT. Wir richten es ein, lesen einen Taster und schalten eine Ampel aus Peakboard."
date: 2024-08-06 12:00:00 +0200
en_url: /hardware/io-modules/icp-das-et-2254/
tags: hardware mqtt
image: /assets/2024-08-06/title.png
read_more_links:
  - name: Website des ICP DAS ET-2254 (Englisch)
    url: https://www.icpdas.com/en/product/ET-2254
downloads:
  - name: ET2254TestBoard.pbmx
    url: /assets/2024-08-06/ET2254TestBoard.pbmx
redirect_from:
  - /de/I-O-los-gehts-Den-ICP-DAS-ET-2254-mit-MQTT-und-Peakboard-entfesseln.html
permalink: /de/hardware/io-module/icp-das-et-2254/
---
Das ICP DAS ET-2254 ist ein digitales I/O-Modul mit 16 Kanälen, die als Ein- oder Ausgänge arbeiten, und es sendet und empfängt seine Zustände per [MQTT](/de/mqtt/). In diesem Artikel richten wir das Modul über seine Weboberfläche ein, lesen einen Taster als Eingang und schalten aus einer Peakboard-Anwendung eine Ampel.

[ICP DAS](https://www.icpdas.com/) ist ein taiwanesisches Unternehmen, das industrielle Komponenten für die Automatisierung vertreibt. Im heutigen Artikel sehen wir uns den [ET-2254](https://www.icpdas.com/en/product/ET-2254) genauer an: ein I/O-Modul mit 16 Kanälen, das digitale Ein- und Ausgangspins bereitstellt und eine praktische MQTT-Schnittstelle mitbringt, über die sich ganz einfach eine stabile Verbindung zu einer Peakboard-App herstellen lässt.

Die meisten Kunden nutzen den ET-2254, um Peakboard an einfache Sensoren anzubinden, etwa an physische Taster oder Lichtschranken. Auf der Ausgangsseite sehen wir oft, dass Kunden damit Ampeln ansteuern und andere binäre Dinge erledigen.

So sieht der ET-2254 aus:

![ICP-DAS-Ethernet-I/O-Modul ET-2254 mit 16 digitalen I/O-Kanälen und orangefarbenen Klemmen, genutzt mit MQTT und Peakboard](/assets/2024-08-06/010.png)

Und so sieht der Aufbau für das Beispiel aus, das wir in diesem Artikel bauen. An einem der Pins, den wir später als Eingangskanal verwenden, ist ein Taster angeschlossen.

![ICP DAS PET-2254 auf einer Hutschiene mit rotem Taster an einem Eingangskanal, der Testaufbau für die Peakboard-App](/assets/2024-08-06/015.jpg)

## Die Konfiguration

Der ET-2254 bringt eine Weboberfläche mit, über die wir das Verhalten und die Verbindungen des Geräts konfigurieren. In unserem Fall wollen wir drei Dinge erledigen:
* MQTT konfigurieren.
* Das Eingangssignal eines physischen Tasters erfassen.
* Ein Ausgangssignal senden, um eine Ampel einzuschalten.

Zuerst wechseln wir in den Tab **I/O Settings**. Dort legen wir fest, welche Pins Eingänge und welche Ausgänge sind. Für unser Beispiel teilen wir halbe-halbe auf. Wir definieren also die Pins `D0` bis `D7` als Ausgänge und den Rest als Eingänge.

![I/O Settings im ICP-DAS-Webinterface, Force DI/DO Mode 0xff00 setzt die Kanäle 8 bis 15 als Eingänge für die Peakboard-Demo](/assets/2024-08-06/020.png)

Als Nächstes wechseln wir in den Tab **MQTT** und verbinden das Gerät mit einem MQTT-Broker. Als Broker tragen wir `test.mosquitto.org` ein und als Haupt-Topic `dismantle/`. Der gesamte MQTT-Nachrichtenaustausch läuft unterhalb dieses Haupt-Topics.

![MQTT-Einstellungen des ICP DAS ET-2254 mit Broker test.mosquitto.org, Port 1883 und Main Topic dismantle/ für Peakboard](/assets/2024-08-06/030.png)

Danach wechseln wir in den Tab **DI** zu den Eingangspins. Damit jede Zustandsänderung eine MQTT-Nachricht erzeugt, aktivieren wir **State-Change-Publish** für jeden Eingangspin.

![DI-Einstellungen von ICP DAS mit State-Change Publish für DI8 bis DI15 und den Sub-Topics di08 bis di15 für Peakboard](/assets/2024-08-06/040.png)

Anschließend wechseln wir in den Tab **DO** zu den Ausgangspins. Das Gerät soll auf bestimmte Topics hören und den Zustand des Ausgangs entsprechend der empfangenen Nachricht ändern. Deshalb aktivieren wir **Subscribe** für jeden Ausgangspin.

![ICP-DAS-Einstellungen MQTT Digital Outputs mit Subscribe für DO0 bis DO7 auf den Sub-Topics do00 bis do07 für Peakboard](/assets/2024-08-06/050.png)

## Die Peakboard-Anwendung für den Eingang bauen

Die MQTT-Konfiguration ist ziemlich einfach. Wir abonnieren das Topic für den digitalen Eingang `DI08`.

![Peakboard-Dialog Edit MQTT data mit Broker test.mosquitto.org, Port 1883 und Abonnement von dismantle/di08 als di08](/assets/2024-08-06/060.png)

Im *Refreshed*-Skript prüfen wir die eingehende Nachricht.
* Ist sie `1`, hat sich der Zustand des Eingangs von "kein Signal" auf "Signal" geändert.
* Ist sie `0`, hat sich der Zustand des Eingangs von "Signal" auf "kein Signal" geändert.

Jedes Mal, wenn eine `1` übermittelt wird, erhöhen wir also unsere Zählervariable `CounterDI08` um 1.

![Peakboard-Skripteditor mit dem Refresh-Skript von di08, das die Variable CounterDI08 bei der Nachricht 1 um 1 erhöht](/assets/2024-08-06/070.png)

Als Nächstes setzen wir ein graues Symbol-Icon auf die Arbeitsfläche. Mit etwas bedingter Formatierung färben wir das Icon grün, wenn die MQTT-Nachricht `1` lautet, also wenn der Taster gedrückt oder das Eingangssignal auf "an" gesetzt ist. Andernfalls kehrt das Symbol in seinen grauen Standardzustand zurück.

![Peakboard-Regel für bedingte Formatierung färbt das Power-Icon orange, wenn di08 gleich 1 ist, neben dem Zähler DI 08](/assets/2024-08-06/080.png)

Hier das Ergebnis, wenn der physische Taster gedrückt wird und dabei die MQTT-Nachricht erzeugt. Im Video fällt auf, dass unsere Peakboard-Anwendung (rechts) deutlich schneller reagiert als die Weboberfläche (links), die etwa eine Sekunde hinterherhinkt.

![ICP-DAS-Webinterface mit DI-Kanälen neben der Peakboard-App ET-2254, Power-Icon und Zähler DI 08 reagieren auf den Taster](/assets/2024-08-06/result1.gif)

## Die Peakboard-Anwendung für den Ausgang bauen

Das Ausgangssignal auf dem Kanal `DO08` lässt sich setzen, indem wir eine Nachricht `1` oder `0` an das zuvor konfigurierte MQTT-Topic senden. Zum Ein- und Ausschalten des Kanals verwenden wir ein Toggle-Control.

Der folgende Screenshot zeigt, wie im **Toggled event** des Controls eine MQTT-Nachricht über den MQTT-Building-Block verschickt wird. Für alle LUA-Fans ist unten auch der LUA-Code zu sehen.

![Peakboard-Ereignis Toggled von ToggleDO0 sendet 1 oder 0 an das MQTT-Topic dismantle/do00, darunter der passende LUA-Code](/assets/2024-08-06/090.png)

Und hier ein Video des Ergebnisses. Rechts ist unser Toggle-Button, links der Zustand des Ausgangs, wie ihn die Weboberfläche des Geräts darstellt. Auch hier gibt es eine Verzögerung zwischen dem Senden der Nachricht und der tatsächlichen Reaktion in der Weboberfläche. Das ist aber ein reines Problem der Weboberfläche. Der eigentliche Ausgangskanal wird ohne nennenswerte Latenz entsprechend der MQTT-Nachricht geschaltet.

![Peakboard-Schalter DO 0 schaltet den ICP-DAS-Ausgang, links leuchtet die Anzeige DO0 im Webinterface rot auf](/assets/2024-08-06/result2.gif)
