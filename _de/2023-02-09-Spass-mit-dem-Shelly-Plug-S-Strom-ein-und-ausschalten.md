---
title: "Shelly Plug S mit Peakboard ein- und ausschalten"
description: "Der Shelly Plug S schaltet Geräte über eine einfache REST-API. Wir bauen eine Peakboard-App mit Umschalter für eine Lampe und einer Anzeige ihrer Leistung."
date: 2023-02-09 12:00:00 +0200
en_url: /hardware/shelly/plug-s/
tags: hardware
image: /assets/2023-02-09/title.jpg
read_more_links:
  - name: Shelly Plug S bei Amazon
    url: https://www.amazon.de/dp/B093PW6JK6?psc=1&ref=ppx_yo2ov_dt_b_product_details
  - name: API-Dokumentation des Shelly Plug S (Englisch)
    url: https://shelly-api-docs.shelly.cloud/gen1/#shelly-button1-overview
downloads:
  - name: ShellyPlug.pbmx
    url: /assets/2023-02-09/ShellyPlug.pbmx
redirect_from:
  - /de/Spass-mit-dem-Shelly-Plug-S-Strom-ein-und-ausschalten.html
permalink: /de/hardware/shelly/plug-s/
---
Der Shelly Plug S ist ein WLAN-Zwischenstecker, der ein angeschlossenes Gerät schaltet und dessen Stromverbrauch misst, und er lässt sich direkt über eine einfache REST-API steuern, ganz ohne Cloud. In diesem Artikel bauen wir eine Peakboard-Anwendung mit einem Umschalter, der eine Lampe ein- und ausschaltet, und einer Anzeige für die aktuelle Leistung.

