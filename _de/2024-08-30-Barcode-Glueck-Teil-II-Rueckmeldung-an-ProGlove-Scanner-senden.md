---
title: "Feedback an ProGlove-Scanner senden"
description: "Peakboard sendet Rückmeldungen an ProGlove-Scanner: eine grüne oder rote LED nach jedem Scan sowie Lagerplatz und Produktdaten auf dem Display des Scanners."
date: 2024-08-30 12:00:00 +0200
en_url: /hardware/proglove/scanner-feedback/
tags: hardware mqtt
image: /assets/2024-08-30/title.png
read_more_links:
  - name: Barcode-Glück - Teil I - ProGlove-Scanner in Peakboard integrieren
    url: /de/hardware/proglove/scanner-einbinden/
  - name: Barcode-Glück - Teil III - ProGlove und SAP zusammenbringen - Anwendungsfall Transportauftrag
    url: /de/hardware/proglove/sap-transportauftrag/
  - name: ProGlove-Dokumentation (Englisch)
    url: https://docs.proglove.com/en/connect-gateway-to-your-network-using-mqtt-integration.html
downloads:
  - name: ProGloveTestCenter.pbmx
    url: /assets/2024-08-14/ProGloveTestCenter.pbmx
redirect_from:
  - /de/Barcode-Glueck-Teil-II-Rueckmeldung-an-ProGlove-Scanner-senden.html
permalink: /de/hardware/proglove/scanner-feedback/
---
ProGlove-Scanner können Rückmeldungen von der Anwendung empfangen, die den Scan verarbeitet, von einer farbigen LED bis zu Text auf einem kleinen Display, sodass der Werker nicht auf einen Bildschirm schauen muss. Im zweiten Teil unserer [ProGlove](/de/hardware/proglove/)-Reihe senden wir positives und negatives Feedback per MQTT und zeigen Lagerplatz und Produktmerkmale auf dem Scannerdisplay an.

Im [ersten Teil](/de/hardware/proglove/scanner-einbinden/) unserer kleinen ProGlove-Serie haben wir die Grundlagen besprochen, wie sich ProGlove-Scanner in Peakboard-Anwendungen einbinden lassen. Wir haben sowohl den USB- als auch den MQTT-Modus genutzt, um das Scan-Ereignis samt einiger Metadaten zu erhalten. Im [dritten Teil der Serie](/de/hardware/proglove/sap-transportauftrag/) bauen wir einen vollständigen Anwendungsfall, indem wir einen Transportauftrag aus SAP mit ProGlove bearbeiten.

In diesem Artikel sehen wir uns einige Möglichkeiten an, dem Werker, der den Scan ausführt, eine Rückmeldung zu geben. Das ist besonders nützlich, wenn der Werker nicht ständig auf den Bildschirm schauen will, es aber vielleicht tun muss, wenn etwas schiefgeht, um mehr über den Scan zu erfahren. Ein typischer Anwendungsfall ist das Scannen aller Produkte eines Auftrags:
1. Der Werker scannt alle Produkte.
2. Gehören Produkte nicht zum Auftrag, bekommt der Werker eine negative Rückmeldung.

Wir sehen uns zwei Beispiele an. Das erste gibt nur positive und negative Rückmeldung über eine LED. Das zweite liefert mehr Informationen: Ein Lagerplatz und einige Attribute des gescannten Produkts erscheinen auf dem Display des Scanners.

## Rückmeldung per LED

