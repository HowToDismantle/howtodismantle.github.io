---
title: "Peakboard Hub per MCP mit KI-Assistenten verbinden"
description: "Seit Hub 2.3 spricht Peakboard Hub das Model Context Protocol. Wir erklären MCP, die Freigaben des Hub und die Anmeldung und verbinden einen Assistenten."
date: 2026-11-23 00:00:00 +0000
en_url: /peakboard-hub/hub-api/mcp/
tags: ai peakboardhubapi peakboardhub
image: /assets/2026-11-23/title.jpg
image_header: /assets/2026-11-23/title.jpg
bg_alternative: true
read_more_links:
  - name: Artikel rund um KI (Englisch)
    url: /de/ki/
  - name: Artikel rund um die Peakboard Hub API
    url: /de/peakboard-hub/hub-api/
  - name: Artikel rund um den Peakboard Hub
    url: /de/peakboard-hub/
  - name: Die Spezifikation des Model Context Protocol (Englisch)
    url: https://modelcontextprotocol.io
redirect_from:
  - /de/Die-Schleusentore-oeffnen-sich-Peakboard-Hub-lernt-MCP-zu-sprechen.html
permalink: /de/peakboard-hub/hub-api/mcp/
---
Das Model Context Protocol (MCP) ist ein offenes Protokoll, mit dem ein KI-Assistent Werkzeuge und Daten anderer Systeme nutzt, und seit Version 2.3 bietet Peakboard Hub einen MCP-Server, sodass ein Assistent Boxen, Listen und Variablen sieht. In diesem Artikel erklären wir MCP, was der Hub freigibt, wie die Authentifizierung begrenzt, worauf der Assistent zugreifen darf, und verbinden Schritt für Schritt einen Assistenten.

Ein KI-Assistent für sich allein ist ein sehr belesener Kollege, der noch nie im Werk war. Er kann erklären, was ein Kanban-Regelkreis ist, hat aber keine Ahnung, ob die Box in Halle 2 online ist, welche Linie heute Morgen stand oder was gerade in der Shared Variable List steht, aus der das Schichtboard gespeist wird. Alles, was er über unsere Welt weiß, ist das, was wir ins Chatfenster kopieren.

Das Model Context Protocol schließt genau diese Lücke, und seit Hub 2.3 spricht der Peakboard Hub es. Dieser Artikel ist eine kurze Einführung in das, was MCP eigentlich ist, gefolgt von einer Schritt-für-Schritt-Anleitung, wie wir den Hub mit einem KI-Assistenten verbinden. Die Authentifizierung ist der Teil, den man am besten langsam liest, denn sie entscheidet, was der Assistent anfassen darf.

## Was MCP ist, in einem Abschnitt

MCP ist ein offenes Protokoll, mit dem eine KI-Anwendung strukturiert Tools auf einem Server aufrufen kann. Der Server veröffentlicht eine Liste von Tools; jedes hat einen Namen, eine Beschreibung und ein JSON-Schema für seine Parameter. Der Client fragt diese Liste ab, zeigt dem Modell, was verfügbar ist, und wenn das Modell sich entscheidet, eines davon zu benutzen, schickt der Client einen Aufruf und speist das Ergebnis wieder in die Unterhaltung ein. Das Übertragungsformat ist schlichtes JSON-RPC, entweder über Standardein- und -ausgabe für einen lokalen Prozess oder über HTTP für etwas im Netzwerk. Das ist schon die ganze Idee.

Interessant wird es dadurch, dass es ein einziges Protokoll ist statt einer eigenen Integration pro Produkt. Ein Assistent, der MCP spricht, kann mit allem reden, vor dem ein MCP-Server steht, und ein Produkt, das einen MCP-Server mitbringt, ist von jedem Assistenten aus erreichbar, der MCP spricht, ohne dass eine der beiden Seiten vorher von der anderen wissen muss.