[Shelly](https://www.shelly.cloud/) ist ein Unternehmen mit Sitz in Deutschland und den USA, das Geräte für die Hausautomatisierung anbietet. Die Produkte sind unter Hausautomatisierungs-Enthusiasten beliebt, weil sie sich im Gegensatz zu Konkurrenzprodukten ganz einfach über Standardtechnologien wie REST und MQTT ansprechen lassen.

Andere Hersteller versuchen verzweifelt, ihr eigenes Ökosystem, ihre App, ihre Cloud usw. zu verkaufen. Shelly hat all das zwar auch, baut aber keinen Zaun um die eigene Cloud oder die eigenen Produkte.

Wie bereits erwähnt, ist Shelly für den privaten Einsatz zu Hause gedacht. Bevor die Produkte in einer professionellen, industriellen Umgebung eingesetzt werden, sollte deshalb sorgfältig geprüft werden, ob sie den eigenen Anforderungen genügen.

In diesem Artikel bauen wir eine Anwendung, die Befehle an den Shelly Plug S sendet, um ein Licht ein- und auszuschalten. Dafür verwenden wir einen Toggle-Button auf dem Peakboard-Bildschirm, der schon beim Start der Anwendung den richtigen Zustand anzeigen soll, also ob das Licht an oder aus ist. Außerdem zeigen wir den aktuellen Stromverbrauch des Lichts mit einem Gauge an.

Hinweis: Es handelt sich um eine direkte Kommunikation zwischen Peakboard und Shelly - kein MQTT, kein Hub, keine Cloud...

## Die API des Shelly Plug S

Wie die API des Plugs funktioniert, steht in der [offiziellen Dokumentation](https://shelly-api-docs.shelly.cloud/gen1/#shelly-button1-overviewhttps://www.shelly.cloud/documents/user_guide/shelly_button_1.pdf). Hier sind die drei Funktionen, die wir verwenden.

{% highlight url %}
http://<MyShellyPlugIP>/status
{% endhighlight %}

liefert ein JSON-Objekt mit jeder Menge Informationen über den Plug. Für unsere Zwecke sind zwei Attribute wichtig: `meters[0].power` ist der aktuelle Stromverbrauch, und `ison` gibt an, ob der Plug ein- oder ausgeschaltet ist.
Die beiden Funktionen

{% highlight url %}
http://<MyShellyPlugIP>//relay/0?turn=on
http://<MyShellyPlugIP>//relay/0?turn=off
{% endhighlight %}

dienen dazu, Befehle zum Ein- und Ausschalten des Stroms zu senden.

## Das Canvas vorbereiten

Wir bereiten das Canvas mit einem Gauge, einem großen, dicken Toggle-Button und einem Textfeld vor, das den formatierten Wert des Stromverbrauchs ausgibt.

![Peakboard-Designer-Canvas mit kreisförmiger Leistungsanzeige bei 0,00 W über einem großen Kippschalter MyToggleButton](/assets/2023-02-09/010.png)

## Den Anfangszustand des Toggle-Buttons setzen

Wir beginnen mit einer einfachen JSON-Datenquelle, die auf die Status-API zeigt.

![Peakboard-JSON-Datenquelle lädt beim Start von http://192.168.0.88 mit URL-Pfad /status, Vorschau zeigt Spalte ison True](/assets/2023-02-09/020.png)

Diese Datenquelle läuft nur einmal, um den Zustand des Toggle-Buttons zu setzen. Dazu fügen wir dem _Refreshed_-Skript dieser Datenquelle einen einfachen Befehl hinzu, der das Attribut _active_ des Toggle-Buttons setzt.

![Peakboard-Building-Blocks-Skript setzt MyToggleButton aktiv, wenn die Spalte ison der Liste Status gleich True ist](/assets/2023-02-09/030.png)

## Den Stromverbrauch verarbeiten

Die zweite Datenquelle wird einmal pro Sekunde ausgeführt und ruft dieselbe API auf wie die erste. Allerdings verwenden wir hier einen Pfad, um tiefer in das JSON-Ergebnis zu gehen und den Stromverbrauch so auszulesen, wie es in der API-Dokumentation beschrieben ist.

![Peakboard-JSON-Datenquelle für die Status-API des Shelly Plug S, Pfad auf ersten meters-Eintrag, Vorschau der Spalte power](/assets/2023-02-09/040.png)

Bevor wir den Stromwert verwenden können, müssen wir ihn von einem String in eine Zahl umwandeln. Das erledigt ein kleiner Dataflow für uns:

![Peakboard-Dataflow PowerToNumber wandelt die Spalte power von PowerConsumption per Datentyp-Schritt in eine Zahl um](/assets/2023-02-09/060.png)

Jetzt können wir das Textfeld und das Gauge an die Ausgabe des Dataflows binden:

![Peakboard-Designer mit ausgewählter Kreisanzeige, Data / Value ist an die Spalte power von PowerToNumber gebunden](/assets/2023-02-09/050.png)

## Ein-/Aus-Befehle senden

Für die Ein-/Aus-Befehle bereiten wir zwei einfache JSON-Datenquellen vor, die auf die beiden entsprechenden API-Aufrufe zeigen. Da sie nicht ausgelöst werden sollen, ohne dass jemand den Toggle-Button drückt, setzen wir beide auf nicht aktiviert.

![Peakboard-JSON-Datenquellen SwitchOn und SwitchOff deaktiviert, SwitchOn ruft GET /relay/0?turn=on an 192.168.0.88 auf](/assets/2023-02-09/070.png)

Zum Schluss hat der Toggle-Button zwei Events, die für uns relevant sind: eines für das Aktivieren und eines für das Deaktivieren. In beiden laden wir einfach die JSON-Datenquelle zum Ein- bzw. Ausschalten neu:

![Peakboard-Kippschalter mit Ereignissen Checked und Unchecked und einem Skriptblock, der die Liste SwitchOn neu lädt](/assets/2023-02-09/080.png)

## Das Ergebnis

So funktioniert unsere fertige Anwendung in der Praxis. Im Video ist zu sehen, wie der Stromverbrauch steigt, sobald das Licht eingeschaltet wird. Die Anwendung steht zum [Download](/assets/2023-02-09/ShellyPlug.pbmx) bereit.

{% include youtube.html id="n9s4w6S71KU" %}
