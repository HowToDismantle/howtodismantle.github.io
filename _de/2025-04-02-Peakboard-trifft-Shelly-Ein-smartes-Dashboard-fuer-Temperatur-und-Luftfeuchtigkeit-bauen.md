---
title: "Shelly per MQTT für Temperatur und Luftfeuchte in Peakboard"
description: "Shelly per MQTT: Der Shelly H&T Gen3 schickt Temperatur und Luftfeuchte an Peakboard. Wir zeigen die Werte an und speichern sie im Peakboard Hub für Diagramme."
date: 2025-04-02 01:00:00 +0200
en_url: /mqtt/shelly-mqtt/
tags: mqtt hardware
image: /assets/2025-04-02/title.png
image_landscape: /assets/2025-04-02/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Shelly H&T Gen3 (Englisch)
    url: https://www.shelly.com/products/shelly-h-t-gen3-matte-black
  - name: Shelly H&T API-Dokumentation (Englisch)
    url: https://shelly-api-docs.shelly.cloud/gen2/Devices/Gen3/ShellyHTG3/
  - name: Technische Dokumentation zum Shelly H&T (Englisch)
    url: https://www.shelly.com/blogs/documentation/shelly-h-t-gen3?srsltid=AfmBOop_uRRkBuYODH76QXhhOjD3FCpFxvW4KtqyH2xq85LxG6U4f19C
downloads:
  - name: ShellyHT.pbmx
    url: /assets/2025-04-02/ShellyHT.pbmx
redirect_from:
  - /de/Peakboard-trifft-Shelly-Ein-smartes-Dashboard-fuer-Temperatur-und-Luftfeuchtigkeit-bauen.html
permalink: /de/mqtt/shelly-mqtt/
---
Ein Shelly H&T Gen3 schickt Temperatur und Luftfeuchte per MQTT an einen [Broker](/de/mqtt/mqtt-broker/), eine Peakboard-Anwendung abonniert diese Topics, zeigt die aktuellen Werte an und speichert sie in einer Liste im Peakboard Hub für Verlaufsdiagramme. Mehr über das Protokoll steht in unserem [Überblick zu MQTT](/de/mqtt/).

Vor über zwei Jahren haben wir zwei Artikel über Shelly-Produkte veröffentlicht: einen darüber, [wie man den Button verwendet](/de/mqtt/mqtt-button/), und einen weiteren darüber, [wie man den Zwischenstecker verwendet](/de/hardware/shelly/plug-s/). Seitdem ist viel Zeit vergangen, und viele Leser haben sich bei uns gemeldet, die Shelly-Produkte tatsächlich in einem professionellen industriellen Umfeld einsetzen.

