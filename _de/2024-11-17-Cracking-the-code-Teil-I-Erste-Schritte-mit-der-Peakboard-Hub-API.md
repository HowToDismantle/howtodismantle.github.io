---
title: "Erste Schritte mit der Peakboard Hub API"
description: "Die Peakboard Hub API verbindet Peakboard Hub mit anderen Systemen. Wir erstellen einen API-Schlüssel, tauschen ihn gegen ein Token und listen die Boxen auf."
date: 2024-11-17 12:00:00 +0200
en_url: /peakboard-hub/hub-api/getting-started/
tags: api peakboardhub peakboardhubapi
image: /assets/2024-11-17/title.png
image_header: /assets/2024-11-17/title_landscape.png
read_more_links:
  - name: Cracking the code - Teil II - Funktionen per Peakboard Hub API aus der Ferne aufrufen
    url: /de/peakboard-hub/hub-api/funktionen-aufrufen/
  - name: Cracking the code - Teil III - Listen mit der Peakboard Hub API lesen und schreiben
    url: /de/peakboard-hub/hub-api/listen/
downloads:
  - name: PeakboardHubAPIPart1.cs
    url: /assets/2024-11-17/PeakboardHubAPIPart1.cs
redirect_from:
  - /de/Cracking-the-code-Teil-I-Erste-Schritte-mit-der-Peakboard-Hub-API.html
permalink: /de/peakboard-hub/hub-api/erste-schritte/
---
Die Peakboard Hub API ist die REST-Schnittstelle von Peakboard Hub: Ein API-Schlüssel, der zu einer Benutzergruppe gehört, wird gegen ein Zugriffstoken getauscht, und dieses Token berechtigt Aufrufe für Boxen, Listen, Alarme und mehr. Im ersten Teil unserer Reihe zur [Hub API](/de/peakboard-hub/hub-api/) erstellen wir den Schlüssel, authentifizieren uns und listen mit dem ersten Aufruf die Boxen am Hub auf.

Seit seinem offiziellen Release im Jahr 2022 wird der Peakboard Hub bei Kunden immer beliebter. Ursprünglich war er nur als Administrationsoberfläche für Umgebungen mit mehr als 20 Boxen gedacht. Inzwischen sind viele weitere Funktionen dazugekommen, und es gibt auch ein SaaS-Angebot für Kunden, die ihren Hub nicht selbst on premises betreiben möchten.

Ende 2024 hat Peakboard eine offizielle API für den Peakboard Hub eingeführt. Mit dieser API lässt sich der Peakboard Hub an unzählige andere Systeme anbinden, insbesondere in der Cloud. Heute starten wir eine neue Artikelserie, die zeigt, was mit der API möglich ist und wie sie sich integrieren lässt.

## Der API-Key

Als Erstes brauchen wir einen API-Key für den Peakboard Hub.
Ein API-Key gehört zu einer Benutzergruppe. Ein Key kann also nur auf die Listen, Boxen, Alerts usw. zugreifen, die für die entsprechende Benutzergruppe verfügbar sind.

Um einen neuen API-Key anzulegen, gehen wir zu den Benutzergruppen einer Organisation und suchen dort die Liste der Keys. Dann klicken wir auf **Add**.

![Organization-Seite im Peakboard Hub mit Listen wie StockInfo und Booking, der Link Add unter API KEYS ist eingekreist](/assets/2024-11-17/010.png)

Wir legen den Scope des Keys fest (z. B. beschränkt auf das reine Lesen von Listen) und dazu die Gültigkeitsdauer. Es ist zwar möglich, einen Key zu erzeugen, der nie abläuft, aber Best Practice ist ein Ablaufdatum und eine regelmäßige Erneuerung des Keys.

![Dialog Add Api Key im Peakboard Hub mit allen sechs Scopes von read:lists bis write:box und einer Laufzeit von 90 Tagen](/assets/2024-11-17/020.png)

Nachdem der neue Key angelegt ist, kopieren wir ihn.

