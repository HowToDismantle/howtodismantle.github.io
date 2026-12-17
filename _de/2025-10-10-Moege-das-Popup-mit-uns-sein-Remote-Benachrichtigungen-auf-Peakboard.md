---
title: "Alarme aus der Ferne an eine Peakboard-Anwendung senden"
description: "Alarme direkt an eine Peakboard Box im selben Netz: Wir bauen eine App mit freigegebener Alarmfunktion, legen einen Box-Benutzer an und rufen sie von außen auf."
date: 2025-10-10 05:00:00 +0300
en_url: /data-integration/notifications/remote-alerts/
tags: api
image: /assets/2025-10-10/title.png
image_header: /assets/2025-10-10/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Cracking the code - Teil II - Funktionen per Peakboard Hub API aus der Ferne aufrufen
    url: /de/peakboard-hub/hub-api/funktionen-aufrufen/
downloads:
  - name: PopupMessage.pbmx
    url: /assets/2025-10-10/PopupMessage.pbmx
redirect_from:
  - /de/Moege-das-Popup-mit-uns-sein-Remote-Benachrichtigungen-auf-Peakboard.html
permalink: /de/datenintegration/benachrichtigungen/alarme-aus-der-ferne/
---
Wenn eine Peakboard Box im selben Netzwerk erreichbar ist, kann eine externe Anwendung eine freigegebene Funktion der laufenden Peakboard-Anwendung direkt aufrufen, ohne Hub API, und einen Alarm auf dem Bildschirm anzeigen. In diesem Artikel bauen wir eine App mit Alarmfunktion, legen einen Box-Benutzer für den Aufruf an und lösen den Alarm aus einer externen Anwendung aus. Boxen außerhalb des Netzwerks erreicht die [Hub API](/de/peakboard-hub/hub-api/funktionen-aufrufen/).

In einem früheren Artikel haben wir gezeigt, wie wir über die Peakboard Hub API [eine Benachrichtigung an eine Peakboard Box senden](/de/peakboard-hub/hub-api/funktionen-aufrufen/). Diese Methode ist sehr nützlich, wenn die Peakboard Box (oder BYOD-Instanz) vom Aufrufer nicht direkt erreichbar ist oder ihre IP-Adresse nicht bekannt ist. Sie funktioniert sogar mit entfernten Boxen, solange diese mit dem Peakboard Hub Online verbunden sind.

Was aber, wenn sich alles in einem einzigen Standort befindet und wir die Box direkt erreichen können? Dann brauchen wir die Hub API überhaupt nicht. Wir können die Benachrichtigung einfach direkt an die Box schicken. Wie das geht, zeigen wir im heutigen Artikel.

## Die Peakboard-Anwendung bauen

Zuerst bauen wir eine einfache Peakboard-Anwendung, die dem Benutzer eine Benachrichtigung anzeigen kann. Der Benutzer kann außerdem auf einen Button tippen, um die Benachrichtigung zu schließen.

Das folgende Video zeigt die fertige Anwendung: Eine externe Anwendung schickt eine Benachrichtigung, und der Benutzer tippt auf den Button, um sie zu schließen:

![Peakboard-App empfängt über die Shared Function SubmitNotification eine Remote-Meldung, die per Button geschlossen wird](/assets/2025-10-10/result.gif)

### Controls hinzufügen
Wir fügen ein großes Text-Control hinzu, in dem die Benachrichtigungen angezeigt werden. Dann fügen wir einen Button hinzu, auf den der Benutzer tippen kann, um die Benachrichtigung zu schließen.

Beide Controls sind standardmäßig ausgeblendet. Textfeld und Button erscheinen erst, wenn die Anwendung eine Benachrichtigung empfängt (siehe die Funktion `SubmitNotification` weiter unten).

Damit der Button funktioniert, konfigurieren wir sein *Tapped*-Skript so, dass es Folgendes tut:
1. Das Text-Control ausblenden.
1. Das Button-Control ausblenden.

![Peakboard-Canvas mit Meldungstext N/A und Button Confirm, dessen Tapped-Skript txtMessage und btnConfirm unsichtbar schaltet](/assets/2025-10-10/peakboard-notification-controls.png)

### Benachrichtigungsfunktion hinzufügen

Jetzt legen wir eine Funktion an, über die externe Anwendungen eine Benachrichtigung senden können. Wir erstellen eine Funktion namens `SubmitNotification`. Diese Funktion nimmt einen Parameter `Message` entgegen, der den Text der Benachrichtigung enthält. Wird die Funktion aufgerufen, passiert Folgendes:
1. Das Button-Control wird eingeblendet.
1. Das Text-Control wird eingeblendet.
1. Das Text-Control erhält den Wert des Parameters `Message`.