Das [Modell Mark 3](https://proglove.com/products/hardware/mark-3/) ist mit mehrfarbigen LEDs ausgestattet, die dem Werker Rückmeldung geben. Eine Rückmeldung per MQTT an den Scanner zu senden, funktioniert genauso wie das Übermitteln eines Scan-Ereignisses, nur die Richtung und das JSON ändern sich.

Wir senden unsere Nachricht an dieses Topic:
```
Peakboard/gateway/PGGW402650394/feedback!
```

* `Peakboard` ist das konfigurierte Haupt-Topic.
* `gateway` ist nur ein Schlüsselwort, weil wir das Gateway ansprechen.
* `PGGW402650394` ist die Seriennummer des Gateways.
* `feedback!` ist der Ereignistyp, den wir auslösen.

Mehr dazu steht in der [ProGlove-Dokumentation](https://docs.proglove.com/en/worker-feedback-command.html).

Hier ein Beispiel für einen JSON-String, der an den Scanner gesendet wird:

{% highlight json %}
{
  "api_version": "1.0",
  "event_type": "feedback!",
  "event_id": "02114da8-feae-46e3-8b00-a3f7ea8672df",
  "time_created": 1546300800000,
  "device_serial": "M2MR111100928",
  "feedback_action_id": "FEEDBACK_POSITIVE"
}
{% endhighlight %}

Im JSON gibt es zwei wichtige Attribute:
* `device_serial` muss auf die Seriennummer des Scanners gesetzt werden, an den die Rückmeldung gehen soll. Das ist wichtig, weil mehr als ein Scanner mit dem Gateway verbunden sein kann.
* `feedback_action_id` ist eine Konstante, die festlegt, welches Licht aufleuchten soll. In unserem Beispiel verwenden wir `FEEDBACK_POSITIVE` für das grüne und `FEEDBACK_NEGATIVE` für das rote Licht.

In unserer Demo-Umgebung platzieren wir zwei Buttons, um die Rückmeldefunktion zu zeigen:

![Peakboard-Designer-Bildschirm ProGlove Test Center mit Seriennummer, Scancode sowie den Buttons Positive und Negative](/assets/2024-08-30/010.png)

Die MQTT-Nachricht wird mit einem einzigen MQTT-Publish-Befehl gesendet. Im folgenden Screenshot senden wir den JSON-String an das oben genannte Topic und nutzen dafür die bestehende MQTT-Verbindung, also die Datenquelle, die wir im [ersten Teil dieser Serie](/de/hardware/proglove/scanner-einbinden/) angelegt haben.

Dann verwenden wir einen mehrzeiligen String mit Platzhaltern. Den Platzhalter `#[SerialNo]#` ersetzen wir durch die Seriennummer aus dem letzten Scan. Diese lesen wir aus der ersten Zeile der Datenquelle aus.

Der zweite Button funktioniert genauso, verwendet im JSON aber `FEEDBACK_NEGATIVE`.

![Peakboard-Bausteine senden das ProGlove-Feedback-JSON per MQTT, der Platzhalter SerialNo stammt aus dem letzten Scan](/assets/2024-08-30/020.png)

Das folgende Video zeigt, wie der Scan der Dosentomaten auf dem Bildschirm dargestellt wird. Anschließend wird eine positive und eine negative Rückmeldung an den Scanner zurückgeschickt, die die LEDs aufleuchten lässt.

{% include youtube.html id="EFzW1Y6QYvA" %}

## Rückmeldung per Display

Jetzt probieren wir ein anderes ProGlove-Modell aus: das [Mark Display](https://proglove.com/products/hardware/mark-display/).
Es bietet noch mehr Möglichkeiten für Rückmeldungen an den Werker, weil es ein Display hat.

Der Inhalt des Displays wird ähnlich gesetzt wie die LEDs: Wir senden eine MQTT-Nachricht `display!` an das Gateway.

ProGlove bietet verschiedene Vorlagen, um die Nachricht auf dem Display darzustellen. Diese Vorlagen sind in der [ProGlove-Dokumentation zu den Templates](https://docs.proglove.com/en/screen-templates.html) beschrieben. In unserem Fall verwenden wir eine einfache Vorlage namens PG1 mit zwei variablen Feldern, einer Überschrift und einem Fließtext.

Der folgende JSON-String zeigt ein Beispiel für den Befehl `display!`. Neben dem Namen der Vorlage und der Seriennummer des Zielscanners gibt es zwei variable Felder, die wir befüllen müssen:
* `display_field_header` ist der obere Teil der Display-Vorlage.
* `display_field_text` ist der untere Teil der Display-Vorlage mit kleinerer Schrift.

{% highlight json %}
{
    "api_version": "1.0",
    "event_type": "display!",
    "event_id": "21d22d49-efbe-4e0c-b109-2e9afb7acacc",
    "time_created": 1546300800000,
    "time_validity_duration": 0,
    "device_serial": "MDMR000006406",
    "display_template_id": "PG1",
    "display_refresh_type": "DEFAULT",
    "display_fields": [{
        "display_field_id": 1,
        "display_field_header": "Storage Unit",
        "display_field_text": "R15"
    }]
}
{% endhighlight %}

Wechseln wir in den Peakboard Designer. In unserer Test-App verwenden wir zwei dynamische Textfelder, um die Werte festzulegen, und einen Button, um den Vorgang zu starten.

![Peakboard Designer mit Feldern Header und Text für eine ZeXT-Lampe, Button Send to Display und Einstellungen von txtBodyText](/assets/2024-08-30/030.png)

Was hinter dem Button passiert, ähnelt stark unserem ersten Beispiel, nur haben wir jetzt drei Platzhalter statt einem. Damit wird der JSON-String mit der Seriennummer und den zwei dynamischen Display-Texten erzeugt.

![Peakboard-Bausteine senden das ProGlove-Display-JSON per MQTT mit den Platzhaltern SerialNo, HeaderText und BodyText](/assets/2024-08-30/040.png)

Im folgenden Video ist das Endergebnis zu sehen. Ein Barcode wird gescannt, und die Rückmeldung wird an den Scanner zurückgeschickt und dort auf dem Display angezeigt.

{% include youtube.html id="dfIobBdu6-w" %}
