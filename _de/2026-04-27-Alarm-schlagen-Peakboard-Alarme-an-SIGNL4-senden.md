---
title: "Alarme aus Peakboard an SIGNL4 senden"
description: "SIGNL4-Alarme aus Peakboard: Wir senden Alarme an den SIGNL4-Webhook, hängen Bilder an und lesen Quittierungen zurück, damit Peakboard die Reaktion kennt."
date: 2026-04-27 00:00:00 +0200
en_url: /data-integration/notifications/signl4/
tags: api
image: /assets/2026-04-27/title.png
bg_alternative: true
read_more_links:
  - name: SIGNL4-Website (Englisch)
    url: https://www.signl4.com
  - name: Peakboard im SIGNL4-Repository (Englisch)
    url: https://github.com/signl4/docs/blob/main/integrations/peakboard/peakboard.md
  - name: Dokumentation zum Webhook (Englisch)
    url: https://docs.signl4.com/integrations/webhook/webhook.html
  - name: Artikel rund um APIs (Englisch)
    url: /category/api
downloads:
  - name: SIGNL4DemoBoard.pbmx
    url: /assets/2026-04-27/SIGNL4DemoBoard.pbmx
redirect_from:
  - /de/Alarm-schlagen-Peakboard-Alarme-an-SIGNL4-senden.html
permalink: /de/datenintegration/benachrichtigungen/signl4/
---
SIGNL4 ist eine mobile Alarmierungsplattform, die Alarme per Push, SMS und Anruf zustellt und Bereitschaftspläne, Eskalation und Quittierung ergänzt, und Peakboard löst sie mit einem einfachen Webhook-Aufruf aus. In diesem Artikel richten wir SIGNL4 ein, senden Alarme aus einer Peakboard-Anwendung, hängen Bilder an und lesen die Quittierung zurück in Peakboard. Weitere Kanäle liegen in unserem Ordner [Benachrichtigungen](/de/datenintegration/benachrichtigungen/).