![Tabelle API KEYS im Peakboard Hub mit neuem Schlüssel mit 6 Scopes, Ablauf in 90 Tagen und Aktionen zum Kopieren](/assets/2024-11-17/030.png)

## Basis-URL

Die Basis-URL der API hängt davon ab, ob wir den Peakboard Hub Online oder den Peakboard Hub on premises verwenden.

Für den Peakboard Hub Online lautet die Basis-URL `https://api.peakboard.com`.

Beim Peakboard Hub on premises hängt die Basis-URL von der Konfiguration ab. Sie lässt sich in der IIS-Konsole nachsehen. Der folgende Screenshot zeigt die Standardkonfiguration, in der die Hub API als eigene Site unter Port 20688 läuft. Die Basis-URL lautet also `http://<MyHubSerer>:20688`.

![IIS-Manager mit ausgewählter Site PeakboardHubApi eines lokalen Peakboard Hubs, Browse *:20688 (http) ist rot eingekreist](/assets/2024-11-17/035.png)

## Authentifizierung

Bevor wir den ersten API-Aufruf machen können, müssen wir unseren API-Key in ein Access Token umwandeln. Dafür verwenden wir den öffentlichen API-Endpunkt `/public-api/v1/auth/token`.

Er erwartet unseren API-Key im Header des Requests. Bei Erfolg liefert er einen JSON-String zurück, der ein `accessToken` enthält, das wir später verwenden können.

Der folgende Code zeigt den Authentifizierungsablauf in C#. Die komplette [CS-Datei](/assets/2024-11-17/PeakboardHubAPIPart1.cs) zu diesem Beispiel steht zum Download bereit. Für die JSON-Operationen verwenden wir das NuGet-Paket Newtonsoft.Json.

{% highlight cs %}
using Newtonsoft.Json.Linq;

const string BaseURL = "https://api.peakboard.com";
const string APIKey = "XXX";

using (HttpClient client = new HttpClient())
{
    client.DefaultRequestHeaders.Add("apiKey",APIKey);
    HttpResponseMessage response = client.GetAsync(BaseURL + "/public-api/v1/auth/token").Result;
    var responseBody = response.Content.ReadAsStringAsync().Result;
    if (response.IsSuccessStatusCode)
    {
        var rawdata = JObject.Parse(responseBody);
        client.DefaultRequestHeaders.Add("Authorization", "Bearer " + rawdata["accessToken"]?.ToString());
        client.DefaultRequestHeaders.Remove("apiKey");
        Console.WriteLine("Access Token succesfully received " + rawdata["accessToken"]?.ToString());
    }
    else                {
        Console.WriteLine("Error during authentification");
        Console.WriteLine(responseBody.ToString());
        return;
    }

    // Do something useful and call a real API

    Console.WriteLine("Finished, yay!");
}
{% endhighlight %}

So funktioniert das Skript:

1. Den Endpunkt `auth/token` aufrufen, mit dem Key im Header.
1. Das Token aus der Antwort holen.
1. Das Token für alle weiteren Aufrufe in den Header setzen. Den API-Key für die weiteren Aufrufe aus dem Header entfernen, weil wir ihn nur für den Endpunkt `auth/token` gebraucht haben.

Nach diesem Ablauf ist das `HttpClient`-Objekt bereit für jeden API-Aufruf, der im Scope des API-Keys liegt.

## Der eigentliche API-Aufruf

Für den eigentlichen API-Aufruf verwenden wir das Client-Objekt weiter. Im folgenden Beispiel listen wir alle Boxen auf, die im Hub registriert sind, indem wir den Endpunkt `/public-api/v1/box` aufrufen. Anschließend durchlaufen wir den deserialisierten JSON-String in einer Schleife.

{% highlight cs %}
response = client.GetAsync(BaseURL + "/public-api/v1/box").Result;
responseBody = response.Content.ReadAsStringAsync().Result;