Diese zweite Hälfte ist kein Versprechen mehr, so sieht das Tooling inzwischen einfach aus. Claude und Claude Code sprechen MCP, ebenso die offenen Agenten, die rund um das Protokoll entstanden sind: **Hermes**, der Agent von Nous Research, bringt einen eingebauten MCP-Client mit, der sowohl lokale Prozesse als auch HTTP-Server bedient, und **OpenClaw** registriert seine Server in einer Konfigurationsdatei und reicht die daraus entstehenden Tools an seine Agenten weiter, wobei eine Allowlist festlegt, welcher Agent welches Tool anfassen darf. Die Anleitung unten verwendet Claude, weil sich das am kürzesten aufschreiben lässt, aber nichts darin ist spezifisch für Claude. Jeder Schritt nach der URL ist das Protokoll, das seine Arbeit macht, und derselbe Hub-Endpunkt antwortet jedem Agenten, der fragt.

Für den Hub bedeutet das: Der Assistent hört auf zu raten. Er kann fragen, welche Boxen es gibt, eine Liste lesen, einen Hub Flow starten, einen Alert senden. Und weil es ein Protokoll und kein Chat-Trick ist, läuft jeder dieser Aufrufe durch das normale Berechtigungsmodell des Hub statt daran vorbei.

## Was der Hub bereitstellt

Der MCP-Server lebt in der Public-API-Komponente des Hub, die standardmäßig auf Port **20688** lauscht, neben der Weboberfläche auf 20588. Beides wird in der `appsettings.json` des jeweiligen Installationsordners eingestellt. Der Endpunkt selbst ist eine einzige URL:

```
http://<our-hub>:20688/mcp
```

Nach seinen Tools gefragt, antwortet der Server derzeit mit 24 Stück, sauber gruppiert entlang der Einrichtung des Hub selbst:

| Bereich | Tools |
|---|---|
| Peakboard Boxes | `get_boxes`, `get_box_screenshot`, `get_box_variables`, `update_box_variable`, `get_box_lists`, `add_box_list_record`, `update_box_list_record`, `delete_box_list_record`, `get_box_global_functions`, `run_box_global_functions` |
| Shared Variable Lists | `get_lists`, `get_list`, `get_list_by_sql`, `add_list_record`, `update_list_record`, `delete_list_record` |
| Hub Flows | `get_hubflow_projects`, `get_hubflow_list_data`, `run_hubflow` |
| Dateien | `list_files`, `get_file`, `delete_file` |
| Alerts | `get_alerts`, `send_alert` |

Die Beschreibungen sind kurz, und die Schemas sind genau die, die die REST-API ohnehin schon verwendet. `run_hubflow` zum Beispiel nimmt eine `hubFlowId` und optional den Namen einer Trigger-Funktion mit ihren Parametern entgegen, und `get_list` nimmt einen Listennamen plus die üblichen Argumente für Sortierung, Paging und Format. Hier musste nichts Neues erfunden werden; die MCP-Schicht ist eine zweite Tür in die Public API und keine parallele Implementierung davon.

Das setzt auch die Erwartungen, wofür das Ganze gut ist. Es ist kein Weg, Dashboards per Chat zu entwerfen. Es ist ein Weg, einen Assistenten den Zustand einer Peakboard-Landschaft lesen und darauf reagieren zu lassen, und zwar auf dieselbe Weise, wie es ein Skript oder eine Integration schon bisher konnte.

## Authentifizierung, die spannendere Hälfte

Jetzt kommt der Teil, der Sorgfalt verdient. Der Endpunkt ist nicht durch ein statisches Token in einer Konfigurationsdatei geschützt. Er ist eine vollwertige OAuth-2.1-Protected-Resource, und es lohnt sich, den Ablauf zu verstehen, bevor wir ihn einrichten, denn fast alles davon passiert ohne uns.

Eine Anfrage ohne Token bekommt einen 401 und, was nützlicher ist, einen Header, der sagt, wo die Regeln stehen:

```
WWW-Authenticate: Bearer realm="mcp",
  resource_metadata="http://<our-hub>:20688/.well-known/oauth-protected-resource",
  scope="openid email profile offline_access read:lists write:lists read:alerts
         write:alerts read:box write:box read:hubflows write:hubflows
         read:files write:files"
```