SIGNL4 ist eine mobile Alarmierungsplattform von [Derdack](https://www.derdack.com/), die die Lücke zwischen automatisierten Systemen und den Menschen schließt, die reagieren müssen. Sie stellt kritische Alarme per Push-Benachrichtigung, SMS und Sprachanruf zu. Dabei ist sie aber weit mehr als eine reine Benachrichtigungskanone. SIGNL4 bringt Bereitschaftsplanung, automatische Eskalation, Nachverfolgung von Quittierungen und Zusammenarbeit im Team direkt mit. Wird ein Alarm nicht innerhalb eines festgelegten Zeitfensters quittiert, eskaliert er automatisch an die nächste Person im Dienst - und das ist nur eine von vielen starken Funktionen, die die Plattform mitbringt.

Für industrielle Umgebungen ist das ein echter Gewinn. Stellen wir uns eine Peakboard-Anwendung vor, die auf dem Shopfloor Produktionskennzahlen, Maschinenzustände oder Sensordaten überwacht. Sobald ein kritischer Schwellenwert überschritten wird - ein Temperaturanstieg, ein stehendes Förderband oder eine OEE unter dem Zielwert - kann Peakboard direkt einen Alarm an SIGNL4 absetzen. Innerhalb von Sekunden bekommt der richtige Techniker eine Push-Benachrichtigung auf sein Smartphone, samt allem nötigen Kontext: welche Maschine, was passiert ist und wie ernst die Lage ist.

Die Integration selbst ist überraschend einfach. SIGNL4 stellt eine saubere REST-API bereit (im Grunde ein Webhook), die JSON-Payloads entgegennimmt. Da Peakboard HTTP-Aufrufe über Lua-Skripte und Building Blocks unterstützt, müssen wir für die Verbindung der beiden nur einen POST-Request mit den richtigen Daten zusammenbauen.

In diesem Artikel gehen wir die komplette Einrichtung durch: ein SIGNL4-Team anlegen, die Webhook-URL ermitteln und die Building Blocks in Peakboard zusammensetzen. Als schöne Erweiterung erstellen wir sogar eine Benachrichtigung mit angehängtem Live-Kamerabild.

## Das SIGNL4-Konto einrichten

Unsere Reise beginnt im Portal unter [account.signl4.com](https://account.signl4.com/). Die Grundkonfiguration besteht aus einem Team mit einem oder mehreren Teammitgliedern. SIGNL4 bietet eine riesige Zahl an Möglichkeiten, Teams, Teammitglieder und alle zugehörigen Prozesse zu organisieren. Für unsere Zwecke ist der wichtigste Bereich unter `Integration` -> `Distribution Roles` zu finden. Hier richten wir den eingehenden Webhook ein, der als zentraler Einstiegspunkt dient, um Benachrichtigungen in die Verteilkette zu schicken. Der wichtigste Wert ist hier die Team-ID, die in der oberen Ecke steht, wie der Pfeil im Screenshot unten zeigt. Diese ID brauchen wir später, wenn wir die Peakboard-Seite konfigurieren.

![SIGNL4-Portal, Integrations, Tab Distribution Rules mit einer Webhook-Regel namens Incoming Peakboard Messages](/assets/2026-04-27/signl4-portal-team-id-webhook-configuration.png)

## So funktioniert der Webhook

Der SIGNL4-Webhook ist ein einfacher REST-Endpunkt, der HTTP-POST-Requests unter `https://connect.signl4.com/webhook/<Team-ID>` entgegennimmt, wobei `<Team-ID>` die eindeutige Kennung unseres SIGNL4-Teams ist, die wir uns vorhin notiert haben. Um einen Alarm auszulösen, schicken wir einfach einen JSON-Payload mit dem Header `Content-Type: application/json` an diese URL. Hier ein typisches Beispiel:

{% highlight json %}
{
  "Title": "Server Problem",
  "Message": "Machine exploded at line 4",
  "Severity": 1
}
{% endhighlight %}

Die Felder `Title` und `Message` legen fest, was der Empfänger in der Benachrichtigung sieht. Das Feld `Severity` steuert die Priorität des Alarms - `1` steht für kritische Alarme, die sofortige Aufmerksamkeit erfordern, `2` für weniger dringende Warnungen. SIGNL4 leitet den Alarm automatisch an die diensthabenden Teammitglieder weiter und startet die Eskalationskette, wenn ihn niemand rechtzeitig quittiert.

## Demo in Peakboard

Der Screenshot unten zeigt die Building Blocks, die wir für den oben beschriebenen HTTP-POST brauchen. Wir verwenden einen Platzhalter-String, um den JSON-Body mit variablem Inhalt zu bauen, sodass die Alarmmeldung zur Laufzeit dynamisch zusammengesetzt werden kann.

![Peakboard Building Blocks, die einen HTTP-POST-Request mit JSON-Payload an den SIGNL4-Webhook senden](/assets/2026-04-27/peakboard-building-blocks-signl4-http-post.png)

Damit können wir alle nachgelagerten Prozesse auslösen, wie sie im SIGNL4-Portal definiert sind - zum Beispiel die Benachrichtigung an eine mobile App schicken, in der der diensthabende Techniker sie sofort sieht und darauf reagieren kann.

![Sperrbildschirm eines Smartphones mit SIGNL4-Push-Benachrichtigung Fire! aus Peakboard und dem Button Acknowledge darunter](/assets/2026-04-27/signl4-mobile-app-push-notification-alert.png)

## Die nächste Stufe: Bilder senden

In der nächsten Ausbaustufe nutzen wir einige fortgeschrittenere Funktionen auf Peakboard- und SIGNL4-Seite. Es ist ohne Weiteres möglich, dem Benachrichtigungsaufruf ein Bild anzuhängen, das dem Empfänger sofort visuellen Kontext liefert - zum Beispiel einen Schnappschuss einer Shopfloor-Kamera, der den tatsächlichen Zustand einer Maschine zeigt. Der HTTP-Aufruf ist allerdings etwas aufwendiger als zuvor.
Um ein Bild anzuhängen, müssen wir einen HTTP-POST mit Multipart-Body senden. Das heißt, wir setzen den Content-Type auf Multipart und kombinieren ihn mit einem Boundary-String, der die einzelnen Teile voneinander trennt. Der Content-Type-Header lautet `multipart/form-data; boundary=----Peakboard0815`, und der eigentliche Body folgt der Struktur im Beispiel unten. Neben Nachricht, Titel und Schweregrad fügen wir das Bild als Base64-kodierten String in den Body ein.


{% highlight text %}
------Peakboard0815
Content-Disposition: form-data; name="Title"

Fire!
------Peakboard0815
Content-Disposition: form-data; name="Message"

Machine is on Fire! But I'm fine!
------Peakboard0815
Content-Disposition: form-data; name="Severity"

1
------Peakboard0815
Content-Disposition: form-data; name="Photo"; filename="alert.png"
Content-Type: image/png
Content-Transfer-Encoding: base64

iVBORw0KGgoAAAANSUhEUgAAAAQAAAACCAIAAADwyuo0...
------Peakboard0815--
{% endhighlight %}

Der nächste Screenshot zeigt die Building Blocks, die diese Multipart-Nachricht dynamisch erzeugen. Das Base64-kodierte Bild stammt aus einem Bild-Control auf der Peakboard-Oberfläche. Dieses Bild-Control wiederum wird von einer Live-Kamera gespeist, genau wie wir es in [einem anderen Artikel](/de/hardware/kameras/kamera-einbinden/) erklärt haben. So enthält der Alarm immer einen Echtzeit-Schnappschuss der Situation.

![Peakboard Building Blocks, die einen Multipart-HTTP-POST mit Base64-kodiertem Kamerabild für SIGNL4 zusammensetzen](/assets/2026-04-27/peakboard-building-blocks-multipart-image-attachment.png)

Und hier das Ergebnis: Das Bild erscheint in der Benachrichtigung der mobilen App zusammen mit Titel, Nachricht und Schweregrad - so hat der Empfänger auf einen Blick ein vollständiges Bild des Alarms.

![Alarmdetails in der SIGNL4-App mit Severity 1 und Kamerabild einer brennenden Drehmaschine unter Attachments, aus Peakboard](/assets/2026-04-27/signl4-mobile-notification-with-camera-image.png)

## Noch eine Stufe weiter: Quittierung und Rückmeldung

Für diese letzte Stufe müssen wir über den Rückweg sprechen - also darüber, wie Informationen von SIGNL4 zurück zu Peakboard fließen. SIGNL4 unterstützt mehrere Wege, eine Meldung zu bearbeiten, zu quittieren oder zu eskalieren. Alle diese Optionen sind in der SIGNL4-Dokumentation zusammen mit zahlreichen Beispielen beschrieben. Wir konzentrieren uns hier auf einen Weg, die Quittierung an die Peakboard Box und/oder an den Endbenutzer zurückzuschicken, der den ursprünglichen Alarm ausgelöst hat.
Am besten bauen wir das, indem der Peakboard Hub eine Publish-Funktion bereitstellt und SIGNL4 diesen Endpunkt als Webhook aufruft. Dieses Prinzip haben wir bereits ausführlich in einem Artikel erklärt, in dem wir eine Azure Logic App gebaut haben, die eine Funktion auf einer Box aufruft: [Von der Cloud in die Werkshalle - Mit einer Azure Logic App über den Peakboard Hub auf Peakboard Boxen zugreifen](/de/peakboard-hub/hub-api/azure-logic-app/).

Dasselbe Muster lässt sich von SIGNL4 aus über die Funktion "Remote Actions" anwenden. Wir rufen einfach den bereitgestellten Endpunkt auf und können den Aufruf sogar parametrieren, um zusätzlichen Kontext mitzugeben, etwa wer den Alarm wann quittiert hat.

![Konfiguration einer SIGNL4 Remote Action, die zur Quittierung eines Alarms einen Webhook des Peakboard Hub aufruft](/assets/2026-04-27/signl4-remote-action-peakboard-hub-webhook.png)

