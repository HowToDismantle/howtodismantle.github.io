---
title: "SMS aus Peakboard mit seven.io versenden"
description: "Die API von seven.io verschickt SMS aus Geschäftsanwendungen. Wir legen im seven-Portal einen API-Schlüssel an und bauen eine App, die eine Nummer anschreibt."
date: 2025-07-31 00:00:00 +0000
en_url: /data-integration/notifications/seven-io-sms/
tags: api
image: /assets/2025-07-31/title.png
image_header: /assets/2025-07-31/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Dokumentation der seven-API (Englisch)
    url: https://docs.seven.io/en
  - name: Legacy-Methoden des SMS-Endpunkts von seven (Englisch)
    url: https://docs.seven.io/en/rest-api/endpoints/sms#legacy
  - name: Rückgabecodes des SMS-Endpunkts von seven (Englisch)
    url: https://docs.seven.io/en/rest-api/endpoints/sms#return-codes
downloads:
  - name: SevenIO_SMS.pbmx
    url: /assets/2025-07-31/SevenIO_SMS.pbmx
redirect_from:
  - /de/Pling-Die-Maschine-hat-gerade-eine-SMS-geschickt-mit-Peakboard-und-sevenio.html
permalink: /de/datenintegration/benachrichtigungen/seven-io-sms/
---
seven.io ist ein Gateway für Geschäftsnachrichten, dessen API mit einer einzigen HTTP-Anfrage und einem API-Schlüssel SMS verschickt, sodass eine Peakboard-Anwendung Menschen benachrichtigen kann, wenn eine Maschine Aufmerksamkeit braucht. In diesem Artikel legen wir den Schlüssel im seven-Portal an und bauen eine kleine App, die eine SMS an eine Telefonnummer schickt. Weitere Kanäle liegen in unserem Ordner [Benachrichtigungen](/de/datenintegration/benachrichtigungen/).

Eine der wichtigsten Aufgaben einer Peakboard-Anwendung ist die Kommunikation mit der Außenwelt. Im heutigen Artikel sehen wir uns die [seven-API](https://www.seven.io/en/products/sms-gateway-api/) an, einen Business-Messaging-Gateway-Dienst, mit dem Unternehmen ganz einfach SMS senden und empfangen können.

Zuerst erklären wir, wie die seven-API funktioniert. Danach bauen wir eine kleine Peakboard-Anwendung, die eine SMS an eine Telefonnummer schickt. Wer die API nicht nutzen möchte, findet bei seven außerdem einen [E-Mail-to-SMS-Dienst](https://www.seven.io/en/products/email-to-sms/).

## Das seven-Portal

Im seven-Portal lässt sich ein kostenloses Konto anlegen. Damit kann die API getestet werden, ohne etwas zu bezahlen. Für den produktiven Einsatz der API kann im Portal auch eine Zahlungsmethode hinterlegt werden. Außerdem lässt sich dort festlegen, wie eingehende SMS verarbeitet werden.

Jetzt bauen wir unsere Anwendung.

## API-Key

Zuerst erstellen wir einen seven-API-Key, der den Scope `SMS` abdeckt:

![seven-Portal, Seite Developer mit API Keys, dem Live-Schlüssel MySMSKey und einem Diagramm der API-Aufrufe für Peakboard](/assets/2025-07-31/010.png)

## Die Oberfläche

Für unsere Peakboard-Anwendung erstellen wir eine einfache Oberfläche mit zwei Textfeldern und einem Button:

![Peakboard-Designer-SMS-Bildschirm mit Nachrichtenfeld txtSMSText, einem Feld für die Telefonnummer und dem Button Send SMS](/assets/2025-07-31/020.png)

## Die API

Wir verwenden die [Legacy-Methode des SMS-Endpunkts von seven](https://docs.seven.io/en/rest-api/endpoints/sms#legacy).

Wir schicken einen `GET`-Request an den Endpunkt `/api/sms/` und legen die zu sendende SMS über Query-Parameter fest:

{% highlight url %}
https://gateway.seven.io/api/sms?to=#[to]#&from=#[from]#&text=#[text]#
{% endhighlight %}

| Query-Parameter | Beschreibung |
| --------------- | ----------- |
| `to`            | Die Telefonnummer, die die SMS empfängt.
| `from`          | Die Telefonnummer oder der Name des Absenders.
| `text`          | Der Inhalt der SMS.

Zur Authentifizierung übergeben wir außerdem den API-Key in einem Header namens `X-Api-Key`.

In den Building Blocks bauen wir mit einem Textplatzhalter-Block die richtige URL mit allen Query-Parametern zusammen:

![Peakboard-Building-Blocks-Skript sendet an gateway.seven.io/api/sms mit Platzhaltern to, from und text und Header X-Api-Key](/assets/2025-07-31/030.png)

In dieser Beispielanwendung werten wir die Antwort der API nicht aus, sondern schreiben sie nur ins Anwendungslog. Die API liefert einen Code zurück, an dem wir erkennen, ob der Aufruf erfolgreich war oder nicht. Mehr dazu steht in den [Rückgabecodes des SMS-Endpunkts](https://docs.seven.io/en/rest-api/endpoints/sms#return-codes).

Mehr über die seven-API im Allgemeinen findet sich in der [Dokumentation der seven-API](https://docs.seven.io/en).

## Ergebnis

Das war ein sehr einfaches Beispiel. Mit seven lässt sich noch viel mehr anstellen. Hier ein paar Ideen:
- Die seven-API funktioniert in allen Hub Flows. Es kann also sinnvoll sein, die Aufrufe der seven-API zentral in einem Hub Flow abzuwickeln statt in einer einzelnen Peakboard-Anwendung.
- Mit der seven-API lassen sich auch SMS empfangen und in einer Peakboard-Anwendung oder einem Hub Flow verarbeiten.
- Die seven-API kann außerdem [Sprachanrufe](https://docs.seven.io/en/rest-api/endpoints/voice#send-voice-call) tätigen. Man stelle sich vor, eine Maschine ruft den Vorgesetzten an und erklärt ihm die Details eines Problems. Wie cool ist das denn! Die API für Sprachnachrichten ist genauso einfach zu benutzen wie die SMS-API, die wir uns heute angesehen haben.

Dieser Screenshot zeigt die eingehende SMS, die unsere Anwendung über seven verschickt hat:

![Benachrichtigung auf dem Android-Sperrbildschirm mit der SMS, die die Peakboard-Anwendung über das seven-Gateway gesendet hat](/assets/2025-07-31/040.jpeg)
