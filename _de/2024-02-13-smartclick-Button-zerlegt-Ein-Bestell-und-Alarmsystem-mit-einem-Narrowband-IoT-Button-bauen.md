---
title: "Bestell- und Alarmsystem mit dem smart.click Button bauen"
description: "Der smart.click Button ist ein batteriebetriebener Narrowband-IoT-Taster im Mobilfunknetz. Wir machen aus jedem Druck Bestellungen und Alarme in Peakboard."
date: 2024-02-13 12:00:00 +0200
en_url: /hardware/smart-click-button/
tags: api hardware mqtt
image: /assets/2024-02-13/title.png
read_more_links:
  - name: Website des smart.click Buttons
    url: https://marketplace.smart.click/
  - name: Narrowband IoT bei Wikipedia (Englisch)
    url: https://en.wikipedia.org/wiki/Narrowband_IoT
  - name: IOX Lab (Englisch)
    url: https://ioxlab.de/en/
downloads:
  - name: IOXButton.pbmx
    url: /assets/2024-02-13/IOXButton.pbmx
redirect_from:
  - /de/smartclick-Button-zerlegt-Ein-Bestell-und-Alarmsystem-mit-einem-Narrowband-IoT-Button-bauen.html
permalink: /de/hardware/smart-click-button/
---
Der smart.click Button von IOX Lab ist ein batteriebetriebener Narrowband-IoT-Taster, der jeden Druck über das Mobilfunknetz sendet und deshalb weder WLAN noch Firmennetz braucht. In diesem Artikel bauen wir eine Peakboard-Anwendung, die diese Tastendrücke empfängt und daraus ein Bestell- und Alarmsystem macht, etwa für einen ausgelagerten Produktionsbereich oder das Werk eines Kunden.

