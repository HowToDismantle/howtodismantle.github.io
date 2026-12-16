---
title: "Nachrichten aus Peakboard an Slack senden"
description: "Slack-Nachrichten aus Peakboard: Wir legen eine Slack-App mit eingehendem Webhook an und lassen eine Peakboard-Anwendung Maschinenalarme in einen Kanal posten."
date: 2025-10-26 05:00:00 +0000
en_url: /data-integration/notifications/slack/
tags: api
image: /assets/2025-10-26/title.png
image_header: /assets/2025-10-26/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Slack-Apps (Englisch)
    url: https://api.slack.com/apps
  - name: Eingehende Webhooks verwenden (Englisch)
    url: https://docs.slack.dev/messaging/sending-messages-using-incoming-webhooks
downloads:
  - name: SendSlackMessage.pbmx
    url: /assets/2025-10-26/SendSlackMessage.pbmx
redirect_from:
  - /de/Flurfunk-aus-der-Werkshalle-in-Echtzeit-Peakboard-an-Slack.html
permalink: /de/datenintegration/benachrichtigungen/slack/
---
Peakboard postet Nachrichten in einen Slack-Kanal über einen eingehenden Webhook einer Slack-App, eine URL, die eine JSON-Nachricht per einfachem HTTP-Aufruf annimmt. In diesem Artikel legen wir Slack-App und Webhook an und bauen eine Peakboard-Anwendung, die Alarme einer Schweißmaschine an den Kanal schickt. Weitere Kanäle liegen in unserem Ordner [Benachrichtigungen](/de/datenintegration/benachrichtigungen/).

Viele Peakboard-Anwendungen drehen sich um die Kommunikation mit der Außenwelt. Im heutigen Artikel geht es darum, wie wir aus einer Peakboard-Anwendung heraus Slack-Nachrichten verschicken. Ein typisches Beispiel: Die Anwendung ist mit einer Maschine verbunden, etwa per OPC UA, verarbeitet deren Informationen, erzeugt daraus Alarme und schickt sie an Slack.

Wir gehen dabei in zwei Schritten vor: Zuerst richten wir in den Slack-Einstellungen eine App ein, und im zweiten Schritt löst eine Peakboard-Anwendung einen eingehenden Webhook aus, um eine Nachricht in einen Channel zu schicken. Nehmen wir an, die Peakboard-Anwendung spricht mit einer Schweißmaschine und meldet bestimmte Alarme an Slack.

## Die Slack-App einrichten

Bevor wir Nachrichten in einen Slack-Channel posten können, müssen wir zuerst eine Slack-App einrichten. Das geht unter diesem [Link](https://api.slack.com/apps).

Als Erstes legen wir eine neue App von Grund auf an.

![Slack-Seite der Apps mit Create New App und Dialog Create an app mit der Option From scratch für die Peakboard-Anbindung](/assets/2025-10-26/slack-create-app-from-scratch.png)

Dann geben wir ihr einen Namen und verbinden sie mit unserem Slack-Workspace. Neben dem Namen ist es immer eine gute Idee, auch ein Icon hochzuladen, damit die App schöner aussieht.

![Slack-Dialog Name app and choose workspace mit dem App-Namen Welding Machine X4812-C12 für Nachrichten aus Peakboard](/assets/2025-10-26/slack-app-name-and-workspace.png)

Auf der linken Seite klicken wir auf Incoming Webhooks und aktivieren die eingehenden Webhooks. Danach können wir einen neuen Webhook anlegen und die erzeugte URL in die Zwischenablage kopieren.

![Slack-App-Einstellungen mit aktivierten Incoming Webhooks und einer Webhook-URL für den Kanal machinealerts für Peakboard](/assets/2025-10-26/slack-enable-incoming-webhooks.png)

## Die Peakboard-Anwendung bauen

In unserer Anwendung platzieren wir eine Textbox und einen Button auf dem Bildschirm. Wichtig ist, der Textbox einen Namen zu geben, damit wir sie später im Skript ansprechen können.

![Peakboard Designer mit dem Textfeld My Text namens txtMessageText und dem Button Send Alarm Message to Slack darunter](/assets/2025-10-26/peakboard-app-text-box-setup.png)

Der folgende Screenshot zeigt, wie der Webhook mit den Building Blocks aufgerufen wird. Wir verwenden einfach einen HTTP Call Building Block mit der Aufrufmethode HTTP POST. Der eigentliche Body ist recht simpel, weil wir nur unsere Nachricht transportieren: `{ "text": "My Message" }`. Die Nachricht wird über einen Platzhalter-Building-Block durch den tatsächlichen Inhalt der Benutzereingabe ersetzt.

![Peakboard-Building-Blocks-HTTP-POST an die Slack-Webhook-URL mit JSON-Body text, gefüllt aus dem Textfeld txtMessageText](/assets/2025-10-26/peakboard-http-call-webhook-setup.png)

## Ergebnis

Die nächsten beiden Screenshots zeigen das Ergebnis in Aktion. Zuerst tippen wir die Nachricht ein, die wir verschicken wollen, und senden sie dann ab.

![Peakboard-Anwendung mit eingegebener Nachricht Machine is on fire! Please act now!! über dem Button Send Alarm Message](/assets/2025-10-26/peakboard-send-message-interface.png)

Der eingehende Webhook wird ausgelöst und erzeugt die Nachricht in dem Slack-Channel, den wir vorhin beim Anlegen der App in den Slack-Einstellungen festgelegt haben.

![Slack-Kanal machinealerts zeigt die Nachricht Machine is on fire!, gepostet von der App Welding Machine aus Peakboard](/assets/2025-10-26/slack-channel-message-result.png)

Unter diesem [Link](https://docs.slack.dev/messaging/sending-messages-using-incoming-webhooks) findet sich die Dokumentation zu dem Verfahren, das wir gerade verwendet haben. Es gibt noch viele weitere Formatierungsmöglichkeiten, mit denen sich die Nachrichten an Slack anreichern lassen.
