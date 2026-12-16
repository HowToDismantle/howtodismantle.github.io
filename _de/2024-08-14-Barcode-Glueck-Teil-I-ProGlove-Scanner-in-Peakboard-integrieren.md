---
title: "ProGlove-Scanner in Peakboard einbinden"
description: "ProGlove-Scanner sitzen auf dem Handrücken. Wir richten Scanner und Gateway im ProGlove Insight Portal ein und empfangen Scans in Peakboard per USB und MQTT."
date: 2024-08-14 12:00:00 +0200
en_url: /hardware/proglove/scanner-integration/
tags: hardware mqtt
image: /assets/2024-08-14/title.png
read_more_links:
  - name: Barcode-Glück - Teil II - Rückmeldung an ProGlove-Scanner senden
    url: /de/hardware/proglove/scanner-feedback/
  - name: Barcode-Glück - Teil III - ProGlove und SAP zusammenbringen - Anwendungsfall Transportauftrag
    url: /de/hardware/proglove/sap-transportauftrag/
  - name: ProGlove-Dokumentation (Englisch)
    url: https://docs.proglove.com/en/connect-gateway-to-your-network-using-mqtt-integration.html
downloads:
  - name: ProGloveTestCenter.pbmx
    url: /assets/2024-08-14/ProGloveTestCenter.pbmx
redirect_from:
  - /de/Barcode-Glueck-Teil-I-ProGlove-Scanner-in-Peakboard-integrieren.html
permalink: /de/hardware/proglove/scanner-einbinden/
---
ProGlove-Scanner sind Barcodescanner, die auf dem Handrücken getragen werden, und ihr Gateway gibt jeden Scan entweder als Tastatureingabe über USB oder als [MQTT](/de/mqtt/)-Nachricht mit Metadaten weiter. Im ersten Teil unserer [ProGlove](/de/hardware/proglove/)-Reihe richten wir Scanner und Gateway im ProGlove Insight Portal ein und verarbeiten das Scan-Ereignis in einer Peakboard-Anwendung.

ProGlove baut Barcode-Scanner der nächsten Generation, die in einen Handschuh integriert sind. Der Werker kann damit Barcodes scannen, ohne einen herkömmlichen Scanner jedes Mal in die Hand nehmen und wieder ablegen zu müssen. Der Scanner ist immer "zur Hand". Für alle, die noch nie einen ProGlove-Scanner gesehen haben, so sieht er aus:

![Orangefarbener ProGlove-Barcodescanner auf einem Handrückenband mit Index Trigger, angebunden an Peakboard](/assets/2024-08-14/010.png)

In diesem Artikel sehen wir uns an, wie sich ein ProGlove-Scanner konfigurieren und das Scan-Ereignis in eine Peakboard-Anwendung einbinden lässt.

Im [zweiten Teil dieser kleinen Serie](/de/hardware/proglove/scanner-feedback/) gehen wir einen Schritt weiter und geben dem Werker am Scanner eine Rückmeldung zum Scan, etwa ob der gescannte Code erfolgreich verarbeitet wurde. Die Rückmeldung kann über ein einfaches grünes oder rotes Licht erfolgen oder sogar über ein kleines Display am Scanner.

Im [dritten Teil der Serie](/de/hardware/proglove/sap-transportauftrag/) bauen wir einen vollständigen Anwendungsfall, indem wir einen Transportauftrag aus SAP mit ProGlove bearbeiten.

## Konfiguration

