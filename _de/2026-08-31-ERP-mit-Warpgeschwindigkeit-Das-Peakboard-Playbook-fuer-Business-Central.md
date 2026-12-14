---
title: "Business Central mit Peakboard verbinden"
description: "Business-Central-Daten in der Fertigung: Wir registrieren eine App in Entra ID, geben ihr Zugriff in Business Central und verbinden Peakboard über OData."
date: 2026-08-31 00:00:00 +0200
en_url: /microsoft-365/business-central/
tags: bestpractice office365
image: /assets/2026-08-31/title.png
image_header: /assets/2026-08-31/title.png
bg_alternative: true
read_more_links:
  - name: Microsoft Dataverse mit Peakboard erschließen
    url: /de/microsoft-365/dataverse/dynamics-extension/
  - name: Herr über das Dataverse - Eine Peakboard-Anwendung mit der Microsoft Power Platform verbinden
    url: /de/microsoft-365/dataverse/dataverse-extension/
  - name: Erste Schritte mit den neuen Office-365-Datenquellen
    url: /de/microsoft-365/office-365-datenquellen/
  - name: Weitere Artikel rund um Office 365
    url: /de/microsoft-365/
redirect_from:
  - /de/ERP-mit-Warpgeschwindigkeit-Das-Peakboard-Playbook-fuer-Business-Central.html
permalink: /de/microsoft-365/business-central/
---
Peakboard liest Microsoft Dynamics 365 Business Central über die OData-API, mit einer in Microsoft Entra ID registrierten App und dem OAuth2-Client-Credentials-Verfahren, sodass Artikel, Aufträge und Fertigungsaufträge auf die Bildschirme in der Fertigung kommen. In diesem Artikel erledigen wir die einmalige Einrichtung in Entra und in Business Central, einschließlich der leicht vergessenen Berechtigungssätze, und verbinden die OData-Datenquelle in Peakboard.

Microsoft Dynamics 365 Business Central ist das System, bei dem viele mittelständische Fertiger landen, wenn ihnen SAP zu viel Zeremonie ist. Es speichert, was jedes ERP speichert - Artikel, Bestellungen, Verkaufsaufträge, Fertigungsaufträge, Lagerbewegungen - und stellt fast alles davon über eine REST/OData-API bereit, abgesichert über dieselbe Azure-AD-Identität, die wir ohnehin für den Rest unseres Microsoft-Stacks nutzen. Diese Kombination macht es zu einem natürlichen Backend für Peakboard, sobald wir das Büro verlassen und in die Fertigung gehen. Die Logistik ist der naheliegende erste Kandidat: ein Wareneingangsbildschirm, der offene Bestellungen direkt aus Business Central liest, ein Kommissionierterminal, das offene Verkaufsaufträge Zeile für Zeile abarbeitet, ein Andon-Board, das von Lagerbeständen gesteuert wird. Die Produktion ist der nächste: eine Kachel neben der Linie, die den aktiven Fertigungsauftrag, die Sollmenge und die bereits rückgemeldete Menge zeigt - so sieht der Werker die Wahrheit aus dem ERP, ohne je per Alt-Tab hineinwechseln zu müssen. Business Central plus Peakboard zahlt sich genau dann aus, wenn die Echtzeitentscheidung, die der Werker treffen muss, ihre maßgebliche Datenquelle bereits im ERP hat. Der Rest dieses Playbooks zeigt Schritt für Schritt, wie das geht.

## Die einmalige Einrichtung in Entra

Bevor Peakboard die Business-Central-API aufrufen kann, brauchen wir eine Identität, unter der der Aufruf läuft. Im Microsoft Entra Admin Center registrieren wir eine neue Anwendung - unsere heißt **Peakboard-BC** - und fügen unter **API permissions** zwei Einträge hinzu: **Dynamics 365 Business Central > API.ReadWrite.All** als *Application*-Berechtigung (sie gibt Peakboard vollen Lese- und Schreibzugriff auf die Webservice-API von BC) und **Microsoft Graph > User.Read** als *Delegated*-Berechtigung für die Anmeldung. Für beide muss ein Administrator auf **Grant admin consent for the tenant** klicken, bevor die grünen Haken daneben erscheinen.

![Microsoft-Entra-App-Registrierung Peakboard-BC auf der Seite API permissions mit erteilter Administratorzustimmung für Dynamics 365 Business Central API.ReadWrite.All neben Microsoft Graph User.Read](/assets/2026-08-31/microsoft-entra-app-registration-business-central-api-permissions.png)

Solange wir noch im Portal sind, erzeugen wir unter **Certificates & secrets > New client secret** einen geheimen Clientschlüssel und kopieren den Wert sofort - er wird nur einmal angezeigt. Dieser Schlüssel ist zusammen mit der Mandanten-ID und der Anwendungs-ID (Client-ID) von der Übersichtsseite das, womit sich Peakboard im nächsten Abschnitt an der API authentifiziert.