Heute sehen wir uns ein relativ neues Produkt genauer an: den Shelly-[Sensor für Luftfeuchtigkeit und Temperatur](https://www.shelly.com/products/shelly-h-t-gen3-matte-black). Er hat ein E-Ink-Display und unterstützt eine WLAN-Verbindung. Wie die WLAN-Verbindung bei der Ersteinrichtung konfiguriert wird, beschreibt die [offizielle Dokumentation](https://www.shelly.com/blogs/documentation/shelly-h-t-gen3?srsltid=AfmBOop_uRRkBuYODH76QXhhOjD3FCpFxvW4KtqyH2xq85LxG6U4f19C).

In unserem Beispiel bauen wir mit MQTT ein Peakboard-Dashboard, das die aktuelle Temperatur und Luftfeuchtigkeit des Shelly-Sensors anzeigt. Außerdem speichern wir die Werte im Peakboard Hub und bauen Diagramme, um die historischen Daten auszuwerten.

![Shelly H&T Gen3 Sensor für Luftfeuchte und Temperatur mit E-Ink-Display neben seiner Verpackung als Datenquelle für Peakboard](/assets/2025-04-02/010.png)

## Konfiguration des Shelly-Sensors

Für die Konfiguration bietet unser Shelly-Sensor zwei Möglichkeiten. Er bringt eine eingebaute Weboberfläche mit, die während der Einrichtung erreichbar ist (siehe offizielle Dokumentation). Die Konfiguration ist auch über die Shelly-Cloud-Dienste möglich, sofern diese entsprechend eingerichtet sind. Wenn aus Sicherheitsgründen jegliche Verbindung nach außen vermieden werden muss, lässt sich auf die Cloud-Verbindung aber auch verzichten (sie ist nicht zwingend erforderlich).

Der folgende Screenshot zeigt den Cloud-basierten Konfigurationsdialog. Das Einzige, was wir hier einstellen müssen, ist die MQTT-Anbindung. Wir verwenden einen öffentlichen MQTT-Broker, ein privater funktioniert genauso. Neben der Adresse müssen wir noch ein Suffix angeben, das das MQTT-Topic festlegt.

![Shelly-Cloud-App mit aktiviertem MQTT für den HTG3-Sensor, Präfix MyShellyTemperature und Broker für das Peakboard-Dashboard](/assets/2025-04-02/020.png)

Der Sensor sendet alle paar Minuten mehrere MQTT-Nachrichten. Neben Metadaten und Statusinformationen finden sich darin auch Temperatur und Luftfeuchtigkeit sowie ein Unix-Zeitstempel mit dem genauen Zeitpunkt der letzten Messung. Der folgende Screenshot zeigt die MQTT-Nachricht im MQTT Explorer.

Wichtig ist, dass der Shelly-Sensor zwischen zwei Messungen in den Ruhezustand geht, um Energie zu sparen. In dieser Zeit trennt er sogar die WLAN-Verbindung. Deshalb lässt sich der Sensor im lokalen Netzwerk normalerweise nicht anpingen.

![MQTT-Topic-Baum des Shelly-Sensors mit den Nachrichten humidity:0, temperature:0 und sys, die Peakboard abonniert](/assets/2025-04-02/030.png)

## Die Peakboard-App bauen

Auf der Peakboard-Seite brauchen wir eine MQTT-Verbindung. Wie im folgenden Screenshot zu sehen, abonnieren wir drei verschiedene Topics: Temperatur, Luftfeuchtigkeit und Zeit.

- `MyShellyTemperature/status/humidity:0`
- `MyShellyTemperature/status/temperature:0`
- `MyShellyTemperature/status/sys`

Über den Datenpfad finden wir dann den gewünschten Wert innerhalb der JSON-Nachricht.

![Peakboard-MQTT-Datenquelle mit drei Abonnements für Luftfeuchte, Temperatur und Unixzeit mit Datenpfaden rh, tC, unixtime](/assets/2025-04-02/040.png)

Um den Unix-Zeitstempel in einen sauber formatierten Wert umzuwandeln, verwenden wir einen Dataflow mit einer einzigen Zeile LUA-Code:

{% highlight lua %}
os.date("%Y-%m-%d %H:%M:%S", tonumber(item.Unixtime))
{% endhighlight %}

![Peakboard-Dataflow AdjustTime fügt eine Spalte TS hinzu, deren Lua-Ausdruck mit os.date den Unix-Zeitstempel formatiert](/assets/2025-04-02/050.png)

Zur Anzeige der Werte verwenden wir Kacheln, binden sie an die Quelle und sorgen dafür, dass die Daten korrekt mit Einheit formatiert werden.

![Peakboard Designer mit Kacheln für Luftfeuchte, Temperatur und Zeit der letzten Messung, gebunden an den Dataflow AdjustTime](/assets/2025-04-02/060.png)

## Historische Auswertung

Um die Werte für spätere Auswertungen zu speichern, legen wir eine Liste im [Peakboard Hub](/de/peakboard-hub/peakboard-hub-online/) an. Wir fügen eine Spalte für den Zeitstempel und zwei Integer-Spalten für Temperatur und Luftfeuchtigkeit hinzu.

![Peakboard-Hub-Liste MyHTHistory mit einer Textspalte TS und Zahlenspalten für den Verlauf von Temperatur und Luftfeuchte](/assets/2025-04-02/070.png)

In der Peakboard-App richten wir eine Datenverbindung zu dieser Hub-Liste ein und fragen die letzten 100 Datensätze ab. Diese liefern die Daten für unsere Diagramme mit den historischen Werten.

![Peakboard-Datenquelle HTHistory für die Hub-Liste, sortiert nach TS, begrenzt auf 100 Zeilen, mit Vorschau der Messwerte](/assets/2025-04-02/080.png)

Für die Diagramme verwenden wir ein einfaches Liniendiagramm und verbinden es mit der Datenverbindung zur Hub-Liste. In unserem Beispiel gibt es zwei getrennte Diagramme: eines für die Temperatur und eines für die Luftfeuchtigkeit.

![Peakboard-Einstellungen der Diagrammreihe mit TS auf der X-Achse und Temperatur auf der Y-Achse aus der Hub-Liste HTHistory](/assets/2025-04-02/090.png)

Zum Schluss müssen wir die aktuellen Werte noch regelmäßig in die Hub-Liste schreiben. Dafür richten wir einen Timer ein, der alle 10 Minuten auslöst, den Wert aus dem Dataflow übernimmt und an die Liste anhängt:

![Peakboard-Timer-Skript Every10Minutes in Building Blocks fügt der Hub-Liste eine Zeile mit Luftfeuchte, Temperatur und TS an](/assets/2025-04-02/100.png)

## Ergebnis

Der folgende Screenshot zeigt das fertige Ergebnis in Aktion. Die Echtzeitdaten werden per MQTT vom Shelly-H&T-Sensor an Peakboard gesendet. In regelmäßigen Abständen werden diese Werte in einer Hub-Liste gespeichert. Die Hub-Liste wird außerdem abgefragt, um die Diagramme mit den historischen Daten zu erstellen, die die letzten 100 Datenpunkte zeigen.

![Peakboard-Dashboard mit aktueller Luftfeuchte, Temperatur und letzter Messung sowie Verlaufsdiagrammen für beide Werte](/assets/2025-04-02/result.png)
