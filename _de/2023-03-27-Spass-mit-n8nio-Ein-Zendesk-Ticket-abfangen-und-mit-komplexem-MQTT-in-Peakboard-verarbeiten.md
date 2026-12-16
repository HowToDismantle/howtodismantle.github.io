---
title: "n8n und MQTT mit Peakboard am Beispiel von Zendesk-Tickets"
description: "n8n und MQTT: Ein n8n-Workflow fängt neue Zendesk-Tickets ab und schickt sie per MQTT weiter. Peakboard liest die Felder per Datenpfad aus dem komplexen JSON."
date: 2023-03-27 12:00:00 +0200
en_url: /mqtt/n8n-mqtt/
tags: mqtt tutorial
image: /assets/2023-03-27/title.png
redirect_from:
  - /de/Spass-mit-n8nio-Ein-Zendesk-Ticket-abfangen-und-mit-komplexem-MQTT-in-Peakboard-verarbeiten.html
permalink: /de/mqtt/n8n-mqtt/
---
n8n übergibt jedes Ergebnis eines Workflows an [MQTT](/de/mqtt/): In diesem Beispiel fängt ein n8n-Workflow jedes neue Zendesk-Ticket ab, holt die Details und veröffentlicht das komplette Ticket als JSON auf einem [Broker](/de/mqtt/mqtt-broker/), wo eine Peakboard-Anwendung das Topic abonniert und Absender, Betreff und Beschreibung über Datenpfade ausliest.

Dieser Artikel kombiniert mehrere Technologien und erklärt, wie wir sie einsetzen. Das Ziel: Jedes Mal, wenn in Zendesk ein Ticket angelegt wird, soll es an ein Peakboard-Ankündigungsboard geschickt werden, das die Betrachter über das neue Ticket informiert. Mit Hilfe von [n8n.io](http://8n8.io) sind dafür folgende Schritte nötig:

1. Der n8n-Workflow überwacht den Zendesk-Posteingang und wird jedes Mal ausgelöst, wenn ein neues Ticket eingeht.
2. Mit der Ticketnummer aus dem Trigger werden zusätzliche Informationen aus Zendesk abgefragt.
3. Das Zendesk-Ticket wird als Ganzes an einen MQTT-Broker gesendet.
4. Peakboard abonniert den MQTT-Node und holt sich die benötigten Informationen aus dem komplexen Zendesk-JSON-String.

Wer dieses Tutorial nachbauen möchte, kann eine Testversion von n8n.io nutzen. Neben dem n8n.io-Konto ist außerdem Administratorzugriff auf das Zendesk-Konto nötig. Dort holen wir uns in den Einstellungen einen API-Schlüssel. Diesen API-Schlüssel brauchen wir, um von n8n.io aus auf die Zendesk-Daten zuzugreifen.

Hier ist der Workflow, den wir in n8n.io bauen. Der erste Trigger ist das Anlegen eines Zendesk-Tickets. Dann werden zusätzliche Informationen aus Zendesk abgefragt. Zum Schluss wird das Ticket an MQTT gesendet:

![n8n-Workflow mit den Knoten Zendesk Trigger, Get Details und Send MQTT, der neue Tickets an ein Peakboard-Dashboard gibt](/assets/2023-03-27/010.png)

## Den Workflow in n8n.io bauen

Dieser Screenshot zeigt, wie der Trigger konfiguriert ist. Wir hinterlegen den API-Schlüssel und verbinden n8n.io mit Zendesk. Dann definieren wir den Trigger. In unserem Fall lassen wir ihn einfach jedes Mal auslösen, wenn sich der Status des Tickets ändert. Für den Einsatz in der Praxis lässt er sich an die eigenen Anforderungen anpassen. Wie zu sehen ist, liefert der Trigger nur die Ticketnummer, sonst nichts.

![Knoten Zendesk Trigger in n8n, der bei einer Statusänderung eines Tickets auslöst und die Ticket-ID für Peakboard liefert](/assets/2023-03-27/030.png)

Im nächsten Schritt verwenden wir eine zweite Zendesk-Funktion, um die Details des Tickets zu holen. Der Screenshot zeigt, dass der JSON-String mit der Ticketnummer die Eingabe ist. Die Ticketnummer wird an Zendesk gesendet, und der Rückgabewert ist ein komplexer JSON-String, der alle Informationen zum Ticket enthält, die wir brauchen (z. B. Betreff, Absender usw.).

![Knoten Get Details in n8n nimmt die Ticket-ID und liefert das vollständige Zendesk-Ticket als JSON mit Betreff für Peakboard](/assets/2023-03-27/035.png)

Im letzten Schritt senden wir den gesamten JSON-String ohne jede Änderung an einen MQTT-Broker. In unserem Fall nutzen wir den öffentlichen Broker test.mosquitto.org, sodass kein Aufwand mit der Authentifizierung entsteht.

![Knoten Send MQTT in n8n veröffentlicht das gesamte Zendesk-Ticket als JSON auf dem Topic /Dismantle/ für die Peakboard-App](/assets/2023-03-27/040.png)

## Das Board bauen und die MQTT-Nachricht verarbeiten

Auf der Peakboard-Seite nutzen wir einfach eine normale MQTT-Datenquelle, um die Nodes vom Broker abzufangen. Wie im Screenshot zu sehen, verwenden wir Datenpfade, um die gewünschten Informationen aus dem komplexen JSON-String zu holen. In unserem Fall sind das Absender, Betreff und Beschreibung. Der Name des Absenders liegt hinter einem noch komplizierteren Pfad, der mehrere Hierarchieebenen tief in den JSON-String hinabführt.

![Peakboard-MQTT-Datenquelle mit Datenpfaden für Betreff, Beschreibung und Absender, der MQTT Tester zeigt ein Ticket](/assets/2023-03-27/050.png)

Jetzt kommt der einfache Teil. Auf dem Canvas platzieren wir eine Kachel, die Absender, Betreff und Beschreibung anzeigt, indem wir sie direkt mit der Datenquelle verknüpfen.

![Peakboard-Designer mit Incoming Ticket Alert, Text gebunden an Betreff, Absender und Beschreibung aus der MQTT-Quelle](/assets/2023-03-27/060.png)

## Live-Test

Bevor wir den ganzen Prozess testen, muss der n8n.io-Workflow laufen, entweder als `active` oder im Debug-Modus. Außerdem muss das Board mindestens im Vorschaumodus laufen. Dann können wir eine E-Mail an das Zendesk-Konto schicken und zusehen, wie das Ticket automatisch seinen Weg auf das Board findet. Wunderbar!

![Test-E-Mail zu einem Spülmaschinenproblem an die Zendesk-Supportadresse, die ein Ticket für das Peakboard-Board erzeugt](/assets/2023-03-27/100.png)
![Peakboard-Board zeigt den Incoming Ticket Alert mit dem Spülmaschinen-Ticket, Zeilenumbrüche erscheinen noch als \n](/assets/2023-03-27/110.png)

PS: Wie im letzten Screenshot zu sehen ist, werden die Zeilenumbrüche nicht richtig verarbeitet. Darum kümmern wir uns in einem anderen Artikel :-)