Folgen wir diesem Metadatendokument, landen wir beim Autorisierungsserver, und das ist der Hub selbst. Sein eigenes Dokument unter `/.well-known/oauth-authorization-server` listet alles auf, was ein Client braucht: einen Authorization-Endpunkt, einen Token-Endpunkt, einen Revocation-Endpunkt und einen Registration-Endpunkt. Drei Details darin sind wichtig.

Erstens: **Der Client registriert sich selbst**. Im Hub muss keine Client-ID von Hand angelegt werden. Der Assistent schickt seinen Namen und seine Redirect-URI an `/oauth/register` und bekommt eine Client-ID zurück. Zweitens: **PKCE ist Pflicht**, und es wird nur `S256` akzeptiert. Die Clients sind öffentlich, es wird also weder ein Client Secret ausgestellt noch erwartet. Drittens: **Redirect-URIs müssen auf localhost oder auf eine HTTPS-Adresse zeigen**, was einen einfachen HTTP-Callback von irgendwo anders im Netzwerk stillschweigend ausschließt.

Bis hierhin war kein Mensch beteiligt. Der menschliche Teil ist der nächste Schritt, und hier macht der Peakboard Hub etwas leicht Ungewöhnliches: Die Autorisierungsseite fragt nicht nach Benutzername und Passwort. Sie fragt nach einem **API-Key**.

![Peakboard-HUB-Seite Authorization Required mit Anwendungsdetails, einem Feld für den API Key und Authorize Access](/assets/2026-11-23/hub-oauth-authorize.jpg)

Die Seite nennt die anfragende Anwendung und die Redirect-URI, zu der sie zurückkehren wird, und warnt völlig zu Recht davor, Anwendungen zu autorisieren, denen wir nicht vertrauen. Der API-Key ist das, was uns identifiziert, und noch wichtiger: Der API-Key ist das, was die **Scopes** trägt. Der Hub protokolliert das ganz offen: Die Scopes des ausgestellten Tokens stammen aus dem Key, und wenn der Assistent später nach der Tool-Liste fragt, wird jedes Tool, dessen erforderlicher Scope fehlt, stillschweigend aus der Antwort herausgefiltert. Ein Key mit nur `read:box` ergibt einen Assistenten, der Boxen sehen, aber in keine einzige Liste schreiben kann, und das Modell erfährt nicht einmal, dass es die anderen Tools gibt.

Die zehn Scopes kommen als Lese- und Schreibpaare über fünf Bereiche, passend zur Tabelle oben: `lists`, `alerts`, `box`, `hubflows` und `files`. Das ist die eigentliche Steuerungsfläche, und es lohnt sich, eine Minute darauf zu verwenden, statt aus Gewohnheit alles zu vergeben.

Woher kommen diese Keys? Aus dem Hub, unter **Users**, bei der Benutzergruppe, im Tab **Api Keys**.

![Peakboard Hub Seite Users mit der gewählten AdminGroup und dem Tab Api Keys, der einen maskierten Key ohne Ablauf zeigt](/assets/2026-11-23/hub-api-keys.png)

Ein neuer Key wird mit dem Add-Button angelegt, die Scopes werden aus derselben Liste ausgewählt, dazu eine Gültigkeit in Tagen. Der Key gehört zur Benutzergruppe, also tut der Assistent alles mit der Reichweite dieser Gruppe in der Landschaft und nicht mit unserer persönlichen. Bestehende Keys lassen sich hier jederzeit anzeigen, kopieren, mit anderen Scopes versehen oder löschen, und wer einen löscht, kappt alles, was ihn benutzt hat.

Was am Ende vom Token-Endpunkt zurückkommt, ist ein Access Token, das eine Stunde gilt, plus ein Refresh Token, wenn `offline_access` angefordert wurde. So erneuert der Assistent sein Token still im Hintergrund, statt jede Stunde neu zu fragen. Gut zu wissen für den Moment, in dem der Zugriff aufhören muss: Erst das Löschen des Keys im Hub schließt die Tür wirklich, und ein Access Token, das schon unterwegs ist, läuft noch, bis seine Stunde um ist.

## Einrichtung, Schritt für Schritt

Sobald die Mechanik verstanden ist, ist die eigentliche Einrichtung kurz.

