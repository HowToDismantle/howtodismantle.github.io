---
title: "Alarme aus Node-RED an eine Peakboard-Anwendung senden"
description: "Node-RED kann Alarme an eine Peakboard-Anwendung schicken: Wir bereiten die Box vor, bauen einen Flow mit HTTP-Aufruf und zeigen den Alarm auf dem Bildschirm."
date: 2024-04-08 01:00:00 +0200
en_url: /data-integration/node-red/alerts/
tags: api mqtt
image: /assets/2024-04-08/title.png
read_more_links:
  - name: Node-RED unter Windows installieren (Englisch)
    url: https://nodered.org/docs/getting-started/windows
  - name: Offizielle Website von Node-RED (Englisch)
    url: https://nodered.org/
  - name: Node-RED und Peakboard integrieren - Teil I - Echtzeit-Rechner
    url: /de/datenintegration/node-red/rechner/
  - name: Node-RED und Peakboard integrieren - Teil II - Alarme an eine Peakboard-Anwendung senden
    url: /de/datenintegration/node-red/alarme/
downloads:
  - name: NodeRedAlert.pbmx
    url: /assets/2024-04-08/NodeRedAlert.pbmx
  - name: Node-RED flow used in this article
    url: /assets/2024-04-08/flow.json
redirect_from:
  - /de/Node-RED-und-Peakboard-integrieren-Teil-II-Alarme-an-eine-Peakboard-Anwendung-senden.html
permalink: /de/datenintegration/node-red/alarme/
---
Ein Node-RED-Flow kann einen Alarm an eine Peakboard-Anwendung senden, indem er die Box per HTTP aufruft, sodass Ereignisse aus Node-RED sofort auf dem Bildschirm in der Fertigung erscheinen. Im zweiten Teil unserer Reihe zu [Node-RED](/de/datenintegration/node-red/) bauen wir die Peakboard-App, bereiten die Box auf externe Aufrufe vor und legen den Flow an, der den Alarm auslöst.

In dieser zweiteiligen Artikelserie stellen wir einige Best Practices vor, um Peakboard mit Node-RED-Anwendungen zu integrieren.

Meistens läuft die Kommunikation zwischen Node-RED und der Außenwelt über MQTT oder HTTP. Wir nutzen hier HTTP:

[Teil I - Echtzeit-Rechner](/de/datenintegration/node-red/rechner/) -
Wie wir Informationen von Peakboard an Node-RED senden, dort etwas damit machen und das Ergebnis anschließend in Echtzeit weiterverarbeiten.

[Teil II - Alarme an eine Peakboard-Anwendung senden](/de/datenintegration/node-red/alarme/) -
Wie wir aus einem Node-RED-Flow einen Alarm senden und ihn in einer Peakboard-Anwendung visualisieren.

## Ziele dieses Artikels

In diesem Artikel zeigen wir, wie wir eine Nachricht von Node-RED an eine Peakboard Box senden. Das wird häufig genutzt, um einen Peakboard-Benutzer über ein Ereignis im Node-RED-Flow zu informieren.

In unserem Beispiel senden wir einen Alarm, der aus einer Meldung und einem Prioritätsfeld besteht. Die Meldung wird in der Peakboard-Anwendung angezeigt, und wenn die Priorität `A` ist, färbt sich der Hintergrund rot.

## Die Peakboard-Anwendung bauen

Als Erstes brauchen wir in der Peakboard-Anwendung eine Funktion namens `SubmitAlert`. Wir geben der Funktion zwei Parameter: `Priority` und `Message`. Außerdem müssen wir **Shared function** auswählen. Dadurch lässt sich die Funktion von außerhalb der Anwendung aufrufen, über einen HTTP-Endpunkt auf der Box.

![Peakboard-Dialog Edit function script settings für SubmitAlert mit Parametern Priority und Message als Shared function](/assets/2024-04-08/010.png)

Die Arbeitsfläche ist ziemlich einfach. Das Hauptelement ist ein Textfeld. Wir geben ihm einen Namen, damit wir es später in unserem Skript verwenden können.

