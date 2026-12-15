---
title: "MQTT-Broker erklärt und auf der Peakboard Box betrieben"
description: "Was ein MQTT-Broker ist, warum MQTT einen braucht und wie die Erweiterung MQTT Server die Peakboard Box zum Broker macht, ganz ohne zusätzlichen Server."
date: 2025-02-21 00:00:00 +0000
en_url: /mqtt/mqtt-broker/
tags: mqtt
image: /assets/2025-02-21/title.png
image_header: /assets/2025-02-21/title_landscape.png
read_more_links:
  - name: MQTT-Server-Extension (Englisch)
    url: https://templates.peakboard.com/extensions/MQTT-Server/index
  - name: Artikel rund um MQTT
    url: /de/mqtt/
downloads:
  - name: MQTTDIY.pbmx
    url: /assets/2025-02-21/MQTTDIY.pbmx
redirect_from:
  - /de/Marke-Eigenbau-Die-Peakboard-Box-als-MQTT-Server.html
faq:
  - q: Kann man MQTT ohne Broker nutzen?
    a: "Nein. MQTT baut auf Publish und Subscribe auf, und jede Nachricht läuft über einen Broker, der sie an die Abonnenten ihres Topics weiterleitet. Clients verbinden sich nie direkt miteinander, deshalb braucht selbst ein Aufbau mit einem Sensor und einer Anwendung einen Broker, der aber auch auf einer Peakboard Box mit der MQTT Server Extension laufen kann."
  - q: Was kostet ein MQTT-Broker?
    a: "Open-Source-Broker wie Eclipse Mosquitto, die Open-Source-Edition von EMQX und die Community-Edition von HiveMQ kosten nichts und laufen auf eigener Hardware. Kosten entstehen für Enterprise-Editionen mit Support und Clustering oder für gehostete Cloud-Broker, die meist nach Verbindungen oder Nachrichtenvolumen abrechnen."
  - q: Welcher MQTT-Broker ist der beste?
    a: "Das hängt von der Größe der Installation ab. Für einzelne Server und kleine bis mittlere Installationen ist Eclipse Mosquitto eine bewährte, schlanke Wahl, für große Installationen im Cluster kommen EMQX oder HiveMQ in Frage, und für wenige Sensoren reicht eine Peakboard Box mit der MQTT Server Extension."
permalink: /de/mqtt/mqtt-broker/
---
Ein MQTT-Broker ist der zentrale Server, der alle Nachrichten der sendenden Clients annimmt und an alle Clients weiterleitet, die das passende Topic abonniert haben, sodass sich Sender und Empfänger nicht kennen müssen. Mit der Erweiterung MQTT Server betreibt eine Peakboard Box einen solchen Broker selbst und spart in kleinen Szenarien mit wenigen Sensoren einen eigenen Server. Das Protokoll selbst erklärt unser [Überblick zu MQTT](/de/mqtt/).

**Kurz gefasst**

- Ein MQTT-Broker, auch MQTT-Server genannt, nimmt jede veröffentlichte Nachricht an und leitet sie an alle Clients weiter, die ihr Topic abonniert haben.
- MQTT braucht immer einen Broker, weil Clients nie direkt miteinander sprechen.
- Open-Source-Broker wie Eclipse Mosquitto sind kostenlos, und es gibt öffentliche Test-Broker, für den Produktivbetrieb braucht es aber einen eigenen, abgesicherten Broker.
- Mit der MQTT Server Extension betreibt eine Peakboard Box selbst einen Broker und spart so in kleinen Aufbauten einen eigenen Server.

In diesem Blog haben wir schon viele Projekte vorgestellt, die MQTT für die Kommunikation zwischen Peakboard-Anwendungen, Sensoren und anderen Hardware- und Software-Komponenten nutzen. MQTT ist eine angenehm einfache Möglichkeit, all diese Komponenten miteinander zu verbinden. Vor allem deshalb, weil sie sich gegenseitig gar nicht "kennen" müssen. Sie schicken ihre Nachrichten einfach an einen MQTT-Broker oder abonnieren Nachrichten vom Broker.

