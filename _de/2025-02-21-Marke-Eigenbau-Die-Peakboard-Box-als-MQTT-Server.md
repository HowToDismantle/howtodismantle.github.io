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
permalink: /de/mqtt/mqtt-broker/
---
Ein MQTT-Broker ist der zentrale Server, der alle Nachrichten der sendenden Clients annimmt und an alle Clients weiterleitet, die das passende Topic abonniert haben, sodass sich Sender und Empfänger nicht kennen müssen. Mit der Erweiterung MQTT Server betreibt eine Peakboard Box einen solchen Broker selbst und spart in kleinen Szenarien mit wenigen Sensoren einen eigenen Server. Das Protokoll selbst erklärt unser [Überblick zu MQTT](/de/mqtt/).

In diesem Blog haben wir schon viele Projekte vorgestellt, die MQTT für die Kommunikation zwischen Peakboard-Anwendungen, Sensoren und anderen Hardware- und Software-Komponenten nutzen. MQTT ist eine angenehm einfache Möglichkeit, all diese Komponenten miteinander zu verbinden. Vor allem deshalb, weil sie sich gegenseitig gar nicht "kennen" müssen. Sie schicken ihre Nachrichten einfach an einen MQTT-Broker oder abonnieren Nachrichten vom Broker.

Der Nachteil von MQTT: Wir brauchen einen MQTT-Broker. Selbst wenn es nur einen einzigen Sensor und eine einzige Peakboard-Anwendung gibt, benötigen wir also einen zusätzlichen Server, über den die MQTT-Nachrichten ausgetauscht werden.

In diesem Artikel sehen wir uns einen einfachen Weg an, eine Peakboard Box in einen voll funktionsfähigen MQTT-Broker zu verwandeln. In einem einfachen Szenario mit einem Sensor und einer Peakboard-Anwendung ist dann kein zusätzlicher Server nötig. Die Sensoren verbinden sich direkt mit einer Peakboard Box, die einen MQTT-Broker-Endpunkt bereitstellt. So sparen wir uns die Einrichtung eines separaten MQTT-Servers.

Werden die Szenarien komplexer (z. B. 5 Sensoren und mehrere Boxen mit Nachrichtenaustausch in beide Richtungen), müssen wir sorgfältig prüfen, ob dieser Ansatz noch sinnvoll ist. Für eine gute, robuste Architektur kann es besser sein, wieder auf den klassischen, separaten MQTT-Server zu setzen, statt sich auf eine einzelne Box zu verlassen.

## Die MQTT Server Extension installieren und verwenden

Um neben der Peakboard-Anwendung einen MQTT-Broker einzurichten, verwenden wir die MQTT Server Extension. Sie lässt sich direkt aus dem Extension-Bereich installieren, wenn wir eine neue Datenquelle anlegen:

![Installation der MQTT Server Extension beim Anlegen einer neuen Datenquelle](/assets/2025-02-21/010.png)

Der MQTT-Server muss nur wissen, auf welchem Port er auf eingehende Verbindungen lauschen soll; standardmäßig ist das 1883. Um die Konfiguration abzuschließen, klicken wir auf den Reload-Button. Über die Ausgabe der Datenquelle lässt sich der aktuelle Zustand des Servers anzeigen: `Init` oder `Running`.

![Konfiguration der MQTT-Server-Datenquelle mit Port und Status](/assets/2025-02-21/020.png)

Der Server braucht einen Startbefehl, um den Endpunkt für externe Verbindungen zu öffnen. Deshalb richten wir einen Timer ein, der genau einmal läuft. Dieses Timer-Ereignis ruft die Funktion `start` der MQTT-Server-Datenquelle auf.

![Timer-Ereignis, das die Funktion start der MQTT-Server-Datenquelle aufruft](/assets/2025-02-21/030.png)

Wenn Peakboard zum ersten Mal versucht, einen TCP/IP-Port nach außen zu öffnen, meldet sich die Windows-Firewall. Dort muss Peakboard das Öffnen des Ports erlaubt werden:

![Meldung der Windows-Firewall beim ersten Öffnen des Ports](/assets/2025-02-21/040.png)

## Einen Button zum Senden von MQTT-Nachrichten konfigurieren

Als MQTT-fähigen Beispielsensor verwenden wir einen [Shelly Button](/de/mqtt/mqtt-button/). Bei jedem Druck auf den Button wird ein JSON-String an den zugeordneten MQTT-Broker gesendet. In unserem Beispiel ist der MQTT-Broker die Peakboard Box. Deshalb tragen wir die IP-Adresse der Box im Feld **Server** der Weboberfläche des Shelly Buttons ein.

![Weboberfläche des Shelly Buttons mit der IP-Adresse der Box im Feld Server](/assets/2025-02-21/050.png)

## Die Peakboard-Anwendung bauen

Für die MQTT-Datenquelle wählen wir `localhost` als Adresse des MQTT-Brokers. Solange die Peakboard-Anwendung läuft, ist der Broker also immer unter `localhost` erreichbar. Außerdem abonnieren wir den MQTT-Knoten, an den der Shelly Button seine Ereignisse sendet.

![MQTT-Datenquelle mit localhost als Broker-Adresse und abonniertem Knoten](/assets/2025-02-21/060.png)

Der Rest der Anwendung zeigt den aktuellen Status des MQTT-Servers und den JSON-String an, den der Button gesendet hat.

![Aufbau der Anwendung mit Serverstatus und JSON-String](/assets/2025-02-21/070.png)

## Ergebnis und Fazit

Der folgende Screenshot zeigt das Ergebnis nach einem Druck auf den Button. Wie im JSON-String zu sehen ist, lautet der Typ `S`. Das bedeutet, dass der Button nur einmal kurz gedrückt wurde.

![Ergebnis nach einem Druck auf den Button](/assets/2025-02-21/080.png)
