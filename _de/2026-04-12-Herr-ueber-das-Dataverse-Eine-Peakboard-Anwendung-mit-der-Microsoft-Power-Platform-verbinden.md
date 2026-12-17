---
title: "Microsoft Dataverse mit der Dataverse-Extension an Peakboard anbinden"
seo_title: "Microsoft Dataverse mit der Extension an Peakboard anbinden"
description: "Ab Peakboard 4.1 verbindet die Dataverse-Extension mit der Power Platform. Wir registrieren eine App in Entra ID und lesen Entitäten direkt oder per FetchXML."
date: 2026-04-12 00:00:00 +0000
en_url: /microsoft-365/dataverse/dataverse-extension/
tags: office365
image: /assets/2026-04-12/title.png
image_header: /assets/2026-04-12/title.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um Office 365
    url: /de/microsoft-365/
  - name: Dataverse-Extension (Englisch)
    url: https://templates.peakboard.com/extensions/Microsoft-Dataverse/en
  - name: FetchXML-Tutorial (Englisch)
    url: https://www.youtube.com/watch?v=d1-WWXND0x0&t=22s
redirect_from:
  - /de/Herr-ueber-das-Dataverse-Eine-Peakboard-Anwendung-mit-der-Microsoft-Power-Platform-verbinden.html
permalink: /de/microsoft-365/dataverse/dataverse-extension/
---
Ab Version 4.1 verbindet sich Peakboard mit der Dataverse-Extension mit Microsoft Dataverse, der Datenplattform der Power Platform, und authentifiziert sich dabei nur über eine App-Registrierung mit Client Secret in Microsoft Entra ID. In diesem Artikel registrieren wir die App und fragen Dataverse sowohl direkt über eine Entität als auch per FetchXML ab. Sie ersetzt die ältere [Dynamics-Extension](/de/microsoft-365/dataverse/dynamics-extension/).

