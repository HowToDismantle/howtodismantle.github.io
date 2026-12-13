---
title: "Teams-Nachrichten mit der Graph API aus Peakboard senden"
description: "Teams-Nachrichten mit der Graph API aus Peakboard senden: Gruppen- und Kanal-ID ermitteln, dann im Kanal posten. Mit Schritten, Screenshots und Download."
date: 2023-07-11 12:00:00 +0200
en_url: /microsoft-365/graph-api/send-teams-message/
tags: msgraph office365
image: /assets/2023-07-11/title.png
read_more_links:
  - name: Dokumentation der MS Graph API zu Send chatMessage in channel (Englisch)
    url: https://learn.microsoft.com/en-us/graph/api/channel-post-messages?view=graph-rest-1.0&tabs=http
  - name: MS Graph API - Grundlagen und erste Schritte
    url: /de/microsoft-365/graph-api/grundlagen/
downloads:
  - name: GraphSendMessageToTeamsGroup.pbmx
    url: /assets/2023-07-11/GraphSendMessageToTeamsGroup.pbmx
redirect_from:
  - /de/MS-Graph-API-Nachrichten-an-eine-Teams-Gruppe-senden.html
permalink: /de/microsoft-365/graph-api/teams-nachricht-senden/
---
Um mit der Microsoft Graph API eine Teams-Nachricht zu senden, schicken wir einen JSON-Body an den Endpunkt `/teams/{group-id}/channels/{channel-id}/messages`, mit einem delegierten Benutzer und der Berechtigung `ChannelMessage.Send`. In diesem Artikel ermitteln wir Gruppen- und Kanal-ID im Graph Explorer und senden die Nachricht aus einer Peakboard-Anwendung mit der MS Graph Extension.

Teams ist eines der besten Kommunikationswerkzeuge für Unternehmen. Dieser Artikel zeigt, wie sich mit der MS Graph API eine Teams-Nachricht aus einer Peakboard-Anwendung heraus senden lässt.

Die Grundlagen zur Verwendung der MS Graph API in Peakboard erklärt dieser Artikel: [MS Graph API - Grundlagen und erste Schritte](/de/microsoft-365/graph-api/grundlagen/)

## Gruppen-ID und Kanal-ID ermitteln

Später senden wir die Nachricht über einen API-Aufruf an Teams. Für diesen API-Aufruf brauchen wir die ID der Gruppe und die ID des Kanals, in dem die Nachricht gepostet werden soll. Am einfachsten lassen sich diese IDs mit dem MS Graph Explorer ermitteln.

### Gruppen-ID

Zuerst rufen wir diesen Endpunkt auf, um eine Liste aller verfügbaren Teams und Gruppen samt Metadaten zu erhalten:

{% highlight url %}
https://graph.microsoft.com/v1.0/groups
{% endhighlight %}

Hier die Antwort aus dem Graph Explorer. Die ID ist jeweils das erste Element jedes Listeneintrags.

![Bild](/assets/2023-07-11/010.png)

### Kanal-ID

Mit Hilfe der Gruppen-ID bauen wir einen weiteren Aufruf, der die Kanäle einer Gruppe auflistet. Beim Nachbauen muss die Gruppen-ID natürlich durch die eigene ersetzt werden:

{% highlight url %}
https://graph.microsoft.com/v1.0/teams/f2f256ca-7d65-410f-8b57-2fa0499e087a/allChannels
{% endhighlight %}

![Bild](/assets/2023-07-11/020.png)

## Die Datenquelle für den Aufruf anlegen

Jetzt wechseln wir auf die Peakboard-Seite und fügen dem Board eine Datenquelle vom Typ _User Function_ aus der MS-Graph-Extension hinzu. Wir geben die Client ID und die Tenant ID an. Außerdem müssen wir die Authentifizierung für den delegierten Benutzer einrichten. Dabei darf die Berechtigung `ChannelMessage.Send` nicht fehlen.

Dann klicken wir auf _Add function_, um eine Funktion für diese URL hinzuzufügen. Wie zu sehen ist, müssen Gruppen-ID und Kanal-ID in der URL angegeben werden.

{% highlight url %}
https://graph.microsoft.com/v1.0/teams/f2f256ca-7d65-410f-8b57-2fa0499e087a/channels/19:3f11d999d7674dc78fbad32e242869bc@thread.tacv2/messages
{% endhighlight %}

Die eigentliche Nachricht wird in einem JSON-formatierten Body gesendet. Er muss wie dieses Beispiel aussehen (Details stehen in der [Dokumentation](https://learn.microsoft.com/en-us/graph/api/channel-post-messages?view=graph-rest-1.0&tabs=http) von Microsoft).

{% highlight json %}
{
    "body": {
        "content": "I ain't got a lotta money but I got a lotta style."
    }
}
{% endhighlight %}

Wir wollen aber eine dynamische Nachricht senden, die der Endanwender selbst festlegt. Deshalb ersetzen wir die eigentliche Nachricht durch eine Variable `$s_message$`. Im nächsten Schritt sehen wir, wie diese Variable verwendet wird.

![Bild](/assets/2023-07-11/030.png)

## Den eigentlichen Aufruf bauen

Zum Schluss platzieren wir eine Textbox und einen _Send_-Button auf der Arbeitsfläche. Die Textbox braucht einen sinnvollen Namen (z. B. `MyMessage`), sonst können wir sie in unserem Code nicht ansprechen.

![Bild](/assets/2023-07-11/040.png)

Hier die Building Blocks hinter dem Button. Die Graph-Funktion findet sich auf der rechten Seite und lässt sich auf die Building-Blocks-Arbeitsfläche ziehen. Dank der Variable, die wir vorhin im JSON-Body des Graph-Aufrufs platziert haben, ist die Signatur der Funktion leicht zugänglich. Wir ziehen einfach die Textbox auf den Parameter `message` des Funktionsaufrufs. Das war's.

![Bild](/assets/2023-07-11/050.png)

Hier das Endergebnis:

![Bild](/assets/2023-07-11/060.gif)
