---
title: "Peakboard Boxen aus einer Azure Logic App ansteuern"
description: "Eine Azure Logic App erreicht Peakboard Boxen in der Fertigung über die Hub API. Wir bauen in Azure einen Workflow, der Funktionen einer Peakboard-App aufruft."
date: 2025-02-05 00:00:00 +0200
en_url: /peakboard-hub/hub-api/azure-logic-app/
tags: peakboardhubapi peakboardhub
image: /assets/2025-02-05/title.png
image_header: /assets/2025-02-05/title_landscape.png
read_more_links:
  - name: Cracking the code - Teil I - Erste Schritte mit der Peakboard Hub API
    url: /de/peakboard-hub/hub-api/erste-schritte/
downloads:
  - name: AlarmScreen.pbmx
    url: /assets/2025-01-04/AlarmScreen.pbmx 
redirect_from:
  - /de/Von-der-Cloud-in-die-Werkshalle-Mit-einer-Azure-Logic-App-ueber-den-Peakboard-Hub-auf-Peakboard-Boxen-zugreifen.html
permalink: /de/peakboard-hub/hub-api/azure-logic-app/
---
Eine Azure Logic App kann über die Peakboard Hub API Funktionen in einer Peakboard-Anwendung in der Fertigung aufrufen, und die gesicherte Verbindung des Hub durch die Werks-Firewall bringt den Aufruf zur Box. In diesem Artikel bauen wir einen einfachen Logic-App-Workflow, der die Alarm-Anwendung aus unserem [Artikel zum Aufruf von Funktionen](/de/peakboard-hub/hub-api/funktionen-aufrufen/) auslöst.

Mit dem Peakboard Hub Online lassen sich Cloud-Apps und Cloud-Dienste ganz einfach mit Anwendungen verbinden, die direkt am Arbeitsplatz eines Werkers in der Fabrik laufen. Das ist einer der größten Vorteile, wenn wir Peakboard Boxen mit dem Hub verbinden. In diesem Artikel zeigen wir, wie wir mit einer Azure Logic App einen einfachen Workflow bauen, der Funktionen in einer Peakboard-Anwendung aufruft. Die Möglichkeiten dieser Technik sind schier grenzenlos.

Die Azure Logic App kommuniziert über die Standard-Hub-API mit dem Hub. Und der Hub hat eine sichere Verbindung durch die Firewall der Fabrik des Kunden hindurch bis zur Box. Damit lässt sich die Lücke zwischen Cloud-Diensten bzw. Cloud-Apps und allem, was im hochgesicherten Bereich der Produktions-IT sitzt, absolut sicher überbrücken.

## Die Peakboard-Anwendung und weitere Voraussetzungen

Als Peakboard-Anwendung verwenden wir die Alarm-App, die wir in unserem Artikel über das [Aufrufen von Funktionen mit der Peakboard Hub API](/de/peakboard-hub/hub-api/funktionen-aufrufen/) gebaut haben. Die App stellt eine Funktion namens `SubmitAlarm` bereit. Diese Funktion zeigt für eine bestimmte Anzahl von Sekunden eine Meldung auf dem Bildschirm an. Die Meldung und die Anzahl der Sekunden sind die Parameter der Funktion.

Mit der Logic App wollen wir diese Funktion auf der Box auslösen. Die Logik der Funktion ist einfach:

![Bild](/assets/2025-02-05/020.png)

Die Box, die wir verwenden wollen, ist im Peakboard Hub registriert:

![Bild](/assets/2025-02-05/030.png)

Außerdem brauchen wir einen API-Key mit mindestens dem Scope `write:box`. Damit darf ein Drittaufrufer (wie die Logic App) die Funktion auf der Box ausführen.

![Bild](/assets/2025-02-05/040.png)

## Die Logic App bauen

Das muss die Logic App tun, um die Funktion auf der Box aufzurufen:

1. Sich mit unserem API-Key an der Hub API authentifizieren.
2. Den zurückgelieferten JSON-String parsen.
3. Die Hub API aufrufen, um die Funktion auf der Box auszuführen.

Wir legen im Azure-Portal eine neue Logic App an. Dann fügen wir den ersten HTTP-Aufruf hinzu, wie im folgenden Screenshot zu sehen. Der Endpunkt `GET /auth/token` erwartet den API-Key in einem Header namens `apiKey`.

![Bild](/assets/2025-02-05/050.png)

Das Access Token kommt im JSON-String des Response-Bodys zurück. Um das Token verfügbar zu machen, verwenden wir in der Logic App einen Baustein "Parse JSON". Hier das Schema zum Parsen des JSON-Strings:

{% highlight json %}
{
    "type": "object",
    "properties": {
        "accessToken": {
            "type": "string"
        }
    }
}
{% endhighlight %}

![Bild](/assets/2025-02-05/060.png)

Um die Alarmanfrage abzuschicken, rufen wir den Endpunkt `POST /box/function` auf. Der Body der Anfrage ist ein JSON-String, der Box, Funktion und Parameter angibt:

{% highlight json %}
{
  "boxId": "PB0000PT",
  "functionName": "SubmitAlarm",
  "parameters": [
    {
      "name": "AlarmTime",
      "value": 10
    },
    {
      "name": "AlarmMessage",
      "value": "We have a serious problem here"
    }
  ]
}
{% endhighlight %}

So sieht der Aufruf im Designmodus aus.

![Bild](/assets/2025-02-05/070.png)

Der zusätzliche Header `Authorization` ist eine einfache Verkettung des Begriffs `Bearer ` mit dem Token, das wir im vorherigen Parse-Schritt aus dem JSON-String extrahiert haben.

![Bild](/assets/2025-02-05/080.png)

Natürlich fangen wir in unserem Beispiel keinerlei Exceptions oder andere mögliche Probleme ab. So bleibt das Beispiel leicht verständlich. In einer echten Anwendung müssen wir berücksichtigen, dass die Authentifizierung fehlschlagen oder die Box nicht erreichbar sein kann.

## Ergebnis

Wir können das Ganze testen, indem wir die Logic App manuell ausführen. Wenn es keine Probleme gibt, sollten alle Schritte des Workflows einen grünen Haken haben.

![Bild](/assets/2025-02-05/090.png)

Die Alarmanfrage wird an die Box übermittelt und auf dem Bildschirm angezeigt:

![Bild](/assets/2025-02-05/100.png)
