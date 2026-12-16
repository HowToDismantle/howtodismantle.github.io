---
title: "Pick-by-Light-System mit Captron und Peakboard aufbauen"
description: "Ein Pick-by-Light-System lässt die Fächer aufleuchten, aus denen entnommen wird. Wir steuern LED-Leisten von Captron aus einer Peakboard-App für eine Pickliste."
date: 2025-03-01 03:00:00 +0200
en_url: /hardware/pick-by-light/
tags: hardware
image: /assets/2025-03-01/title.png
image_header: /assets/2025-03-01/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Captron Pick-by-Light
    url: https://www.captron.de/produkte/pick-by-light/
downloads:
  - name: CaptronPBL.pbmx
    url: /assets/2025-03-01/CaptronPBL.pbmx
redirect_from:
  - /de/Licht-an-Schritt-fuer-Schritt-zum-Pick-by-Light-System-mit-Captron-und-Peakboard.html
permalink: /de/hardware/pick-by-light/
---
Ein Pick-by-Light-System zeigt dem Werker mit einer leuchtenden LED, aus welchem Fach er entnehmen soll, das beschleunigt die Kommissionierung und senkt die Fehlerquote. In diesem Artikel bauen wir ein solches System mit LED-Leisten von Captron und einer Peakboard-Anwendung, die die Positionen einer Pickliste anzeigt und jede LED nach der Entnahme ausschaltet.

In diesem Blog geht es oft darum, wie Peakboard-Anwendungen mit Hardwarekomponenten kommunizieren, die in Produktion und Logistik eingesetzt werden. Im heutigen Artikel sehen wir uns ein Pick-by-Light-System von Captron im Detail an. Captron ist ein deutscher Hersteller mit Sitz im schönen Bayern.