Der Nachteil von MQTT: Wir brauchen einen MQTT-Broker. Selbst wenn es nur einen einzigen Sensor und eine einzige Peakboard-Anwendung gibt, benötigen wir also einen zusätzlichen Server, über den die MQTT-Nachrichten ausgetauscht werden.

In diesem Artikel sehen wir uns einen einfachen Weg an, eine Peakboard Box in einen voll funktionsfähigen MQTT-Broker zu verwandeln. In einem einfachen Szenario mit einem Sensor und einer Peakboard-Anwendung ist dann kein zusätzlicher Server nötig. Die Sensoren verbinden sich direkt mit einer Peakboard Box, die einen MQTT-Broker-Endpunkt bereitstellt. So sparen wir uns die Einrichtung eines separaten MQTT-Servers.

Werden die Szenarien komplexer (z. B. 5 Sensoren und mehrere Boxen mit Nachrichtenaustausch in beide Richtungen), müssen wir sorgfältig prüfen, ob dieser Ansatz noch sinnvoll ist. Für eine gute, robuste Architektur kann es besser sein, wieder auf den klassischen, separaten MQTT-Server zu setzen, statt sich auf eine einzelne Box zu verlassen.

## Was ist ein MQTT-Broker?

Ein MQTT-Broker, auch MQTT-Server genannt, ist die Zentrale jeder MQTT-Installation. MQTT arbeitet nach dem Prinzip Publish und Subscribe: Clients wie Sensoren, Maschinen oder Peakboard-Anwendungen schicken sich Nachrichten nie direkt. Ein Client veröffentlicht eine Nachricht unter einem Topic beim Broker, und der Broker leitet sie an jeden Client weiter, der dieses Topic abonniert hat. Sender und Empfänger müssen nur den Broker kennen, nicht einander.

Neben dem Weiterleiten übernimmt der Broker noch einige weitere Aufgaben:

- **Quality of Service:** Er bestätigt Nachrichten gemäß QoS-Stufe 0, 1 oder 2 und sendet sie bei Bedarf erneut.
- **Retained Messages:** Er hält die letzte Nachricht eines Topics vor und gibt sie jedem neuen Abonnenten sofort weiter.
- **Last Will:** Er veröffentlicht eine vorher festgelegte Nachricht, wenn ein Client unerwartet die Verbindung verliert, etwa um anzuzeigen, dass eine Maschine offline ist.
- **Sicherheit:** Er prüft Benutzernamen und Passwörter oder Client-Zertifikate und legt fest, welcher Client welche Topics lesen oder schreiben darf.

Standardmäßig lauschen Broker auf Port 1883 für unverschlüsselte Verbindungen und auf Port 8883 für Verbindungen mit TLS.

## Verbreitete MQTT-Broker im Vergleich

Es gibt viele MQTT-Broker, von kleinen Open-Source-Servern bis zu Enterprise-Plattformen im Cluster:

| Broker | Art | Typischer Einsatz |
|---|---|---|
| Eclipse Mosquitto | Open Source, schlank | Einzelner Server oder Raspberry Pi, Testaufbauten und kleine bis mittlere Installationen |
| EMQX | Open-Source-Edition und kommerzielle Enterprise-Edition | Große Installationen im Cluster mit vielen Verbindungen |
| HiveMQ | Open-Source-Community-Edition, kommerzielle Enterprise-Edition und Cloud-Dienst | Industrielle und unternehmensweite Installationen |
| Peakboard Box mit der MQTT Server Extension | Extension für die Peakboard-Runtime | Wenige Sensoren und eine Peakboard-Anwendung, ohne eigenen Server |

Für den Produktivbetrieb ist ein eigener Broker wie Mosquitto auf einem eigenen Server die übliche Wahl. Der Rest dieses Artikels zeigt den kleinsten möglichen Aufbau: eine Peakboard Box, die den Broker selbst betreibt.

## Die MQTT Server Extension installieren und verwenden

Um neben der Peakboard-Anwendung einen MQTT-Broker einzurichten, verwenden wir die MQTT Server Extension. Sie lässt sich direkt aus dem Extension-Bereich installieren, wenn wir eine neue Datenquelle anlegen:

