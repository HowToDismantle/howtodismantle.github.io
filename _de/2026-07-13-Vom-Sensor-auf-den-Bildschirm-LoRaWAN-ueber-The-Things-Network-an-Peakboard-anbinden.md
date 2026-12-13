---
title: "LoRaWAN-Sensoren über The Things Network in Peakboard anzeigen"
seo_title: "LoRaWAN-Sensoren über The Things Network in Peakboard"
description: "LoRaWAN überträgt kleine Sensordaten über Kilometer. Wir melden einen Sensor im The Things Network an und empfangen seine Werte per MQTT in Peakboard."
date: 2026-07-13 00:00:00 +0200
en_url: /hardware/lorawan-the-things-network/
tags: hardware mqtt
image: /assets/2026-07-13/title.png
image_header: /assets/2026-07-13/title.png
bg_alternative: true
read_more_links:
  - name: I/O, los geht's - Advantech ADAM-6051
    url: /de/hardware/io-module/adam-6051/
  - name: Peakboard trifft BACnet - Erste Schritte in der Gebäudeautomation
    url: /de/hardware/bacnet/
  - name: Artikel rund um Hardware
    url: /de/hardware/
  - name: Einfache Einrichtung von Konto, Application und End Device bei The Things Network (Englisch)
    url: https://medium.com/@androidcrypto/easy-setup-of-an-account-application-and-end-device-on-the-things-network-ttn-219816a6caf3
  - name: The Things Network (Englisch)
    url: https://www.thethingsnetwork.org/
  - name: Abdeckungskarte von The Things Network (Englisch)
    url: https://ttnmapper.org/heatmap/
downloads:
  - name: LoranTemperatureSensor.pbmx
    url: /assets/2026-07-13/LoranTemperatureSensor.pbmx
redirect_from:
  - /de/Vom-Sensor-auf-den-Bildschirm-LoRaWAN-ueber-The-Things-Network-an-Peakboard-anbinden.html
permalink: /de/hardware/lorawan-the-things-network/
---
LoRaWAN ist ein stromsparendes Funkprotokoll, das kleine Mengen Sensordaten über mehrere Kilometer überträgt, mit Batterien, die jahrelang halten, und The Things Network ist ein offenes Community-Netz, das diese Nachrichten empfängt und weiterleitet, zum Beispiel per [MQTT](/de/mqtt/). In diesem Artikel melden wir einen Sensor im The Things Network an und zeigen seine dekodierten Werte in einer Peakboard-Anwendung.

Bevor wir auch nur ein Stück Peakboard anfassen, klären wir kurz, womit wir es eigentlich zu tun haben. **LoRaWAN** (Long Range Wide Area Network) ist ein stromsparendes Funkprotokoll für kleine Datenmengen über sehr große Entfernungen, im offenen Gelände manchmal mehrere Kilometer. Die Funkmodule sind günstig, die Batterien halten jahrelang, und die Datenraten sind für heutige Verhältnisse winzig. Genau diese Kombination wollen wir für Sensoren im Lager, an einer abgelegenen Maschine, auf einem Parkplatz oder überall dort, wo ein Kabel zu ziehen oder sich auf WLAN zu verlassen unpraktisch ist.

**The Things Network** (TTN) ist ein von der Community getragenes, offen zugängliches LoRaWAN-Netz. Statt eigene Gateways aufzubauen und zu betreiben, können wir vorhandene Community-Gateways nutzen und die Infrastruktur von TTN den Netzwerkserver, die Authentifizierung und das Routing der Nachrichten für uns übernehmen lassen. Jeder Sensor, den wir registrieren, lebt in einer Application auf TTN, und TTN leitet die dekodierten Payloads dorthin weiter, wo wir sie haben wollen, unter anderem per MQTT. Genau diese Brücke werden wir hier nutzen.