**Schritt 1: den API-Key anlegen.** Im Hub öffnen wir Users, wählen die Benutzergruppe aus, als die der Assistent handeln soll, wechseln in den Tab Api Keys, klicken auf Add, haken die Scopes an, die wirklich gebraucht werden, setzen eine Gültigkeit und kopieren den Key. Ab diesem Moment behandeln wir ihn wie ein Passwort.

**Schritt 2: den Server beim Assistenten eintragen.** In Claude Code ist das eine Zeile:

```bash
claude mcp add --transport http peakboard-hub http://<our-hub>:20688/mcp
```

Mehr gehört nicht in diesen Befehl. Kein Key, keine Client-ID, kein Secret. Alles andere wird automatisch ermittelt.

**Schritt 3: authentifizieren.** Wenn der Assistent zum ersten Mal mit dem Server spricht, bekommt er den 401, liest die Metadaten, registriert sich und öffnet die Autorisierungsseite des Hub im Browser. Wir fügen den API-Key ein, klicken auf Authorize Access, und der Browser reicht den Authorization Code an den wartenden Client zurück, der ihn gegen ein Token eintauscht. Von da an hält der Assistent das Token und erneuert es selbstständig.

**Schritt 4: prüfen, ob es funktioniert hat.** Der ehrliche Test ist eine Frage, die nur der Hub beantworten kann. Die Frage, welche Peakboard Boxes es gibt, führt zu einem `get_boxes`-Aufruf und einer Antwort in dieser Art:

```json
[
  { "Name": "line-01",  "BoxID": "PB1001", "State": "Running",
    "RuntimeVersion": "4.4.0.5", "BoxGroup": "Plant 1" },
  { "Name": "shipping", "BoxID": "PB1002", "State": "Failed",
    "RuntimeVersion": "4.4.0.5", "BoxGroup": "Plant 1" }
]
```

Das ist der Moment, in dem der Assistent aufhört, ein belesener Kollege zu sein, der noch nie vor Ort war, und anfängt, einer zu sein, der nachsehen kann.

Eine Einschränkung betrifft den Ort, an dem der Client läuft. Ein Desktop- oder Kommandozeilen-Assistent in unserem eigenen Netzwerk erreicht `http://hub:20688/mcp` direkt, und localhost-Redirect-URIs sind ausdrücklich erlaubt, also funktioniert ein lokales Setup so, wie es ist. Ein Assistent, der in der Cloud von jemand anderem läuft, kann einen Hub im Werksnetz überhaupt nicht erreichen, und wegen der Redirect-Regel muss der Hub erst per HTTPS mit einem echten Zertifikat veröffentlicht werden, bevor das zur Option wird. Für einen ersten Blick ist der lokale Weg der richtige.

## Ausprobieren ohne Assistent

Weil alles gewöhnliches HTTP ist, lässt sich das Protokoll auch von Hand bedienen, und das ist ein guter Weg, um zu sehen, was der Assistent sieht. Nach dem Token-Austausch reichen zwei Aufrufe. Der erste öffnet eine Session:

```bash
curl -s http://<our-hub>:20688/mcp \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{
        "protocolVersion":"2025-06-18","capabilities":{},
        "clientInfo":{"name":"curl","version":"1.0"}}}'
```

Der Hub antwortet als `Peakboard Hub API` mit der Protokollversion `2025-06-18` und gibt einen `Mcp-Session-Id`-Header zurück, der bei allem Weiteren mitgeschickt wird. Der zweite Aufruf, `tools/list`, liefert den Tool-Katalog, bereits gefiltert auf die Scopes hinter unserem Key. Beide Header in dieser Anfrage sind wichtig: Ohne `Accept: application/json, text/event-stream` lehnt der Server den Aufruf rundheraus ab, und genau das ist das Erste, was wir prüfen sollten, wenn ein handgeschriebener Client nicht weiterkommt.

## Drei Stellen, an denen sich das bezahlt macht

Eine Tool-Liste ist noch kein Grund, irgendetwas zu tun. Diese drei Fälle sind es, und jeder stützt sich auf eine andere Ecke des Hub.