![Peakboard-Designer-Bildschirm Node-RED Alert mit Textfeld N/A, aktiviertem Used in scripting und dem Namen txtAlert](/assets/2024-04-08/020.png)

Jetzt geht es in die Funktion. Die beiden Parameter stehen im Bausteinbaum auf der rechten Seite zur Verfügung. Das Skript macht Folgendes:
1. Ist der Wert von Priority gleich `A`, färben wir den Hintergrund rot. Andernfalls machen wir ihn transparent.
2. Wir weisen dem Textfeld den Wert der Meldung zu.
3. Wir geben die Meldung "Alert Processed" an den Aufrufer zurück.

![Peakboard-Funktion SubmitAlert färbt txtAlert bei Priority A rot, setzt den Text aus Message und gibt Alert Processed zurück](/assets/2024-04-08/030.png)

## Die Box vorbereiten

Später rufen wir den HTTP-Endpunkt der Shared Function auf der Box auf. Natürlich ist dieser Endpunkt mit Benutzername und Passwort geschützt, um unbefugte Aufrufe zu verhindern. Die Admin-Zugangsdaten der Box wollen wir aber auch nicht in den Node-RED-Flow schreiben.

Deshalb legen wir auf der Box einen zusätzlichen Benutzer mit sehr eingeschränkten Rechten an. Das geht im Bereich **User and roles** der Box-Administration.

![Peakboard-Box-Einstellungen Users and roles mit zusätzlichem Benutzer in der Rolle App User, nur mit Read data und Write data](/assets/2024-04-08/035.png)

## Den Flow bauen

Der folgende Screenshot zeigt den Node-RED-Flow. So funktioniert er:
1. Ein manueller Startpunkt löst den Flow aus (nur ein Klick, schließlich ist es nur eine Demo).
2. Ein Template-Node erzeugt den JSON-Body.
3. Ein `HTTP Request`-Node sendet die Anfrage mit dem JSON-Body.

Außerdem fügen wir Debug-Nodes hinzu, damit wir den Ablauf bei der Ausführung im Debug-Fenster verfolgen können.

![Node-RED-Flow für Alarme an Peakboard mit Inject Trigger Alert, Template Create JSon, Send http Request und Debug-Knoten](/assets/2024-04-08/040.png)

Sehen wir uns den Template-Node an. Das hier gebaute JSON muss die Parameter an unsere Shared Function von vorhin übergeben.

![Node-RED-Template-Knoten Create JSon mit Priority A und Message Help! The printer is on fire! für die Peakboard-Funktion](/assets/2024-04-08/050.png)

Der knifflige Teil ist der `HTTP Request`-Node. Folgendes ist zu tun:
1. Die URL zum Endpunkt der Shared Function auf der Box eintragen.
2. Die Zugangsdaten des Benutzers eintragen, den wir vorhin angelegt haben.
3. Einen Header `Content-Type` hinzufügen und auf `application/json` setzen, damit der Webserver der Box weiß, was er damit anfangen soll.

![Node-RED-Knoten Edit http request sendet per POST an die SubmitAlert-URL der Peakboard Box mit Basic Auth und Content-Type](/assets/2024-04-08/060.png)

## Action!

So sieht der Flow bei der Ausführung aus. Wir prüfen die Log-Meldungen auf der rechten Seite. Sie zeigen das JSON und, noch wichtiger, was die Box zurückgibt. Der String "Alert processed" stammt aus der Shared Function in Peakboard.

![Node-RED-Flow nach der Ausführung, Debug-Meldungen zeigen das Alarm-JSON und die Antwort Alert Processed der Peakboard Box](/assets/2024-04-08/070.png)

Und so sieht das Ergebnis in der Peakboard-Anwendung aus. Der Alarm wird angezeigt, und wegen der Priorität `A` ist der Hintergrund rot.

![Peakboard-Bildschirm Node-RED Alert zeigt die Meldung Help! The printer is on fire! auf rotem Hintergrund für Priorität A](/assets/2024-04-08/080.png)