if (response.IsSuccessStatusCode)
{
    JArray rawlist = JArray.Parse(responseBody);
    Console.WriteLine($"Found {rawlist.Count} boxes");
    foreach(var row in rawlist)
        Console.WriteLine($"{row["name"]} - {row["boxID"]} - {row["runtimeVersion"]} - {row["state"]}");
}
else
    Console.WriteLine("Error during call -> " + response.StatusCode + response.ReasonPhrase);
{% endhighlight %}

Die Konsolenausgabe sollte so aussehen. Wie zu sehen ist, sind alle Boxen bis auf eine offline.

![Konsolenausgabe des Peakboard-Hub-API-Beispiels mit 10 Boxen samt Name, ID und Version, alle Querying außer einer mit Running](/assets/2024-11-17/040.png)

## Liste der Hub-API-Endpunkte

Hier eine Liste der Endpunkte, die in Version 1 der Peakboard Hub API derzeit verfügbar sind. Wir gehen alle diese Endpunkte in verschiedenen Artikeln durch.

| Endpunkt            | Op.           | Beschreibung                                       | Weitere Informationen                                                                                              |
| ------------------- | ------------- | -------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| `/v1/auth/token`    | `GET`         | Den API-Key in ein Access Token umwandeln.         | Siehe diesen Artikel.                                                                                              |
| -------------       | ------------- | -------------                                      | -------------                                                                                                      |
| `/v1/box`           | `GET`         | Alle Boxen der Gruppe auflisten.                   | Siehe diesen Artikel.                                                                                              |
| `/v1/box/functions` | `GET`         | Alle Shared Functions einer Box auflisten.         | [Funktionen aus der Ferne aufrufen](/de/peakboard-hub/hub-api/funktionen-aufrufen/)                    |
| `/v1/box/function`  | `POST`        | Eine Shared Function auf einer Box ausführen.      | [Funktionen aus der Ferne aufrufen](/de/peakboard-hub/hub-api/funktionen-aufrufen/)                    |
| -------------       | ------------- | -------------                                      | -------------                                                                                                      |
| `/v1/box/lists`     | `GET`         | Alle Listen einer Box auflisten.                   |                                                                                                                    |
| `/v1/box/lists`     | `PUT`         | Daten in einer Liste auf einer Box ändern.         |                                                                                                                    |
| `/v1/box/lists`     | `DELETE`      | Datensätze einer Liste auf einer Box löschen.      |                                                                                                                    |
| `/v1/box/lists`     | `POST`        | Einer Liste auf einer Box eine Datenzeile hinzufügen. |                                                                                                                 |
| -------------       | ------------- | -------------                                      | -------------                                                                                                      |
| `/v1/box/variables` | `GET`         | Alle Variablen einer Box auflisten.                |                                                                                                                    |
| `/v1/box/variables` | `PUT`         | Den Wert einer Variable auf einer Box ändern.      |                                                                                                                    |
| -------------       | ------------- | -------------                                      | -------------                                                                                                      |
| `/v1/lists`         | `GET`         | Alle Listen im Hub auflisten.                      | [Hub-Listen lesen und schreiben](/de/peakboard-hub/hub-api/listen/) |
| `/v1/lists/list`    | `POST`        | Daten einer Hub-Liste über SQL zurückliefern.      | [Hub-Listen lesen und schreiben](/de/peakboard-hub/hub-api/listen/) |
| `/v1/lists/list`    | `GET`         | Daten einer Hub-Liste zurückliefern.               |                                                                                                                    |
| `/v1/lists/items`   | `POST`        | Einer Hub-Liste einen neuen Datensatz hinzufügen.  | [Hub-Listen lesen und schreiben](/de/peakboard-hub/hub-api/listen/) |
| `/v1/lists/items`   | `PUT`         | Die Daten eines Datensatzes in einer Hub-Liste ändern. | [Hub-Listen lesen und schreiben](/de/peakboard-hub/hub-api/listen/) |
| `/v1/lists/items`   | `DELETE`      | Einen Datensatz aus einer Hub-Liste löschen.       | [Hub-Listen lesen und schreiben](/de/peakboard-hub/hub-api/listen/) |