![Dialog Datenquelle hinzufügen im Peakboard Designer mit markierter MQTT Server Extension in der Liste der Extensions](/assets/2025-02-21/010.png)

Der MQTT-Server muss nur wissen, auf welchem Port er auf eingehende Verbindungen lauschen soll; standardmäßig ist das 1883. Um die Konfiguration abzuschließen, klicken wir auf den Reload-Button. Über die Ausgabe der Datenquelle lässt sich der aktuelle Zustand des Servers anzeigen: `Init` oder `Running`.

![Peakboard-Datenquelle MQTT Server mit Port 1883 in den Eigenschaften und dem Serverstatus Init in der Vorschau](/assets/2025-02-21/020.png)

Der Server braucht einen Startbefehl, um den Endpunkt für externe Verbindungen zu öffnen. Deshalb richten wir einen Timer ein, der genau einmal läuft. Dieses Timer-Ereignis ruft die Funktion `start` der MQTT-Server-Datenquelle auf.

![Peakboard-Timer-Skript, das einmal läuft und mit Bausteinen die Funktion start der MQTT-Server-Datenquelle aufruft](/assets/2025-02-21/030.png)

Wenn Peakboard zum ersten Mal versucht, einen TCP/IP-Port nach außen zu öffnen, meldet sich die Windows-Firewall. Dort muss Peakboard das Öffnen des Ports erlaubt werden:

![Warnung der Windows Defender Firewall, die den Peakboard-ExtensionKit-Prozess den MQTT-Port auf der Box öffnen lässt](/assets/2025-02-21/040.png)

## Einen Button zum Senden von MQTT-Nachrichten konfigurieren

Als MQTT-fähigen Beispielsensor verwenden wir einen [Shelly Button](/de/mqtt/mqtt-button/). Bei jedem Druck auf den Button wird ein JSON-String an den zugeordneten MQTT-Broker gesendet. In unserem Beispiel ist der MQTT-Broker die Peakboard Box. Deshalb tragen wir die IP-Adresse der Box im Feld **Server** der Weboberfläche des Shelly Buttons ein.

![Weboberfläche des Shelly Buttons mit aktiviertem MQTT und der IP-Adresse der Peakboard Box als Server auf Port 1883](/assets/2025-02-21/050.png)

## Die Peakboard-Anwendung bauen

Für die MQTT-Datenquelle wählen wir `localhost` als Adresse des MQTT-Brokers. Solange die Peakboard-Anwendung läuft, ist der Broker also immer unter `localhost` erreichbar. Außerdem abonnieren wir den MQTT-Knoten, an den der Shelly Button seine Ereignisse sendet.

![Peakboard-MQTT-Datenquelle mit localhost als Broker und einem Abonnement auf das Input-Event-Topic des Shelly Buttons](/assets/2025-02-21/060.png)

Der Rest der Anwendung zeigt den aktuellen Status des MQTT-Servers und den JSON-String an, den der Button gesendet hat.

![Peakboard-Designer-Screen des Test-Cockpits mit dem Status des MQTT-Servers und der letzten Nachricht des Buttons](/assets/2025-02-21/070.png)

## Ergebnis und Fazit

Der folgende Screenshot zeigt das Ergebnis nach einem Druck auf den Button. Wie im JSON-String zu sehen ist, lautet der Typ `S`. Das bedeutet, dass der Button nur einmal kurz gedrückt wurde.

![Peakboard-Test-Cockpit nach einem Tastendruck mit laufendem MQTT-Server und dem JSON-Ereignis S des Shelly Buttons](/assets/2025-02-21/080.png)

## Weitere Artikel zu MQTT

Der [Shelly Button1](/de/mqtt/mqtt-button/) aus diesem Beispiel hat einen eigenen Artikel, und wie sich MQTT-Nachrichten dauerhaft speichern lassen, zeigt [MQTT-Nachrichten mit Hub Flows historisieren](/de/peakboard-hub/hub-flows/mqtt-nachrichten-historisieren/). Was MQTT ist und welche Artikel es behandeln, sammelt unsere Seite zu [MQTT](/de/mqtt/), und die MQTT-Datenquelle selbst beschreibt die [MQTT-Seite von Peakboard](https://www.peakboard.com/datenanbindung/mqtt).