## Die Seite von Business Central

Entra kennt die App jetzt, Business Central aber noch nicht - und solange das so ist, bringt uns auch das gültigste Token nicht hinein. Im Business-Central-Client öffnen wir die Suchleiste und geben **Microsoft Entra Applications** ein. Damit öffnet sich die Liste der externen Apps, von denen BC API-Aufrufe annimmt. Wir legen eine neue Zeile an, fügen die Client-ID unserer Entra-App ein, setzen **State** auf **Enabled** und klicken auf **Grant Consent**, um die gegenseitige Vertrauensstellung auch von BC-Seite aus zu bestätigen.

![Die Karte Microsoft Entra Application in Business Central für Peakboard-BC mit dem Status Enabled und einer Tabelle User Permission Sets mit zugeordneten rollenbasierten Berechtigungssätzen](/assets/2026-08-31/business-central-entra-application-card-with-permission-sets.png)

Die Hälfte, die man leicht vergisst, ist die Tabelle **User Permission Sets** weiter unten auf der Karte. Alles, was die App in Business Central tun darf, läuft über diese Berechtigungssätze: Bleibt die Tabelle leer, authentifiziert sich jeder API-Aufruf zwar problemlos, liefert dann aber nichts als Fehler wegen fehlender Berechtigungen ("insufficient permissions").

## Die OData-Datenquelle anbinden

Mit der auf beiden Seiten registrierten App und den Client-Anmeldedaten in der Hand können wir Peakboard endlich auf die API richten. Im Designer fügen wir eine **OData**-Datenquelle hinzu, setzen die **Base URL** auf `https://api.businesscentral.dynamics.com` und stellen den **Authentication Type** auf **OAuth** um. In der OAuth-Konfiguration steckt der größte Teil der eigentlichen Arbeit:

- **Grant type**: **OAuth2 - client credentials grant** (der Service-zu-Service-Flow, der zur in Entra erteilten Application-Berechtigung passt).
- **Access token URL**: `https://login.microsoftonline.com/<TenantID>/oauth2/v2.0/token` - mit der Mandanten-ID aus der Entra-Übersicht an der passenden Stelle.
- **Client ID** und **Client secret**: die Werte, die wir bei der App-Registrierung gesichert haben.
- **Scope**: `https://api.businesscentral.dynamics.com/.default` - das Suffix `.default` weist Entra an, die Berechtigungen zu verwenden, denen wir bereits zugestimmt haben.

Ein Klick auf **Request token**, der Status wechselt auf Authorized, und der schwierige Teil liegt hinter uns.

![Der Editor der Peakboard-OData-Datenquelle mit geöffnetem OAuth-Konfigurationsdialog: Client-Credentials-Grant, Microsoft-Token-URL, Client-ID und Secret sowie der Business-Central-Scope .default](/assets/2026-08-31/peakboard-designer-odata-business-central-oauth-configuration.png)

Der **URL path** der Datenquelle lautet `/v2.0/<tenant-ID>/<environment-name>/ODataV4` - der Umgebungsname ist der Name der Ziel-Instanz von Business Central (in unserem Fall eine Sandbox). Business Central erwartet außerdem bei jeder Anfrage einen Hinweis auf das Unternehmen, den der Designer als Request-Header entgegennimmt. Unter **Headers** fügen wir einen Schlüssel **Company** mit dem Unternehmenscode als Wert hinzu.

![Der Bereich Request Headers der Peakboard-OData-Datenquelle mit hervorgehobener Company-Header-Zeile](/assets/2026-08-31/peakboard-designer-odata-business-central-company-header.png)

Ab hier verhält sich die Datenquelle wie jede andere OData-Quelle im Designer. Ein Klick auf **Load** im Bereich Entity lädt das `$metadata`-Dokument und füllt das Dropdown **Entity sets** mit allem, was Business Central uns bereitstellt. In unserem Beispiel wählen wir `KVSKBAProductionOrder`, wählen die Spalten aus, die uns interessieren (`No`, `Status`, `Description`), und tragen einen normalen OData-Filter in das Feld **Filter string** ein - in unserem Screenshot `Status eq 'Released' and contains(Description,'wagen')`, was die Vorschau auf freigegebene Fertigungsaufträge eingrenzt, deren Beschreibung das Wort "wagen" enthält. Der Bereich Preview rechts füllt sich mit echten Zeilen direkt aus Business Central.

![Die Peakboard-OData-Datenquelle, konfiguriert gegen Business Central, mit geladener Entität KVSKBAProductionOrder, einem Filter-String und einer Vorschau freigegebener Fertigungsaufträge](/assets/2026-08-31/peakboard-designer-odata-business-central-entity-load-and-preview.png)