**Die Schichtübergabe.** Ein guter Teil dessen, was der Hub ohnehin vorhält, existiert, damit die nächste Schicht weiß, was passiert ist: die Stillstandsdatensätze hinter einem Andon-Board, die Einträge in einem digitalen Schichtbuch, die Alerts, die über Nacht ausgelöst wurden. Das alles um sieben Uhr morgens durchzulesen ist lästig, und genau diese Art von lästiger Arbeit kann ein Modell gut. Ein Agent mit `read:alerts` und `read:lists` kann mit `get_alerts` die Alerts der Nacht holen, mit `get_list` die Stillstandsliste lesen und die zwei Absätze schreiben, die ein Schichtleiter tatsächlich haben will: was stand, wie lange und was noch offen ist. Die zugrunde liegenden Boards ändern sich überhaupt nicht; der Agent ist einfach ein zweiter Leser derselben Listen.

**Einen Transport bestellen, ohne die Unterhaltung zu verlassen.** Mehrere der Logistik-Boards arbeiten mit einer Liste, die jemand befüllt: die Bestellliste, über die ein Werker bei der Intralogistik fehlende Teile anfordert, die Fahraufträge hinter einem Staplerleitstand. Ein Listeneintrag ist ein Listeneintrag, egal ob ein Touchscreen oder ein Agent ihn schreibt. Ein Agent mit `write:lists` kann also aus "Station 4 gehen die M8-Unterlegscheiben aus" über `add_list_record` einen Datensatz machen, der wie jeder andere Auftrag auf dem Staplerterminal landet. Wo die Arbeit schon in einem Hub Flow verpackt ist, startet `run_hubflow` stattdessen diesen Flow, samt Parametern. An dieser Stelle hören Scopes auf, Papierkram zu sein: Ein Agent, der Aufträge schreiben kann, ist ein Agent, der echte Arbeit im Lager erzeugen kann, und das ist eine Entscheidung, die wir bewusst treffen sollten.

**Sich um die Boards selbst kümmern.** Sobald eine Landschaft über eine Handvoll Bildschirme an mehreren Standorten hinausgewachsen ist, lautet die langweilige Frage, welche davon eigentlich in Ordnung sind. `get_boxes` beantwortet das mit einem Aufruf, mit Zustand und Runtime-Version pro Box, und `get_box_screenshot` geht noch einen Schritt weiter, indem es holt, was eine Box tatsächlich anzeigt. Damit ist der klassische Streit erledigt, ob ein Display eingefroren ist oder bloß langweilig. Für einen First-Level-Support-Agenten ist das eine vollständige Stellenbeschreibung, und er braucht dafür nichts außer `read:box`.

Was die drei gemeinsam haben, ist bemerkenswert. Keiner davon lautet "bau mir ein Dashboard". Es sind alles Fälle, in denen die Daten oder die Aktion schon im Hub existieren und der langsame Teil ein Mensch war, der zu einem Bildschirm laufen, eine Liste öffnen oder zu einer ungünstigen Uhrzeit etwas lesen musste.

## Zusammenfassung

MCP im Hub ist ein kleines Feature mit großer Reichweite, und zwar im positiven Sinn. Es gibt eine neue URL, kein neues Datenmodell und kein neues Berechtigungssystem, denn der API-Key und seine Scopes waren schon bisher die Antwort des Hub auf die Frage "wer darf was". Ein Assistent wird einfach zu einem weiteren Client der Public API, mit dem angenehmen Unterschied, dass niemand vorher die Integration schreiben muss.

Der heikle Teil ist der Key. Die Versuchung ist groß, einen mit allen Scopes angehakt anzulegen, weil dann beim ersten Versuch alles funktioniert. Die bessere Gewohnheit ist ein Key pro Zweck, mit der kleinsten Menge an Scopes, die die Aufgabe erfüllt, und einer Gültigkeit, die die Frage später erneut stellt. Die Tool-Liste, die das Modell sieht, wird aus genau diesen Scopes gebaut, ein schmaler Key blockiert die gefährlichen Aufrufe also nicht nur, er versteckt sie. Das ist einer der seltenen Fälle, in denen die sichere Option auch die einfachere ist.