Zum Scanner gehört eine Basisstation, das sogenannte Gateway. Am einfachsten lassen sich Scanner und Gateway über das [ProGlove Insight Portal](https://insight.proglove.com/) konfigurieren.

Das Gerät wird im Portal registriert, anschließend konfiguriert, und die neue Konfiguration wird auf das Gateway übertragen. Dafür gibt es zwei Wege: Entweder wird ein großer Barcode gescannt, der die Konfigurationsinformationen enthält, oder die Konfigurationsdatei wird heruntergeladen und auf das Gateway kopiert, das dazu als Massenspeicher an den Rechner angeschlossen wird. Weitere Informationen finden sich in der [ProGlove-Dokumentation](https://docs.proglove.com/?lang=en).

Es gibt zwei Betriebsmodi, die sich mit Peakboard nutzen lassen:

1. **Der USB-Modus.** In diesem Modus wird das Gateway an den USB-Port der Peakboard Box angeschlossen. Wenn nur ein Gateway im Einsatz ist, keine mehreren Scanner benötigt werden und nur das Scan-Ereignis gebraucht wird, ist das der richtige Weg.
2. **Der MQTT-Modus.** In diesem Modus läuft die bidirektionale Kommunikation über einen MQTT-Server (on-prem oder in der Cloud, beides funktioniert). Wer das volle Potenzial von ProGlove nutzen, dem Werker Rückmeldung zu seinen Scans geben oder weitere Ereignisse verwenden möchte, ist hier richtig.

## Der USB-Modus

Der USB-Modus ist schnell eingerichtet. Der folgende Screenshot zeigt die Konfiguration im Insight Portal. Wir müssen ihn nur einschalten. Das war's.

![ProGlove-Insight-Portal, Integrationseinstellungen mit Pfad USB und Modus USB CDC für ein Gateway an der Peakboard Box](/assets/2024-08-14/020.png)

Jetzt können wir das Gateway direkt an den USB-Port unserer Peakboard Box anschließen:

![Orangefarbenes ProGlove-Gateway am USB-Anschluss einer Peakboard Box vor einem Fujitsu-Monitor auf einem Holztisch](/assets/2024-08-14/030.jpg)

Im Peakboard Designer verwenden wir das globale Event **KeyInput**. Den gescannten Code erhalten wir über den Baustein **get string parameter**. Das Event wird bei jedem Scan eines Codes ausgelöst.

![Peakboard-Global-Event KeyInput setzt den Text von txtSerialNo in Screen1 auf den Wert get string parameter Text des Scans](/assets/2024-08-14/040.png)

## Der MQTT-Modus

Der MQTT-Modus macht deutlich mehr Spaß als der USB-Modus. Auch die Konfiguration ist nicht besonders kompliziert. Wir müssen nur den Broker und das Haupt-Topic festlegen. Das war's.

![MQTT-Konfiguration im ProGlove Insight Portal aktiviert mit Broker test.mosquitto.org, Port 1883 und Topic-Präfix Peakboard/](/assets/2024-08-14/050.png)

Bei jedem Scan sendet das Gateway einen JSON-String an den MQTT-Broker. Hier ein Beispiel. Neben dem gescannten Code enthält er noch einige weitere Attribute zum Scan.

{% highlight json %}
{
    "api_version":"1.0",
    "event_type":"scan",
    "event_id":"22d4a950-b373-42a3-8428-7a3887e78583",
    "time_created":1699621609245,
    "scan_code":"YVQGZZNSXU",
    "device_serial":"MDMR102104863"
}
{% endhighlight %}

Auf der Peakboard-Seite legen wir den MQTT-Broker fest und konfigurieren zwei Subscriptions. Beide lauschen auf das Topic `Peakboard/Gateway/PGGW402650394/scan`. Das Topic setzt sich so zusammen:
```
Configured main topic + "Gateway" + Serial number of the Gateway + "scan" event
```

Die Peakboard-Datenquelle bietet die Möglichkeit, das JSON über Datenpfade direkt zu verarbeiten. Aus dem Beispiel-JSON wissen wir, dass `scan_code` den gescannten Code enthält und `device_serial` die Seriennummer. Also konfigurieren wir die beiden Subscriptions so, dass das JSON in die skalaren Werte übersetzt wird, die wir später verarbeiten wollen.

![Peakboard-MQTT-Datenquelle mit Datenpfaden und den Abonnements SerialNo und ScanCode auf dem Scan-Topic des ProGlove-Gateways](/assets/2024-08-14/060.png)

Zum Schluss bereiten wir einige Textfelder vor, die den gescannten Code per Data Binding anzeigen:

![Peakboard-Designer-Bildschirm PROGLOVE Test Center mit Textfeldern, gebunden an SerialNo und ScanCode aus ProGloveScan](/assets/2024-08-14/070.png)

Soll unsere Peakboard-App direkt nach einem Scan reagieren, müssen wir unser Skript oder unsere Building Blocks in das Refreshed-Event dieser Datenquelle legen. Es wird jedes Mal ausgelöst, wenn ein Scan auf dem MQTT-Topic eingeht.

## Fazit und Ergebnis

Eine Peakboard-App mit ProGlove-Scannern zu verbinden, ist unkompliziert, ganz gleich, ob im USB- oder im MQTT-Modus. Das folgende Video zeigt die einfache App, die den gescannten Code in den gebundenen Textfeldern anzeigt:

{% include youtube.html id="tMobjoShVS0" %}