In diesem Artikel zeigen wir, wie wir einen Sensor mit The Things Network verbinden und den daraus entstehenden Datenstrom in Peakboard integrieren. Als Beispielgerät verwenden wir den Dragino LHT65SE3, einen LoRaWAN-Temperatur- und Feuchtesensor mit externem Fühler. Das Onboarding auf TTN behandeln wir hier bewusst nicht im Detail, weil jemand anderes dazu bereits eine sehr gründliche Anleitung geschrieben hat. Falls uns noch ein Konto, eine Application oder ein registriertes End Device fehlt, ist der [verlinkte Medium-Artikel](https://medium.com/@androidcrypto/easy-setup-of-an-account-application-and-end-device-on-the-things-network-ttn-219816a6caf3) oben in diesem Beitrag der beste Einstieg. Sobald dieser Teil steht, können wir die Daten in Peakboard holen.

## Das Gerät mit TTN ins Gespräch bringen

Sobald der Dragino LHT65SE3 als End Device bei The Things Network registriert ist, ist die Geräteübersicht in der TTN-Konsole die erste Anlaufstelle, um zu prüfen, ob alles in Ordnung ist. Ein korrekt hinzugefügtes Gerät zeigt einen grünen "last seen"-Indikator, Basisinformationen wie die EUIs und den gewählten Frequenzplan und, am wichtigsten, rechts einen Block "Latest decoded payload" mit echten Werten. In unserem Fall sehen wir bereits eingehende Temperatur- und Feuchtewerte, die Funkseite der Kette macht also ihren Job.

![Geräteübersicht in The Things Network für den Dragino LHT65SE3 mit dem zuletzt dekodierten Payload, der Temperatur- und Feuchtewerte zeigt](/assets/2026-07-13/the-things-network-end-device-overview-temperature-humidity-sensor.png)

Ein wichtiger Teil passiert allerdings nicht automatisch: TTN empfängt den Uplink als Folge roher Hex-Bytes, und irgendjemand muss TTN sagen, wie diese Bytes als Temperatur, Feuchte, Batteriespannung und so weiter zu interpretieren sind. Dieser Jemand ist der Payload Formatter. Für Dragino-Geräte müssen wir ihn nicht selbst schreiben. Dragino veröffentlicht auf seiner [Website](https://www.dragino.com/) fertige JavaScript-Decoder für jedes Produkt. Wir kopieren also einfach das Snippet für den LHT65SE3, wechseln in TTN auf den Tab "Payload formatters" des Geräts, stellen den Formatter-Typ auf "Custom Javascript formatter" um und fügen den Code ein. Der Screenshot unten zeigt den eingerichteten Formatter mit dem Anfang der Funktion `decodeUplink` und der Zuordnung der Sensortypen, die aus den Bytes die gut lesbaren Feldnamen macht, die wir später in Peakboard auslesen.

![Tab Payload formatter in The Things Network mit der eingefügten Custom-JavaScript-Funktion decodeUplink von Dragino](/assets/2026-07-13/the-things-network-payload-formatter-custom-javascript-decode-uplink.png)

Ab jetzt wird jeder Uplink, der bei TTN ankommt, automatisch in ein sauberes JSON-Objekt dekodiert. Genau dieses Format wollen wir haben, bevor wir die TTN-Welt verlassen und zu Peakboard wechseln.

## Die Daten per REST in Peakboard holen

Es gibt zwei grundlegend verschiedene Wege, TTN-Daten in eine Peakboard-Anwendung zu bringen, und wir sehen uns zuerst den einfacheren an: einen schlichten REST-Aufruf gegen die Storage-API von TTN. Der Vorteil dieses Ansatzes ist, dass er auf Abruf funktioniert. Peakboard fragt, TTN antwortet, fertig. Der Nachteil ist, dass wir immer nur die zum Zeitpunkt der Anfrage zuletzt gespeicherte Nachricht sehen und keinen Live-Stream.

Bevor wir irgendetwas abfragen können, müssen wir TTN mitteilen, dass es sich die Uplinks überhaupt merken soll. Im Auslieferungszustand leitet TTN eingehende Nachrichten zwar fleißig weiter, speichert sie aber nicht. Wir gehen in die Einstellungen der Application, öffnen "Message storage" und schalten den Schalter "Activate message storage" ein. Ab diesem Moment landet jeder Uplink in einer persistenten Datenbank, die wir später abfragen können. Der Screenshot unten zeigt den aktivierten Schalter, unten auf der Seite sind bereits einige gespeicherte Nachrichten zu sehen.

![Seite Message storage in The Things Network mit eingeschaltetem Aktivierungsschalter und darunter aufgelisteten gespeicherten Uplink-Nachrichten](/assets/2026-07-13/the-things-network-message-storage-activated-with-stored-uplink-messages.png)

Die zweite Voraussetzung ist ein API-Key. TTN schützt die Storage-API mit Bearer-Tokens. Wir gehen also in derselben Application auf "API keys", klicken auf "Add API key" und legen einen Key mit Lesezugriff auf den Traffic der Application an. Das Token kopieren wir sofort an einen sicheren Ort, weil TTN es nur ein einziges Mal anzeigt.

![Liste der API-Keys einer Application in The Things Network mit hervorgehobenem Button Add API key](/assets/2026-07-13/the-things-network-application-api-keys-list-with-add-api-key-button.png)

Mit aktiviertem Message Storage und dem API-Key in der Hand ist der eigentliche Aufruf ein einfacher HTTPS-GET gegen:

{% highlight text %}
https://eu1.cloud.thethings.network/api/v3/as/applications/my-dismantle-application/devices/temp01/packages/storage/uplink_message?limit=1&order=-received_at
{% endhighlight %}

Die Query-Parameter `limit=1` und `order=-received_at` sorgen dafür, dass wir nur den einen, neuesten Uplink bekommen und nicht die gesamte Historie. In Peakboard richten wir das als ganz normale URL/JSON-Datenquelle ein: Basis-URL `https://eu1.cloud.thethings.network`, der Pfad von oben, GET und als Authentifizierungstyp Bearer mit dem eben erstellten API-Key. Der interessante Teil ist der JSON-Pfad: Wir lassen Peakboard auf `result.uplink_message.decoded_payload` zeigen, also genau dorthin, wo der vorhin konfigurierte Formatter die gut lesbaren Feldnamen hineinschreibt. Die Vorschau rechts bestätigt, dass wir eine aufgeräumte kleine Tabelle mit den Spalten `BatV`, `Ext_sensor`, `Hum_SHT` und `TempC_DS` zurückbekommen, die sich an jedes beliebige Control auf einem Screen binden lässt.

![JSON-Datenquelle im Peakboard Designer, die mit Bearer-Token-Authentifizierung auf die TTN-Storage-API zeigt, mit dem JSON-Pfad result.uplink_message.decoded_payload](/assets/2026-07-13/peakboard-designer-json-data-source-the-things-network-storage-api-bearer-token.png)

Für Dashboards, die sich alle paar Minuten aktualisieren, reicht das völlig. Wollen wir dagegen genau in dem Moment auf einen frischen Wert reagieren, in dem der Sensor ihn sendet, brauchen wir einen anderen Mechanismus. Genau den sehen wir uns im nächsten Abschnitt an.

## Ereignisgesteuerter Zugriff per MQTT

Der REST-Ansatz arbeitet nach dem Pull-Prinzip. Wir fragen, TTN antwortet, und die Anwendung hat keine Ahnung, ob zwischen zwei Anfragen etwas passiert ist. Die zweite Integrationsmöglichkeit arbeitet nach dem Push-Prinzip und ist direkt in TTN eingebaut: Jede Application auf TTN stellt automatisch einen MQTT-Endpunkt bereit, und jeder dekodierte Uplink wird dort veröffentlicht, sobald er beim Netzwerkserver ankommt. Wenn wir einen Screen wollen, der im selben Augenblick aufleuchtet, in dem ein Sensor einen neuen Wert sendet, ist das der richtige Weg.

Die Verbindungsdaten für den MQTT-Broker finden sich in derselben TTN-Konsole wie alles andere. Unter "Other integrations" öffnen wir die Seite "MQTT" und finden dort den Server-Host (in unserem Fall `eu1.cloud.thethings.network` auf Port `1883`, bzw. `8883` für TLS), den Benutzernamen, also die Application-ID mit angehängtem `@ttn`, und ein Passwortfeld. Das Passwort ist hier kein eigenes Konzept, sondern einfach ein weiterer API-Key. Wir klicken direkt neben dem Passwortfeld auf "Generate new API key", kopieren das Token sofort und haben damit einen vollständigen Satz MQTT-Zugangsdaten.

![MQTT-Integrationsseite in The Things Network mit Server-Host, Benutzername und dem Button Generate new API key für das Passwort](/assets/2026-07-13/the-things-network-mqtt-integration-page-with-server-host-and-credentials.png)

Auf der Peakboard-Seite fügen wir eine neue MQTT-Datenquelle hinzu und geben ihr genau diese Verbindungsparameter mit: Broker `eu1.cloud.thethings.network`, Port `1883`, Basic-Authentifizierung mit dem Benutzernamen `my-dismantle-application@ttn` und dem frisch generierten API-Key als Passwort. Das Topic, das wir abonnieren wollen, ist der Uplink-Stream des einzelnen Geräts:

{% highlight text %}
v3/my-dismantle-application@ttn/devices/temp01/up
{% endhighlight %}

Jeder Uplink kommt auf diesem Topic als JSON-Dokument an, die eigentlichen Sensorwerte stecken unter `uplink_message.decoded_payload` (dieselbe Struktur, die wir schon über REST gesehen haben). Statt das ganze Dokument in den Speicher zu holen und im Skript zu parsen, lassen wir Peakboard die Arbeit machen: Wir aktivieren die Option "Use data paths" und legen für jedes Feld, das uns interessiert, einen eigenen Subscription-Eintrag an. In unserem Beispiel fügen wir drei Einträge hinzu, alle auf dasselbe Topic, mit den Datenpfaden `uplink_message.decoded_payload.TempC_DS`, `uplink_message.decoded_payload.TempC_SHT` und `uplink_message.decoded_payload.Hum_SHT`. Jeder davon wird zu einer Spalte in der resultierenden Liste, und der MQTT-Tester rechts bestätigt, dass die Werte in Echtzeit erscheinen, sobald der Sensor sie sendet.

![MQTT-Datenquelle im Peakboard Designer mit Subscription auf das TTN-Uplink-Topic und drei Datenpfad-Einträgen für die Felder des dekodierten Payloads](/assets/2026-07-13/peakboard-designer-mqtt-data-source-subscribed-to-ttn-uplink-topic-with-data-paths.png)

Ab hier steht uns alles offen, was mit einer normalen Peakboard-Datenquelle möglich ist: die Werte an Gauges und Kacheln binden, beim Eintreffen einer neuen Nachricht ein Skript auslösen oder die Messwerte für eine historische Auswertung in eine Peakboard Hub-Liste schreiben. Die Latenz zwischen dem Senden eines Werts durch den Sensor und seiner Anzeige auf dem Screen entspricht im Grunde der Netzwerkgeschwindigkeit.

## Das Ergebnis im direkten Vergleich

Um den Unterschied zwischen den beiden Integrationsarten greifbar zu machen, stellt unsere Demo-Anwendung sie auf einem einzigen Screen direkt nebeneinander. Links haben wir ein Panel "REST API (Latest Reading)", das aus der JSON-Datenquelle der Storage-API gespeist wird, und rechts ein Panel "MQTT (Live Stream)", das aus der MQTT-Subscription gespeist wird. Beide Panels zeigen dieselben vier Messwerte: externe Temperatur, interne Temperatur, Feuchte und Batteriespannung. Die Werte sind nahezu identisch, aber die MQTT-Seite aktualisiert sich im selben Moment, in dem ein neuer Uplink ankommt, während sich die REST-Seite nach ihrem eigenen Zeitplan aktualisiert.

![Peakboard-Dashboard mit REST-API- und MQTT-Panel nebeneinander, die jeweils Temperatur-, Feuchte- und Batteriewerte des Dragino LHT65SE3 zeigen](/assets/2026-07-13/peakboard-temperature-sensor-dashboard-rest-api-and-mqtt-side-by-side.png)

Das komplette Beispiel mit beiden Datenquellen, dem Screen-Layout und den Bindings steht oben im Artikel als [LoranTemperatureSensor.pbmx](/assets/2026-07-13/LoranTemperatureSensor.pbmx) zum Download bereit. Wir müssen nur noch unsere eigene TTN-Application-ID, Device-ID und API-Keys eintragen, und schon kann es losgehen.
