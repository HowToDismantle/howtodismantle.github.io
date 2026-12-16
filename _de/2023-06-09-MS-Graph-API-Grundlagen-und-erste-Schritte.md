---
title: "Grundlagen der MS Graph API mit Peakboard"
description: "Grundlagen der MS Graph API für Peakboard: App in Entra ID registrieren, Aufrufe im Graph Explorer testen und die drei Listentypen der Extension nutzen."
date: 2023-06-09 12:00:00 +0200
en_url: /microsoft-365/graph-api/basics/
tags: msgraph office365
image: /assets/2023-06-09/title.png
redirect_from:
  - /de/MS-Graph-API-Grundlagen-und-erste-Schritte.html
permalink: /de/microsoft-365/graph-api/grundlagen/
---
Die Microsoft Graph API ist die gemeinsame REST-Schnittstelle zu fast allen Daten in Microsoft 365, und Peakboard ruft sie über die MS-Graph-Extension auf, sobald eine App-Registrierung in Microsoft Entra ID (früher Azure AD) die Berechtigungen vergibt. In diesem Artikel registrieren wir die App, testen Aufrufe im Graph Explorer und erklären die drei Listentypen der Extension, die Grundlage aller Artikel in unserem Ordner [MS Graph API](/de/microsoft-365/graph-api/).

Dieser Artikel behandelt die Grundlagen der Verwendung der MS Graph API mit Peakboard. Das ist etwas trocken, aber es muss sein. Sorry dafür.

## Die Extension

Stand Juni 2023 unterstützt Peakboard Graph-Aufrufe nicht nativ, es gibt aber eine Extension, die diese Funktionalität nachrüstet. Mehr dazu findet sich auf der [Website](https://templates.peakboard.com/extensions/Microsoft-Graph/en) der Extension. Sie lässt sich wie jede andere Extension herunterladen und installieren.

## Die Listen

Nach der Installation der Extension stehen drei Arten von Listen zur Verfügung.

![Peakboard-Designer-Menü Extensions mit Microsoft-Graph-Listen User-Delegated Access, App-Only Access und User Functions](/assets/2023-06-09/010.png)

Hier die Unterschiede zwischen diesen drei Listen.

### User-Delegated Access
Der Zugriff auf die Graph-Daten erfolgt im Namen und mit den Berechtigungen eines bestimmten Benutzers. Bevor diese Liste verwendet werden kann, muss ein Authentifizierungsprozess durchlaufen werden. Die meisten Graph-Aufrufe erfordern diese Zugriffsart.

### App-Only Access
Der Zugriff auf die Graph-Daten erfolgt nur im Namen der Anwendung. Das ist einfacher zu handhaben als der User-Delegated Access.

### User Function
Eine User-Function-Liste kommt in der Regel dann zum Einsatz, wenn eine bestimmte Funktion aufgerufen werden soll, um eine Aktion auszuführen, statt eine Liste abzufragen. Die Authentifizierung läuft genauso ab wie beim User-Delegated Access.

## Der Graph Explorer

Microsoft bietet ein recht praktisches Werkzeug zum Durchsuchen und Testen von Graph-Funktionen, den [Graph Explorer](https://developer.microsoft.com/en-us/graph/graph-explorer). Am besten meistern wir eine neue Aufgabe, indem wir einen Aufruf zuerst im Explorer verstehen und ihn dann aus Peakboard heraus absetzen.

Außerdem gibt es eine ausgezeichnete [Dokumentation](https://learn.microsoft.com/en-us/graph/api/overview?view=graph-rest-1.0) mit vielen Beispielaufrufen.

## App-Registrierung in Azure

Für jede der drei Zugriffsarten muss sich der Aufrufer identifizieren. Dafür ist eine App-Registrierung in Azure AD nötig. Mit Administratorrechten wechseln wir in den Bereich App-Registrierungen und legen eine neue App an. Drei Dinge brauchen wir später:

1. Tenant ID
2. Client ID
3. Client Secret (bei Verwendung der App-Only-Liste)

![Übersicht der Azure-App-Registrierung für Peakboard mit Pfeilen auf Client-ID, Tenant-ID und den Link zu Client Credentials](/assets/2023-06-09/020.png)

Wichtig ist, dass Public Client Flows erlaubt sind.

![Azure-App-Registrierung, Seite Authentication für Peakboard mit dem Schalter Allow public client flows auf Yes gestellt](/assets/2023-06-09/030.png)

Außerdem sollte der Bereich API-Berechtigungen geprüft werden. Im Screenshot ist zu sehen, dass der App sehr viele Berechtigungen erteilt wurden. Welche Berechtigungen für einen Aufruf nötig sind, steht jeweils in der Dokumentation des entsprechenden Graph-Aufrufs.

![Azure-API-Berechtigungen für Peakboard mit erteilten Microsoft-Graph-Rechten wie Calendars.Read und Reports.Read.All](/assets/2023-06-09/040.png)

## Der erste Aufruf

Wir wechseln zurück in den Peakboard Designer und fügen den Datenquellen eine einfache App-Only-Liste hinzu. Dann tragen wir die drei Werte ein, die wir uns vorhin notiert haben (die IDs plus das Secret).

In der Combobox stehen bereits einige nützliche Aufrufe zur Verfügung, sodass für den ersten Schritt keine URL für den Graph-Aufruf angegeben werden muss. Wir wählen einfach `Users` und aktualisieren die Daten.

![Peakboard-Dialog der MS-Graph-App-Only-Liste mit Request Data Users und Vorschau von Spalten wie root_displayName](/assets/2023-06-09/050.png)

Wer sich nicht auf die vorgefertigten Aufrufe der Combobox verlassen möchte, verwendet einfach die Option `Custom Call`, wie im nächsten Screenshot zu sehen. In den meisten Artikeln dieses Blogs nutzen wir diese Option. Die HTTP-Aufrufe lassen sich direkt aus dem Graph Explorer dorthin kopieren und dann verwenden.

![Peakboard-MS-Graph-Liste mit aktivierter Checkbox Custom Call, Graph-URL für Users, Check-Button und leerem Request Body](/assets/2023-06-09/060.png)
