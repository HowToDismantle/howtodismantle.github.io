---
title: "Peakboard Hub API v2 und was sich gegenüber v1 ändert"
description: "Die Peakboard Hub API v2 bringt neue Endpunkte. Wir zeigen die zwei wichtigsten: einen Schnappschuss einer laufenden Box und Dateien in den Hub und heraus."
date: 2026-07-20 00:00:00 +0200
en_url: /peakboard-hub/hub-api/v2/
tags: peakboardhubapi peakboardhub
image: /assets/2026-07-20/title.png
image_header: /assets/2026-07-20/title.png
bg_alternative: true
read_more_links:
  - name: Cracking the code - Teil I - Erste Schritte mit der Peakboard Hub API
    url: /de/peakboard-hub/hub-api/erste-schritte/
  - name: Cracking the code - Teil II - Funktionen per Peakboard Hub API aus der Ferne aufrufen
    url: /de/peakboard-hub/hub-api/funktionen-aufrufen/
  - name: Cracking the code - Teil III - Listen mit der Peakboard Hub API lesen und schreiben
    url: /de/peakboard-hub/hub-api/listen/
  - name: Artikel rund um die Peakboard Hub API
    url: /de/peakboard-hub/hub-api/
  - name: Swagger der Peakboard Hub Public API (Englisch)
    url: https://api.peakboard.com/public-api/index.html
downloads:
  - name: hub-screenshot.py
    url: /assets/2026-07-20/hub-screenshot.py
  - name: HubFiles.cs
    url: /assets/2026-07-20/HubFiles.cs
redirect_from:
  - /de/Von-v1-auf-v2-Die-Peakboard-Hub-API-bekommt-ein-Upgrade.html
permalink: /de/peakboard-hub/hub-api/v2/
---
Version 2 der Peakboard Hub API behält die Fernsteuerung von Listen, Alarmen, Variablen und Box-Funktionen bei und bringt neue Endpunkte, darunter einen Schnappschuss einer laufenden Box sowie das Hoch- und Herunterladen von Dateien. In diesem Artikel gehen wir diese zwei Neuerungen mit Beispielen durch. Die Grundlagen erklären die früheren Teile unserer Reihe zur [Hub API](/de/peakboard-hub/hub-api/).

Die Peakboard Hub Public API ist die Fernsteuerungsschicht des Hub. Mit ihr können wir Listen lesen und schreiben, Alerts senden, Variablen setzen, Building-Block-Funktionen auf einer Box auslösen und einiges mehr, alles von außen und alles über schlichtes HTTPS. Die Grundlagen haben wir in diesem Blog schon behandelt: wie wir an einen API-Key und ein JWT kommen in [Cracking the code - Teil I](/de/peakboard-hub/hub-api/erste-schritte/), wie wir Funktionen aus der Ferne aufrufen in [Teil II](/de/peakboard-hub/hub-api/funktionen-aufrufen/) und wie wir Hub-Listen lesen und schreiben in [Teil III](/de/peakboard-hub/hub-api/listen/). Die Anbindung an Power BI und die Anleitung zu Azure Logic Apps sind von dort nur einen Schritt entfernt.