Außerdem markieren wir die Funktion als *Shared function*, damit externe Anwendungen sie aufrufen können.

![Peakboard-Funktion SubmitNotification mit Parameter Message, aktivierter Shared function und API-Aufruf über Port 40405](/assets/2025-10-10/peakboard-shared-function-settings.png)

### Deployment

Mehr brauchen wir für die Anwendung nicht. Jetzt deployen wir sie auf eine Box (oder BYOD-Instanz), wo sie darauf wartet, dass eine externe Anwendung die Funktion `SubmitNotification` aufruft.

## Einen neuen Box-Benutzer anlegen

Damit unsere externe Anwendung `SubmitNotification` aufrufen kann, muss sie sich bei der Peakboard Box authentifizieren. Das Administratorkonto der Box ist dafür nicht die richtige Wahl, weil es weit mehr Rechte hat als nötig.

Stattdessen gehen wir in die Einstellungen unserer Peakboard Box und [legen einen neuen Benutzer mit einer neuen Rolle an](https://help.peakboard.com/administration/en-user-administration.html), die nur das Aufrufen von Funktionen erlaubt. Das Aufrufen einer Funktion gehört zu den Berechtigungen *Read Data* und *Write Data*.

![Peakboard Box Settings, Reiter Users and roles: Benutzer ExternalCaller mit Rolle Caller, nur mit Read data und Write data](/assets/2025-10-10/peakboard-box-user-permissions.png)

## Eine externe Anwendung erstellen

Nun erstellen wir eine externe Anwendung, die eine Benachrichtigung an unsere Peakboard-Anwendung schickt.

### Ein C#-Programm bauen

Wir wollen die Funktion `SubmitNotification` aufrufen. Weil wir sie als Shared function markiert haben, stellt die Peakboard-Anwendung automatisch einen HTTP-Endpunkt in unserem lokalen Netzwerk bereit.

Die URL für den Endpunkt einer Funktion sieht so aus:
```url
http://<BoxNameOrIP>:40404/api/functions/<FunctionName>
```

Die genaue URL des Endpunkts steht auch in den Einstellungen des Funktionsskripts, direkt neben der Checkbox *Shared function*, die wir vorhin aktiviert haben.

Der Endpunkt ist geschützt, also müssen wir uns per [Basic Access Authentication](https://en.wikipedia.org/wiki/basic_access_authentication) authentifizieren. Dafür verwenden wir die Zugangsdaten des Benutzers `ExternalCaller`, den wir vorhin angelegt haben. Das ist deutlich sicherer, als die Zugangsdaten des Administratorkontos zu verwenden.

Im Request-Body übergeben wir den Wert für den Parameter `Message`. In diesem Fall ist das die Nachricht `The roof is on fire!`.

{% highlight csharp %}
var url = "http://comicbookguy:40404/api/functions/SubmitNotification";
var payload = "{\"Message\": \"The roof is on fire!\"}";

using (var client = new HttpClient())
{
    // Add the Basic Authentication header.
    var username = "ExternalCaller";
    var password = "XXX";
    var byteArray = Encoding.ASCII.GetBytes($"{username}:{password}");
    client.DefaultRequestHeaders.Authorization =
        new System.Net.Http.Headers.AuthenticationHeaderValue("Basic", Convert.ToBase64String(byteArray));

    // Set the request body.
    var content = new StringContent(payload, Encoding.UTF8, "application/json");

    // Wait for the response and print it once it arrives.
    var response = await client.PostAsync(url, content);
    var responseString = await response.Content.ReadAsStringAsync();
    Console.WriteLine($"Response: {response.StatusCode} - {responseString}");
}
{% endhighlight %}

### Alternative in Python

Natürlich muss die Anwendung nicht in C# geschrieben sein. Hier dasselbe Programm in Python:

{% highlight python %}
import requests
from requests.auth import HTTPBasicAuth

def main():
    url = "http://comicbookguy:40404/api/functions/SubmitNotification"
    payload = {"Message": "The roof is on fire!"}
    username = "ExternalCaller"
    password = "xxx"

    response = requests.post(
        url,
        json=payload,
        auth=HTTPBasicAuth(username, password)
    )

    print(f"Response: {response.status_code} - {response.text}")

if __name__ == "__main__":
    main()
{% endhighlight %}


## Fazit

Wenn wir jetzt unsere C#-Anwendung ausführen, die die Funktion `SubmitNotification` aufruft, sehen wir, wie die Benachrichtigung auf dem Bildschirm erscheint:

![Peakboard-App empfängt über die Shared Function SubmitNotification eine Remote-Meldung, die per Button geschlossen wird](/assets/2025-10-10/result.gif)