Eine der PBL-Technologien von Captron ist ein [LED-Streifen](https://www.captron.de/produkte/pick-by-light/). Dieser Streifen wird an den Regalen in Produktionslagern und an Arbeitsplätzen montiert und hilft den Werkern, Teile aus dem richtigen Lagerfach zu entnehmen. Das System in Aktion zeigt das Video auf der [Captron-PBL-Seite](https://www.captron.de/produkte/pick-by-light/).

In diesem Artikel bauen wir eine Peakboard-Anwendung, die diese LED-Streifen steuert. So funktioniert sie:

1. Die Anwendung übernimmt eine Tabelle mit der Liste der zu kommissionierenden Teile.
2. Die Anwendung schaltet die LEDs neben den Teilen ein, die entnommen werden müssen.
3. Der Werker entnimmt ein Teil und markiert es in der Anwendung als kommissioniert. Die Anwendung schaltet die zugehörigen LEDs aus.
4. Der Werker kommissioniert weiter, bis alle LEDs aus sind.

Der komplette Ablauf ist im Video am Ende dieser Seite zu sehen.

## Den LED-Streifen montieren und konfigurieren

Die LED-Streifen werden an den Lagerregalen montiert und mit einer Steuereinheit verkabelt, wie im folgenden Foto zu sehen. Die Steuereinheit kann bis zu vier Streifen ansteuern.

![Captron-Steuereinheit SEH200-EU auf einem Holzbrett mit vier LED-Strip-Anschlüssen, Strip 1 verdrahtet, für Peakboard](/assets/2025-03-01/010.png)

Sobald die Steuereinheit mit dem lokalen Netzwerk verbunden ist, lässt sich im Browser eine einfache webbasierte Konfigurationsseite aufrufen. Das Einzige, was wir konfigurieren müssen, ist die Verbindung zu einem MQTT-Broker. Außerdem kopieren wir die Unique ID. Die brauchen wir später für den MQTT-Austausch.

![Captron-Webkonfiguration mit Unique ID EU-CravenWealthyFruit und Peakboard-MQTT-Broker templates.peakboard.rocks, Port 1883](/assets/2025-03-01/020.png)

## Die Anwendung vorbereiten

Die erste Tabelle, die wir brauchen, enthält die Auftragspositionen, wie im folgenden Screenshot zu sehen:

![Peakboard-Listenvariable ActiveOrder mit Spalten Bin, State, Quantity, MaterialNo und MaterialText und einer Zeile für L01-02](/assets/2025-03-01/030.png)

Sie hat die typischen Spalten wie Materialnummer, Menge und den Lagerort bzw. das Lagerfach, in dem die Teile liegen. Wir gehen davon aus, dass diese Datenstruktur von einem ERP-System befüllt wurde. Diesen Teil sparen wir uns hier, weil wir ihn bereits in früheren Artikeln behandelt haben (z. B. [einen Transportauftrag aus SAP holen](/de/hardware/proglove/sap-transportauftrag/)).

Damit unser Beispiel so einfach wie möglich bleibt, füllen wir diese Tabelle mit zufälligen Platzhalterdaten, sobald der Benutzer auf den Button **Launch New Order** klickt. Die Details finden sich in der [PBMX](/assets/2025-03-01/CaptronPBL.pbmx).

Die zweite Tabelle, die wir brauchen, enthält die Metadaten unseres Lagerregals. Jedes Lagerfach hat eine zugehörige Start- und End-LED-Nummer, die den Bereich der LEDs unter diesem Fach festlegt. Mit dieser Tabelle können wir die LEDs also nach Bedarf ein- und ausschalten.

Nachdem diese Tabelle beim Aufbau des Regals angelegt wurde, muss sie nicht mehr geändert werden. Alternativ lassen sich diese Metadaten auch zusammen mit den Lagerstammdaten im ERP-System pflegen (etwa SAP oder Business Central). Das hängt aber vom jeweiligen Anwendungsfall und ERP-System ab.

![Peakboard-Listenvariable WarehouseBins ordnet den Fächern L01-01 bis L01-05 LED-Bereiche wie 0 bis 10 und 11 bis 20 zu](/assets/2025-03-01/040.png)

Unsere Anwendung hat nur eine Datenquelle, nämlich die Verbindung zum MQTT-Broker. Diese Verbindung brauchen wir, um die Befehle zum Ein- und Ausschalten der Lichter zu senden. Wir abonnieren dafür einen eigenen MQTT-Knoten, der den Gesundheitsstatus des Captron-PBL-Controllers repräsentiert. Das ist das abonnierte Topic:

{% highlight url %}
captron.com/SEH200/nd/EU-CravenWealthyFruit/Pub/MAM
{% endhighlight %}

Das Literal `EU-CravenWealthyFruit` ist die Unique ID, die wir aus der Weboberfläche kopiert haben. Der Gesundheitsstatus wird als JSON-String übertragen, wie im Handbuch zum Captron PBL beschrieben.

![Peakboard-MQTT-Datenquelle CaptronMQTT auf templates.peakboard.rocks Port 1883 mit Abo des Captron-SEH200-Topics Metainfo](/assets/2025-03-01/050.png)

## Die Lichtbefehle zusammenbauen und senden

Die eigentliche Magie dieser Anwendung steckt in der Funktion `SyncLights`. Der MQTT-Befehl ist ein JSON-String, der an dieses Topic gesendet wird (auch hier taucht die Unique ID auf):

{% highlight url %}
captron.com/SEH200/nd/EU-CravenWealthyFruit/Set/Data/LedStrip
{% endhighlight %}

Hier ein Beispielbefehl:

{% highlight json %}
{ "Content": "/Set/Data/LedStrip",
  "LED_STRIP_1": {
    "Active": true,
    "Segments": [
      {
        "StartLED": 0,
        "StopLED": 10,
        "Effect": 1,
        "Colors": [ { "R": 0, "G": 150, "B": 0 } ]
      },
    ] 
} }
{% endhighlight %}

Wie zu sehen ist, müssen wir angeben, an welchen der LED-Streifen der Befehl gehen soll. In diesem Beispiel ist es `LED_STRIP_1`, also der erste LED-Streifen.

Die Lichter des LED-Streifens steuern wir über das Array `Segments`. Ein Segment ist eine Gruppe aufeinanderfolgender LEDs auf dem LED-Streifen.

Den LED-Bereich eines Segments legen wir mit `StartLED` und `StopLED` fest. In diesem Beispiel gibt es ein einziges Segment, das aus den ersten zehn LEDs besteht (LEDs 0 bis 10). Der `Effect` des Segments ist 1, also ein statisches Licht. Die Farbe des Segments ist Grün (RGB-Wert `0,150,0`).

Da `Segments` ein Array ist, können wir weitere Segmente hinzufügen, indem wir dem Array weitere Elemente hinzufügen.

Hier das Building-Blocks-Skript, das die JSON-Datei zusammensetzt:

![Peakboard-Funktion SyncLights in Bausteinen erzeugt LED-Segmente aus aktiven ActiveOrder-Positionen und sendet sie per MQTT](/assets/2025-03-01/060.png)

So funktioniert es:
1. Die MQTT-Nachricht beginnt mit etwas statischem Text.
2. Wir laufen in einer Schleife über die Auftragspositionen aus der Auftragstabelle. Ist der `State` einer Position `A`, ist sie aktiv. Für aktive Positionen legen wir ein neues Segment an, um das Licht einzuschalten.
3. Wir suchen den Index des Tabelleneintrags in der Lagerfach-Tabelle, um die Fachnummer zu ermitteln.
4. Wir erzeugen das Segment-Element mit einer Platzhalter-Vorlage und setzen Start- und End-LED ein. Die Start- und End-LED-Nummern holen wir anhand des Fachindex aus der Lagerfach-Tabelle.
5. Das JSON-Array wird geschlossen.
6. Der JSON-Befehl wird an den MQTT-Broker gesendet.

Hier das JSON mit den Platzhaltern:

{% highlight json %}
{
"StartLED": #[LEDStart]#,
"StopLED": #[LEDEnd]#,
"Effect": 1,
"Colors": [ { "R": 0, "G": 150, "B": 0 } ]
},
{% endhighlight %}

Als Letztes fehlt noch der Button **Done**. In der Liste der Auftragspositionen kann der Benutzer auf **Done** tippen, um anzuzeigen, dass das Teil entnommen wurde. In diesem Fall setzen wir den Status der Position auf `D`:

![Peakboard-Skripteditor für den Button Mark as Done setzt den Status in ActiveOrder auf D und ruft die Funktion SyncLights auf](/assets/2025-03-01/070.png)

## Ergebnis

Im folgenden Video ist der gesamte Kommissioniervorgang zu sehen. Der Auftrag wird mit dem Button **Launch New Order** gestartet. Die drei zu kommissionierenden Teile werden angezeigt, und der LED-Streifen markiert die drei zugehörigen Lagerfächer. Sobald der Benutzer ein Teil als erledigt markiert, geht das Licht aus.

{% include youtube.html id="s8Uh0ExfEk8" %}
