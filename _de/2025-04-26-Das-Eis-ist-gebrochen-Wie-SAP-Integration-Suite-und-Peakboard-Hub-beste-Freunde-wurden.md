---
title: "SAP Integration Suite mit dem Peakboard Hub verbinden"
description: "SAP Integration Suite auf der SAP BTP: Wir bauen einen Integration Flow, der einen Transportauftrag an die Peakboard Hub API sendet und im Hub speichert."
date: 2025-04-26 03:00:00 +0200
en_url: /sap/sap-integration-suite/
tags: peakboardhub peakboardhubapi sap
image: /assets/2025-04-26/title.png
image_landscape: /assets/2025-04-26/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Swagger-Portal der Peakboard Hub API (Englisch)
    url: https://api.peakboard.com/public-api/index.html
  - name: Cracking the code - Teil I - Erste Schritte mit der Peakboard Hub API
    url: /de/peakboard-hub/hub-api/erste-schritte/
downloads:
  - name: Iflow TransferOrderToPeakboardHub.zip
    url: /assets/2025-04-26/TransferOrderToPeakboardHub.zip
redirect_from:
  - /de/Das-Eis-ist-gebrochen-Wie-SAP-Integration-Suite-und-Peakboard-Hub-beste-Freunde-wurden.html
faq:
  - q: Was ist die SAP Integration Suite?
    a: "Die SAP Integration Suite ist die Integrationsplattform von SAP als Service auf SAP BTP. Sie verbindet SAP- und Nicht-SAP-Systeme in der Cloud und on-premises und bündelt Funktionen wie Cloud Integration für Integration Flows, API Management, Integration Advisor und Open Connectors."
  - q: Was ist ein Integration Flow in SAP?
    a: "Ein Integration Flow, kurz iFlow, ist ein grafisch modellierter Nachrichtenprozess in Cloud Integration, der Kernfunktion der SAP Integration Suite. Er empfängt über einen Adapter eine Nachricht von einem Sender, verarbeitet sie in Schritten wie Content Modifier, Konverter, Mappings oder Skripten und gibt sie an einen oder mehrere Empfänger weiter, etwa über HTTP, OData, SOAP oder RFC."
  - q: Wie verbindet man die SAP Integration Suite mit Peakboard?
    a: "Ein Integration Flow erreicht Peakboard über die Peakboard Hub API: Er holt mit dem API-Key ein Access Token und ruft dann einen Endpunkt der API über HTTP auf, etwa um einen Datensatz in einer Hub-Tabelle zu speichern. Umgekehrt kann ein iFlow einen HTTP-Endpunkt bereitstellen, den eine Peakboard-Anwendung aufruft."
permalink: /de/sap/sap-integration-suite/
---

Die SAP Integration Suite ist der Integrationsdienst der SAP BTP, in dem Integration Flows (iFlows) SAP- und Nicht-SAP-Systeme über APIs verbinden. In diesem Artikel bauen wir einen iFlow, der einen Transportauftrag an die Peakboard Hub API sendet und in einer Hub-Tabelle speichert, als Vorlage für jede Kommunikation von SAP zum Peakboard Hub.

Die Zukunft von SAP ist klar: Alles wird in der Cloud laufen. Die Zeit der On-prem-SAP-Systeme ist vorbei. Und wenn es darum geht, Systeme miteinander zu verbinden, SAP wie Nicht-SAP, ist SAP BTP (Business Technology Platform) die beste Lösung.

Ein großer Teil von SAP BTP ist die SAP Integration Suite. Hier passiert die ganze API-Magie, und hier wird die Kommunikation mit der Außenwelt aufgebaut und konfiguriert (genauer gesagt mit der Welt außerhalb von SAP). Eines der Artefakte, die sich mit der SAP Integration Suite bauen lassen, ist ein Integration Flow (iFlow). Genau das machen wir heute.

Wir bauen einen iFlow, der einen Transportauftrag an den Peakboard Hub übermittelt und ihn dort in der Tabelle für Transportaufträge speichert. So lässt sich der iFlow als Blaupause für die Kommunikation zwischen SAP und Peakboard Hub im Allgemeinen nutzen.