Seit Juni gibt es ein neues Release der Hub API, und zwei der Neuerungen sind groß genug für eine eigene Anleitung: ein brandneuer Endpunkt, der einen Live-Screenshot einer laufenden Box liefert, und ein kompletter Bereich FileManagement, über den wir Dateien im Hub hochladen, versionieren, herunterladen und löschen können. Die vollständige Swagger-Oberfläche liegt unter [api.peakboard.com/public-api](https://api.peakboard.com/public-api/index.html). Über die Versionsauswahl oben rechts auf der Seite lässt sich zwischen der V1- und der V2-Spezifikation umschalten.

![Swagger-Oberfläche der Peakboard Hub Public API mit der Versionsauswahl für V1 und V2 oben rechts](/assets/2026-07-20/peakboard-hub-public-api-swagger-ui-v1-v2-version-selector.png)

Bevor wir uns die neuen Endpunkte ansehen, noch eine Kleinigkeit zur Authentifizierung: Das neue `GET /v2/auth/token` liefert eine strukturierte Antwort mit einem `accessToken` und einem Zeitstempel `validUntil`, statt des nackten Token-Strings, den wir vom alten `/v1/auth/token` bekommen haben. Bei allen anderen Aufrufen wird das Token weiterhin als `Authorization: Bearer <accessToken>` übergeben. Beide Beispiele in diesem Artikel verwenden den v2-Authentifizierungsablauf und lesen den API-Key aus der Umgebungsvariablen `PEAKBOARD_API_KEY`, damit er nie in der Versionsverwaltung landet. In PowerShell setzen wir die Variable für die aktuelle Sitzung so:

{% highlight powershell %}
$env:PEAKBOARD_API_KEY = "<your-api-key>"
{% endhighlight %}

Das ist die Zeile, die wir meistens tatsächlich wollen. Die Variable lebt so lange wie das Shell-Fenster, und jeder Prozess, den wir aus dieser Shell starten, erbt sie. Unter bash oder zsh lautet das Gegenstück `export PEAKBOARD_API_KEY=<your-api-key>`. Eine Stolperfalle unter Windows verdient eine ausdrückliche Erwähnung: `setx PEAKBOARD_API_KEY "<your-api-key>"` schreibt den Wert ins Benutzerprofil, sodass er einen Neustart übersteht, setzt ihn aber **nicht** in der aktuellen Shell. Neue Shells erben ihn, die, in der wir `setx` ausgeführt haben, nicht. Wer die beiden verwechselt, landet beim häufigsten Grund für "Ich habe die Variable gesetzt, aber das Skript findet sie trotzdem nicht".

## Schnappschuss einer laufenden Box

Der neue Screenshot-Endpunkt gehört zu den Dingen, die klein klingen, aber eine ganze Klasse von Anwendungsfällen eröffnen: Ein einziges GET auf `https://api.peakboard.com/public-api/v1/box/screenshot?boxId=<id>` liefert das aktuelle Bild der laufenden Anwendung auf dieser Box als PNG. Damit können wir eine Live-Vorschau eines Shopfloor-Dashboards in ein Ticketsystem einbetten, einen Screenshot an einen Hub-Alert anhängen oder eine automatisierte visuelle Plausibilitätsprüfung gegen Regressionen aufbauen.

Eine kleine Eigenheit sollten wir kennen: Der Endpunkt liefert das PNG als base64-kodierten String mit `Content-Type: text/plain`, nicht als rohes binäres PNG. Schreiben wir den Antwortinhalt einfach direkt in eine Datei, kommt eine unlesbare Textdatei heraus, die mit `iVBORw0KGgo...` beginnt. Wir müssen den Antworttext zuerst mit `base64.b64decode` dekodieren, erst dann haben wir die eigentlichen PNG-Bytes.

Das Python-Beispiel unten ([hub-screenshot.py](/assets/2026-07-20/hub-screenshot.py)) enthält alles, was wir von Anfang bis Ende brauchen: Es holt ein Access Token vom v2-Auth-Endpunkt, ruft den Screenshot-Endpunkt mit der Box-ID auf, die wir auf der Kommandozeile übergeben, dekodiert die base64-Nutzlast und schreibt das PNG auf die Festplatte.

{% highlight python %}
BASE = "https://api.peakboard.com/public-api"

def get_token(api_key: str) -> str:
    r = requests.get(f"{BASE}/v2/auth/token", headers={"apiKey": api_key}, timeout=30)
    r.raise_for_status()
    return r.json()["accessToken"]

def fetch_screenshot(token: str, box_id: str) -> bytes:
    # The endpoint returns the PNG as a base64-encoded string with
    # Content-Type text/plain, so we decode r.text before returning.
    r = requests.get(
        f"{BASE}/v1/box/screenshot",
        params={"boxId": box_id},
        headers={"Authorization": f"Bearer {token}"},
        timeout=60,
    )
    r.raise_for_status()
    return base64.b64decode(r.text)
{% endhighlight %}

Wir starten es mit `PEAKBOARD_API_KEY=<key> python hub-screenshot.py <box-id> screenshot.png` und haben danach eine frische `screenshot.png` der tatsächlich laufenden Anzeige. Um zu belegen, dass es wirklich ein Live-Bild und kein zwischengespeichertes Bild ist, können wir das Ergebnis mit dem Vorschaubild derselben Box in der Hub-Oberfläche vergleichen: Beide zeigen dasselbe Dashboard-Layout, dieselben KPI-Kacheln, dieselben Farben.

![Live-Screenshot der Peakboard Box PB14982, geliefert von der Public API, mit dem Temperature Sensor Dashboard und den Bereichen REST API und MQTT](/assets/2026-07-20/peakboard-box-screenshot-via-public-api-temperature-sensor-dashboard.png)

![Boxen-Übersicht im Peakboard Hub mit hervorgehobener Gruppe Dismantle und Box PB14982, deren Kachel-Vorschaubild dasselbe Dashboard zeigt](/assets/2026-07-20/peakboard-hub-ui-dismantle-group-box-pb14982-thumbnail.png)

## Dateien rein, Dateien raus

Die zweite große Neuerung ist ein Bereich FileManagement, der der API dasselbe Verständnis von Dateien und Versionshistorie gibt, das die Hub-Oberfläche schon bietet. Insgesamt gibt es sechs Endpunkte: einen Ordner auflisten, eine neue Datei hochladen, Metadaten und Versionshistorie einer Datei abrufen, die aktive Version herunterladen, eine neue Version hochladen und die Datei löschen. Alle sind mit demselben Bearer-Token geschützt wie alles andere.

Ein paar Dinge sind erwähnenswert, bevor wir die API anfassen: Die Pfadkonventionen sind asymmetrisch (das Auflisten verwendet einen führenden Schrägstrich, das Hochladen nicht), `POST /v1/files` liefert eine leere Antwort, sodass wir den Ordner erneut auflisten müssen, um die neue `headId` der gerade hochgeladenen Datei zu erfahren, und das `PUT`, das eine neue Version hinzufügt, erwartet, dass der Dateiname der hochgeladenen Datei exakt mit dem Dateinamen des bestehenden Heads übereinstimmt. Das haben wir auf die harte Tour gelernt; das C#-Beispiel unten hat es fest eingebaut, damit es niemand noch einmal lernen muss.

Das C#-Beispiel [HubFiles.cs](/assets/2026-07-20/HubFiles.cs) ist eine `dotnet`-Konsolenanwendung in einer einzigen Datei, die auf den Ordner `dismantle` im Hub zielt. Sie bietet drei Unterbefehle - `list`, `upload` und `download` - und das reicht, um den kompletten Hin- und Rückweg zu zeigen.

{% highlight csharp %}
async Task UploadAsync(string localPath)
{
    using var content = new MultipartFormDataContent
    {
        { new StringContent(Folder), "Path" },
        { new StringContent("hub-cs-sample"), "Username" },
    };
    var fileBytes = await File.ReadAllBytesAsync(localPath);
    content.Add(new ByteArrayContent(fileBytes), "File", Path.GetFileName(localPath));

    var resp = await http.PostAsync($"{Base}/v1/files", content);
    resp.EnsureSuccessStatusCode();
}

async Task DownloadAsync(long headId, string outPath)
{
    var bytes = await http.GetByteArrayAsync($"{Base}/v1/files/{headId}/download");
    await File.WriteAllBytesAsync(outPath, bytes);
}
{% endhighlight %}

Eine typische Sitzung von Anfang bis Ende sieht so aus:

{% highlight text %}
$ dotnet run -- upload   ./notes.txt
Uploaded ./notes.txt to /dismantle (use `list` to find the new headId).
$ dotnet run -- list
headId  size      name
1301    596       notes.txt
$ dotnet run -- download 1301 ./roundtrip.txt
Wrote 596 bytes to ./roundtrip.txt
{% endhighlight %}

Öffnen wir direkt nach dem Hochladen die Hub-Oberfläche, erscheint die Datei im Ordner Dismantle, mit genau dem Namen und der Größe, die wir eben auf der Kommandozeile gesehen haben. Das ist eine nützliche Plausibilitätsprüfung und zugleich der Beweis, dass die API wirklich in denselben Speicher schreibt, den die Hub-Oberfläche anzeigt.

![Dateiansicht im Peakboard Hub mit ausgewähltem Ordner Dismantle und der hochgeladenen notes.txt auf der rechten Seite](/assets/2026-07-20/peakboard-hub-files-ui-dismantle-folder-with-uploaded-notes-txt.png)

Beide Beispiele halten den Umfang bewusst klein, damit die beweglichen Teile der API sichtbar bleiben. Von hier aus können wir sie in eine richtige Client-Bibliothek verpacken, in einem Hintergrunddienst zeitgesteuert laufen lassen oder in unsere bestehenden Hub Flows einhängen.