Anfang 2024 haben wir gezeigt, wie man [auf Daten aus Microsoft Dynamics CRM zugreift](/de/microsoft-365/dataverse/dynamics-extension/). Seitdem hat Microsoft das Backend umgebaut, und auch die Architektur, mit der Peakboard Extensions verwaltet, hat sich deutlich verändert. Deshalb ist die Dynamics-Extension ab Peakboard-Version 4.1 nicht mehr verfügbar. Sie wurde offiziell durch die [Dataverse-Extension](https://templates.peakboard.com/extensions/Microsoft-Dataverse/en) ersetzt. In diesem Artikel sehen wir uns an, wie die neue Dataverse-Extension verwendet wird.

Einer der wichtigsten Unterschiede: Die neue Extension unterstützt zur Authentifizierung nur noch Client-Secret und App-Registrierung - Benutzername und Passwort gibt es nicht mehr. Beim Zugriff auf Dataverse-Daten können wir entweder eine Entität direkt abfragen oder FetchXML verwenden, eine verbreitete und mächtige Art, Dataverse-Abfragen zu definieren.

## Die Voraussetzungen schaffen

Die Sicherheitsschicht von Dataverse basiert auf Microsoft Entra ID. Dort müssen wir eine registrierte App anlegen.

![Liste App registrations in Microsoft Entra ID, der Button New registration ist markiert, um eine App für Peakboard anzulegen](/assets/2026-04-12/dataverse-connection-setup-example.png)

In der registrierten App legen wir ein neues Client-Secret an und notieren uns den Wert des Secrets für später.

![Seite Certificates & secrets der App-Registrierung für Peakboard in Entra ID, der Button New client secret ist hervorgehoben](/assets/2026-04-12/dataverse-authentication-settings-example.png)

Neben dem Client-Secret brauchen wir außerdem die Client-ID und die Tenant-ID.

![Übersicht der App-Registrierung für Peakboard in Entra ID mit markierter Application (client) ID und Directory (tenant) ID](/assets/2026-04-12/peakboard-dataverse-data-source-example.png)

Bei den API-Berechtigungen müssen wir "user_impersonation" aus dem Bereich "Dynamics CRM" hinzufügen.

![Seite API permissions der Peakboard-App in Entra ID mit markierter Berechtigung user_impersonation für Dynamics CRM](/assets/2026-04-12/dataverse-table-selection-example.png)

Im letzten Schritt setzen wir die richtigen Berechtigungen und Rollen in Power Apps. Mit den folgenden Schritten verknüpfen wir die Entra-ID-App mit einer bestimmten Umgebung und vergeben die nötigen Berechtigungen:

### Die Umgebung auswählen:
1. Wir melden uns im [Power Platform admin center](https://admin.powerplatform.microsoft.com/) an.
1. Im Navigationsbereich links wählen wir Manage -> Environments.
1. Wir klicken auf den Namen der Umgebung, auf die die App Zugriff erhalten soll.

### Zu den Application Users navigieren:
1. Auf der Detailseite der Umgebung wählen wir in der oberen Befehlsleiste Settings.
1. Wir klappen den Abschnitt Users + permissions auf und wählen Application users.
1. Den neuen App-Benutzer anlegen:
1. In der Befehlsleiste wählen wir + New app user.
1. Im seitlichen Bereich, der sich öffnet, klicken wir auf + Add an app.
1. Wir suchen die Anwendung über ihren Namen oder ihre Application (Client) ID, wählen sie aus und klicken auf Add.

### Business Unit und Security Roles zuweisen:
1. Business Unit: Wir wählen die passende Business Unit aus (meist die Stamm-Business-Unit).
1. Security Roles: Wir klicken auf das Edit-Symbol (Bleistift) neben Security roles und wählen die Rollen, die die nötigen Berechtigungen gewähren (z. B. System Administrator für vollen Zugriff oder eine eigene Rolle für eingeschränkten Zugriff).
1. Wir klicken auf Save und dann auf Create.

![Liste Application users im Power Platform admin center mit der App-Registrierung für Peakboard als aktivem Anwendungsbenutzer](/assets/2026-04-12/dataverse-data-preview-example.png)

## Erste Schritte mit der Dataverse-Extension

Die Dataverse-Extension lässt sich im Extension-Bereich des Datenquellen-Dialogs installieren. Nach der Installation stehen zwei Custom Lists zur Verfügung:

- Die Liste `Dataverse Entities` lädt die Daten einer Entität mit den festgelegten Attributen herunter. Sie eignet sich ideal für Entitäten, die nicht allzu viele Daten enthalten.
- Die Liste `Dataverse FetchXML` ist für komplexe Abfragen gedacht, die mehrere Entitäten umfassen oder erweiterte Filter benötigen.

![Peakboard-Katalog der Extensions mit der Kachel Microsoft Dataverse und den Optionen Dataverse Entities und FetchXML](/assets/2026-04-12/peakboard-dataflow-dataverse-example.png)

Wir beginnen mit der einfacheren Variante: `Dataverse Entities`. Dafür brauchen wir drei Werte aus der Einrichtung von vorhin: Client-ID, Tenant-ID und Client-Secret. Zusätzlich müssen wir die URL des Backends angeben. Bei einem Dynamics-CRM-Backend lautet die gängigste URL `MyCompany.crm4.dynamics.com`. Ist die URL unklar, findet sie sich in den Einstellungen der Umgebung, in der wir den App-Benutzer hinzugefügt haben.

![Eigenschaften der Dataverse-Datenquelle in Peakboard mit MaxRows 20, DataverseURL auf crm4.dynamics.com und App-Zugangsdaten](/assets/2026-04-12/dataverse-dataflow-transformation-example.png)

Für die Datendefinition geben wir den Namen der Entität und die herunterzuladenden Attribute an. Wichtig ist, dass wir die logischen Namen dieser Artefakte verwenden - das sind technische Namen in Kleinbuchstaben. Bei den Werten wird zwischen Groß- und Kleinschreibung unterschieden. Die Attribute werden durch Kommas getrennt, ohne Leerzeichen dazwischen.

![Peakboard-Datendialog DataverseEntities mit Entität account und den Attributen accountid, name, emailaddress1, telephone1](/assets/2026-04-12/dataverse-dataflow-output-example.png)

Alle Dataverse-Datentypen werden auf Peakboard-Datentypen abgebildet. Verknüpfte Entitäten werden durch ihre GUID dargestellt, sodass wir ganz einfach eine zweite Datenquelle mit der verknüpften Entität anlegen und beide anschließend über einen Dataflow verbinden können. Bei Optionssätzen wird der Klartextwert als Nutzdaten verwendet, nicht der zugrunde liegende numerische Wert.

## FetchXML

Für anspruchsvollere Abfragen steht die zweite Datenquelle der Dataverse-Extension bereit. Beim Datenzugriff funktioniert sie ähnlich wie die Entitätenliste, aber statt Entitäten und Attribute auszuwählen, bietet sie ein mehrzeiliges Textfeld, in das wir FetchXML eingeben, um die Abfrage zu definieren. FetchXML unterstützt mehrere Entitäten, Sortierung und Aggregation. Eine gute Einführung bietet [dieses Tutorial](https://www.youtube.com/watch?v=d1-WWXND0x0&t=22s).

![Peakboard-Datendialog DataverseFetchXML mit Fenster Edit property und einer FetchXML-Abfrage auf die Entität account](/assets/2026-04-12/peakboard-app-dataverse-integration-example.png)

## Fazit

Die neue Dataverse-Extension ist darauf ausgelegt, alle gängigen Anforderungen beim Auslesen von Daten aus dem Dataverse-Backend abzudecken. Vor allem FetchXML meistert selbst komplexe Fälle mühelos. Mit Hilfe der [XRM Toolbox](https://www.xrmtoolbox.com/) sollte sich das nötige XML problemlos erstellen lassen. Manchmal braucht es etwas Geduld, aber das Ergebnis lohnt sich.