## Was ist die SAP Integration Suite?

Die SAP Integration Suite ist die Integrationsplattform als Service (iPaaS) von SAP BTP. Sie läuft in der Cloud, verbindet Cloud- und On-Premises-Systeme von SAP und anderen Herstellern und erreicht SAP-Systeme vor Ort über den SAP Cloud Connector. Ihre wichtigsten Funktionen sind:

| Funktion | Zweck |
|---|---|
| Cloud Integration | Integration Flows bauen und ausführen, die Nachrichten zwischen Systemen transportieren und umwandeln |
| API Management | APIs veröffentlichen, absichern und überwachen |
| Integration Advisor | Mapping-Richtlinien für B2B-Nachrichtenstandards erstellen |
| Open Connectors | Fertige Konnektoren zu Cloud-Anwendungen anderer Anbieter |

In diesem Artikel nutzen wir Cloud Integration. Ein Integration Flow wird im Browser modelliert: ein Sender, eine Kette von Verarbeitungsschritten wie Content Modifier, Konverter und Skripten und ein oder mehrere Empfänger, die über Adapter wie HTTP, OData, SOAP oder RFC erreicht werden.

## Vorbereitung

Zuerst legen wir im Peakboard Hub eine einfache Tabelle an, in der wir unsere Transportaufträge speichern:

![Leere Peakboard-Hub-Tabelle TransferOrder mit den Spalten ID, FromLocation, ToLocation, MaterialNo, Quantity und Done](/assets/2025-04-26/010.png)

Als Nächstes besorgen wir uns einen API-Key. Wie das geht, steht in unserem Artikel [Erste Schritte mit der Peakboard Hub API](/de/peakboard-hub/hub-api/erste-schritte/). Außerdem brauchen wir einen gültigen SAP-BTP-Account. Und schließlich legen wir ein neues Package und einen neuen Integration Flow an.

## Den Integration Flow bauen

Wir bauen einen Integration Flow, der Folgendes tut:
1. Einen Header mit unserem API-Key hinzufügen.
2. Den Peakboard Hub aufrufen, um ein Access Token zu bekommen.
3. Die Antwort auf die Token-Anfrage in XML umwandeln.
4. Per XPath das Access Token aus dem XML-Body herausziehen und in einer Property speichern.
5. Einen Header mit unserem Access Token hinzufügen.
5. Den Request Body setzen.
6. Die Peakboard Hub API aufrufen, um die Werte des Transportauftrags in der Tabelle zu speichern.

So sieht der vollständige Integration Flow aus:

![SAP-Integration-Suite-iFlow vom HTTPS-Sender über auth/token, Convert To XML, Prepare Call zur Peakboard-Hub-API lists/items](/assets/2025-04-26/020.png)

### Einen Header mit unserem API-Key hinzufügen

Im ersten Schritt fügen wir einen Header `apiKey` hinzu, der unseren API-Key enthält. Diesen Header brauchen wir, um im nächsten Schritt unser Access Token zu bekommen.

![Content Modifier Set APIKey to Header im SAP-iFlow legt einen konstanten Message-Header apiKey für die Peakboard-Hub-API an](/assets/2025-04-26/030.png)

## Den Peakboard Hub aufrufen, um ein Access Token zu bekommen

Der nächste Schritt ist ein Request/Response-Block, der diese externe URL aufruft:

```url
https://api.peakboard.com/public-api/v1/auth/token
```

Dieser Aufruf der Peakboard Hub API liefert ein Access Token zurück.

![HTTP-Empfänger im SAP-iFlow mit Adresse api.peakboard.com/public-api/v1/auth/token und Methode GET für ein Peakboard-Token](/assets/2025-04-26/040.png)

## Die Antwort auf die Token-Anfrage in XML umwandeln

Wir müssen das Token aus der API-Antwort herausholen. JSON in einem SAP Integration Flow zu verarbeiten, ist allerdings umständlich. Deshalb holen wir das Token stattdessen per XPath. Damit wir XPath verwenden können, wandeln wir den Response Body zuerst in XML um:

![JSON To XML Converter im SAP-iFlow mit Doppelpunkt als Präfix-Trenner und Wurzelelement root für die Peakboard-Hub-Antwort](/assets/2025-04-26/050.png)

## Per XPath das Access Token aus dem XML-Body herausziehen und in einer Property speichern

Wir wenden den XPath-Ausdruck `//AccessToken` auf den XML-Body an, um das Access Token zu erhalten, und speichern es in einer internen Property.

![Content Modifier Get Token from Response legt die Exchange Property AccessToken per XPath aus der Peakboard-Hub-Antwort an](/assets/2025-04-26/060.png)

## Einen Header mit unserem Access Token hinzufügen

Wir fügen einen Header `Authorization` hinzu, um unsere API-Aufrufe zu authentifizieren. Als Wert setzen wir `Bearer`, kombiniert mit unserem Access Token.

![Content Modifier Prepare Call setzt den Header Authorization mit Ausdruck Bearer und Property AccessToken für Peakboard Hub](/assets/2025-04-26/070.png)

## Den Request Body setzen

Unser Request Body muss ein JSON-String mit den Daten sein, die wir in der Tabelle im Peakboard Hub speichern wollen. Wir brauchen vier Werte:
* `FromLocation`
* `ToLocation`
* `MaterialNo`
* `Quantity`

Diese Werte holen wir aus den Headern der Anfrage, die an unseren Integration Flow geschickt wird. Der Aufrufer dieses Integration Flows kann seine Werte also übergeben, indem er sie in den Query String seines API-Aufrufs packt.

![Nachrichtenrumpf von Prepare Call mit JSON für die Peakboard-Hub-Liste TransferOrder mit FromLocation, ToLocation, MaterialNo](/assets/2025-04-26/080.png)

## Die Peakboard Hub API aufrufen, um die Werte des Transportauftrags in der Tabelle zu speichern

Im letzten Schritt rufen wir den Endpunkt der Peakboard Hub API zum Speichern in Tabellen auf:
```url
https://api.peakboard.com/public-api/v1/lists/items
```

In diesem Fall ist es ein `POST`-Aufruf. Als Authentifizierungsmethode setzen wir **None**, weil wir uns mit dem zuvor gesetzten Header authentifizieren.

![HTTP-Empfänger im SAP-iFlow sendet per POST an die Peakboard-Hub-API-Adresse lists/items, Authentifizierung auf None gesetzt](/assets/2025-04-26/090.png)

Nach all diesen Schritten speichern und deployen wir den Service.

## Ergebnis und Test

Der folgende Screenshot zeigt, wie unser Service einen Aufruf aus Postman verarbeitet. Die zu speichernden Werte werden als Query-Parameter übergeben und im Laufe des Prozesses auf das JSON gemappt. Wie zu sehen ist, gibt unser Integration Service den Response Body der Peakboard Hub API zurück. Das passiert automatisch, weil dieser Aufruf als letzter im Flow verarbeitet wird.

![Postman-Aufruf des iFlows TransferOrderToPeakboardHub mit FromLocation, ToLocation, MaterialNo und Quantity, Antwort 200 OK](/assets/2025-04-26/100.png)

Und so sehen die Daten in der Tabelle im Peakboard Hub aus:

![Peakboard-Hub-Tabelle TransferOrder mit neuer Zeile von X45-01-01 nach DeliveryZone für Material 4711 und Menge 15](/assets/2025-04-26/110.png)

## Weitere Artikel zur SAP Integration Suite

Die Gegenrichtung, einen Integration Flow, der einen RFC-Funktionsbaustein in einem SAP-System vor Ort ausführt und das Ergebnis als JSON an Peakboard zurückgibt, zeigt [eigene SAP-Funktionsbausteine mit Integration Flows ausführen](/de/sap/eigene-funktionsbausteine/). Alle SAP-Artikel liegen in unserem Ordner [SAP](/de/sap/).