Im heutigen Artikel geht es um Narrowband-IoT-Geräte. Solche Geräte sind in der Regel weder mit einem WLAN noch mit einem lokalen Firmennetzwerk verbunden. Stattdessen nutzen sie das Mobilfunknetz, um sich mit einem Server zu verbinden. Technische Details stehen im Wikipedia-Artikel zu [Narrowband IoT](https://en.wikipedia.org/wiki/Narrowband_IoT).

Das Gerät, das wir uns ansehen, heißt [smart.click Button](https://marketplace.smart.click/). Es wird von der deutschen Firma [IOX Lab](https://ioxlab.de/en/) hergestellt. Das folgende Bild zeigt das Gerät. Es läuft mit Batterie und braucht daher außer einem Mobilfunknetz nichts weiter (weder externe Stromversorgung noch LAN-Zugang).

![smart.click Narrowband-IoT-Button mit E-Ink-Display und Text Hello press me for sending als Auslöser für Peakboard](/assets/2024-02-13/010.jpeg)

Wir bauen eine Peakboard-Anwendung, mit der jemand per Druck auf einen smart.click Button Hilfe anfordern kann. Der Button könnte in einer externen Produktionsumgebung angebracht sein. Oder in einer Werkshalle, in der man keinen Zugriff auf die Netzwerkinfrastruktur hat (zum Beispiel als Lieferant, der den Button in der Fabrik eines Kunden platziert, damit dieser per Knopfdruck einen Bestellvorgang anstoßen kann).

Sobald jemand den Button drückt, erscheint eine Meldung in der Peakboard-Anwendung, und ein Timer startet, der anzeigt, wie viel Zeit seit dem Auslösen des Alarms vergangen ist. Wird der Button ein zweites Mal gedrückt (zum Beispiel, wenn der Anfordernde die Bestellung erhalten hat), wird der Alarm quittiert.

Die Technik hinter diesem Ablauf ist MQTT. Der IOX-Button-Server sendet eine MQTT-Nachricht an einen Broker, der über das Internet erreichbar ist, und unsere Peakboard-Anwendung abonniert dieses MQTT-Topic. Der Rest ist reine Anwendungslogik in Peakboard.

## Die smart.click Cloud einrichten

Nach dem Kauf eines smart.click Buttons steht der Button in der smart.click Cloud zur Verfügung. Im Portal legen wir fest, was nach einem Druck auf den Button passieren soll. Es gibt mehrere Optionen, etwa SMS, E-Mail und MQTT. Wir wählen MQTT und geben den Broker und das MQTT-Topic an.

![Geräteeinstellungen der smart.click Cloud mit Aktion MQTT forward an test.mosquitto.org, Port 1883 und Topic K1 für Peakboard](/assets/2024-02-13/020.png)

Außerdem lässt sich die Meldung auf dem E-Ink-Display des Buttons konfigurieren. Der folgende Screenshot zeigt die Meldung, nachdem der Button gedrückt und die Nachricht gesendet wurde.

![Sending-Einstellungen der smart.click Cloud, Displayzeilen text2 bis text4 lauten Help is on the way für den Peakboard-Alarm](/assets/2024-02-13/025.png)

Und so sieht es auf dem echten Button aus:

![E-Ink-Display des smart.click Buttons zeigt help is on the way mit Cloud in der Fußzeile nach dem Senden an Peakboard](/assets/2024-02-13/030.jpeg)

Für unser Beispiel verwenden wir einen kostenlosen, öffentlichen MQTT-Broker. In einer echten Umgebung würde man einen eigenen MQTT-Broker aufsetzen.

Hier ist eine Beispielnachricht, die der Button sendet. Die Daten im JSON-String verwenden wir eigentlich gar nicht. Uns interessiert nur, dass überhaupt eine Nachricht ankommt. Wer möchte, kann die Attribute aus diesem Payload nutzen, um das Projekt zu erweitern (zum Beispiel, um den Batteriestatus anzuzeigen).

{% highlight json %}
{
  "device": {
    "imei": "867997032398090",
    "imsi": "901288007597541",
    "fw_version": "smartclick_button_2.2.0",
    "battery": 2731,
    "rsrp": -78,
    "cellid": "1203C65",
    "uptime": 1876178520
  },
  "payload": {
    "commands": "ordered"
  }
}
{% endhighlight %}

## Die Peakboard-Anwendung bauen

Die Peakboard-Anwendung zeigt mehrere Positionen, an denen ein Alarm auftreten kann (K1-4, QM1, QM2). Wir zeigen nur, wie K1 aufgebaut ist, da die anderen genauso funktionieren.

Jedes Mal, wenn ein Alarm oder Ereignis ausgelöst wird, färbt sich das zugehörige Rechteck rot, und ein Timer erscheint, der anzeigt, wie viel Zeit seit dem Auslösen vergangen ist. Außerdem wird ein Zähler erhöht, der die Gesamtzahl der Auslösungen des Tages anzeigt.

![Peakboard-Designer-Bildschirm Halle 3 mit Plätzen K1 bis K4 der Konfektionierung, QM 1 und QM 2 sowie einem Heute-Zähler](/assets/2024-02-13/040.png)

Die Datenquelle ist ziemlich einfach. Wir konfigurieren denselben Server und dasselbe Topic wie im IOX-Portal.

![Peakboard-Dialog Edit MQTT data mit Broker test.mosquitto.org auf Port 1883 und einem Abonnement des Topics K1 mit Titel K1](/assets/2024-02-13/050.png)

Außerdem brauchen wir eine Variablenliste, wie im folgenden Screenshot zu sehen. Jede Position hat dort einen Eintrag. Diese Liste hält fest, welche Alarme aktiv sind und seit wann.

![Peakboard-Listenvariable errortime mit den Spalten place, time_start, time_end und active sowie Zeilen für K1 bis K4 und QM1](/assets/2024-02-13/060.png)

## Die Skripte bauen

Hier ist das Refreshed-Skript, das bei jeder eingehenden Nachricht ausgelöst wird (also bei jedem Druck auf den Button).

Zuerst prüfen wir, ob der Alarm gerade aktiv ist.

*Ist der Alarm inaktiv*, müssen wir ihn aktivieren. Wir färben also das Rechteck rot, erhöhen den Zähler für die heutigen Nachrichten und setzen die Startzeit sowie das Aktiv-Flag in der Variablenliste.

*Ist der Alarm aktiv*, müssen wir ihn deaktivieren. Wir setzen also die Farbe des Rechtecks auf den Normalzustand zurück und setzen das Alarm-Flag auf false.

![Peakboard-Skript Refreshed von K1 schaltet den Alarm um, färbt K1_info rot, zählt Today hoch und speichert time_start](/assets/2024-02-13/070.png)

Das zweite Skript ist ein Timer-Skript, das die verstrichene Zeit anzeigt. Es wird jede Sekunde ausgeführt und erzeugt einen sauber formatierten Text mit der verstrichenen Zeit. So funktioniert es:

1. Zuerst stellen wir sicher, dass der Alarm aktiv ist.
2. Wir wandeln die Startzeit, die in der Variablenliste gespeichert ist, in ein echtes Datum um.
3. Wir ziehen Datum und Uhrzeit des Alarms von Datum und Uhrzeit der Gegenwart ab und formatieren das Ergebnis als Minuten und Sekunden.
4. Wir schreiben das Ergebnis in das zugehörige Textfeld.

![Peakboard-Skript Timer1 liest time_start aus errortime und schreibt die vergangene Zeit als mm:ss ins Steuerelement K1_text](/assets/2024-02-13/080.png)

## Ergebnis und Fazit

Hier ist das Endergebnis. Zu sehen ist, wie es aussieht, wenn der Button zum ersten und zum zweiten Mal gedrückt wird.

![Peakboard-Alarmboard mit Konfektionierung K1 bis K4 und Qualitätskontrolle, K1 wird per Tastendruck rot und zeigt einen Timer](/assets/2024-02-13/result.gif)

Mit dem eigentlichen Payload des eingehenden JSON-Strings haben wir nichts gemacht. Eine schöne Übung wäre es, diese Informationen aus dem JSON-String zu extrahieren und damit den Batteriestatus zu überwachen.

