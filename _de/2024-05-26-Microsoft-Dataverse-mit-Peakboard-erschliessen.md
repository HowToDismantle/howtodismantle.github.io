---
title: "Microsoft Dataverse mit der Dynamics-Extension anbinden (bis Peakboard 4.0)"
seo_title: "Microsoft Dataverse mit der Dynamics-Extension anbinden"
description: "Microsoft Dataverse in Peakboard bis Version 4.0: Wir registrieren eine App in Entra ID und lesen Dataverse-Entitäten sicher mit der Dynamics-Extension."
date: 2024-05-28 02:00:00 +0200
en_url: /microsoft-365/dataverse/dynamics-extension/
tags: bestpractice office365
image: /assets/2024-05-26/title.png
read_more_links:
  - name: SharePoint zerlegt - Technische Zeichnungen in einer Dokumentbibliothek ablegen und dynamisch in Peakboard laden
    url: /de/microsoft-365/sharepoint/dokumentbibliothek/
  - name: MS Graph API - Grundlagen und erste Schritte
    url: /de/microsoft-365/graph-api/grundlagen/
  - name: Peakboard-Dynamics-Extension auf GitHub (Englisch)
    url: https://github.com/Peakboard/PeakboardExtensions/tree/master/MicrosoftDynamics365
downloads:
  - name: D365GetOrders.pbmx
    url: /assets/2024-05-26/D365GetOrders.pbmx
redirect_from:
  - /de/Microsoft-Dataverse-mit-Peakboard-erschliessen.html
permalink: /de/microsoft-365/dataverse/dynamics-extension/
---
Microsoft Dataverse ist die Cloud-Datenbank hinter Dynamics 365 und Power Apps, und Peakboard bis Version 4.0 liest ihre Entitäten mit der Dynamics-Extension und einer in Microsoft Entra ID registrierten App statt mit Benutzername und Passwort. In diesem Artikel richten wir die App-Registrierung ein und fragen Dataverse Schritt für Schritt ab. Ab Peakboard 4.1 ersetzt die [Dataverse-Extension](/de/microsoft-365/dataverse/dataverse-extension/) diesen Weg.

Das Rückgrat jeder Dynamics-365-Anwendung ist Microsoft Dataverse. Das gilt für Standard-D365-Apps wie CRM oder Business Central, aber auch für jede Art von Power App. Dataverse lässt sich also als eine Art cloudbasierte Datenbank betrachten.

Dieser Artikel ist eine Schritt-für-Schritt-Anleitung für den Zugriff auf Dataverse-Entitäten. Der knifflige Teil ist die Authentifizierung. Grundsätzlich ist der Zugriff auf die Dataverse-Daten mit normalem Benutzernamen und Passwort möglich, aber definitiv nicht empfehlenswert.

In diesem Artikel registrieren wir eine App in einem Microsoft-Entra-Verzeichnis und greifen dann über diese App auf die Daten zu. Das ist deutlich sicherer als Benutzername und Passwort.

## Die Dynamics-Extension installieren

Peakboard unterstützt Dataverse nicht nativ, deshalb müssen wir zuerst die [Dynamics-Extension](https://templates.peakboard.com/extensions/Microsoft-Dynamics-365/en) installieren. Dazu klicken wir auf **Manage Extension** und wählen die Dynamics-Extension aus. Nach einem Neustart des Peakboard Designers steht die Liste zur Verfügung.

Der Name der Extension ist aus historischen Gründen etwas verwirrend und ungenau. Genauer gesagt handelt es sich um eine *Dataverse*-Extension, und was wir abfragen, ist eine *Entitätsliste*.

![Peakboard-Menü Add data source mit hervorgehobenem Microsoft Dynamics 365, CRM List und dem Eintrag Manage extensions](/assets/2024-05-26/010.png)

![Peakboard-Dialog Manage extensions, die Extensions Microsoft Dynamics 365 und Microsoft Graph sind als Installed markiert](/assets/2024-05-26/020.png)

## Eine App im Microsoft-Entra-ID-Verzeichnis registrieren

Um später ohne Benutzername und Passwort auf die Daten zuzugreifen, müssen wir eine App im Entra-ID-Verzeichnis des Azure-Portals des Unternehmens registrieren. Der folgende Screenshot zeigt, wie das geht:

![Microsoft-Entra-ID-Seite App registrations mit dem Button New registration und dem Eintrag DismantleApp für Peakboard](/assets/2024-05-26/030.png)

In den Details der App registrieren wir ein Client Secret:

![Entra-ID-Seite Certificates and secrets von DismantleApp mit Client Secrets, darunter D365Samples, für den Peakboard-Zugriff](/assets/2024-05-26/040.png)

Außerdem brauchen wir die Client-ID. Sie findet sich im Verwaltungsbereich **Overview** der registrierten App.

![Entra-ID-Übersicht von DismantleApp mit Anzeigename und unkenntlicher Application Client ID für die Peakboard-Datenquelle](/assets/2024-05-26/050.png)

Zusätzliche Rechte oder andere Berechtigungsattribute sind nicht nötig.

## Die registrierte App der Dataverse-Umgebung zuweisen

Bevor wir die registrierte App nutzen können, müssen wir sie der Power-Apps-Umgebung zuweisen:

1. Im [Power Apps admin center](https://admin.powerplatform.microsoft.com/) wählen wir die Umgebung aus, auf die wir zugreifen wollen.
2. Wir gehen zu **Settings > User + permission > Application users**.
3. Über **New App User** fügen wir die zuvor registrierte App der Liste der Anwendungsbenutzer hinzu.

![Power Platform Admin Center, Seite Application users der Peakboard-Umgebung mit hervorgehobenem Button New app user](/assets/2024-05-26/055.png)

Nach dem Hinzufügen der App müssen wir ihr eine passende Sicherheitsrolle zuweisen. Welche das ist, hängt von den vorhandenen Rollen in der Power-Apps-Umgebung ab. Spielen Rollen keine Rolle und soll es einfach nur funktionieren, kann die Rolle *System Administrator* zugewiesen werden. Damit erhält die App vollen Zugriff auf alle Daten im Dataverse.

![Power-Platform-Liste Application users mit gewählter DismantleApp und Menüeintrag Edit security roles für Peakboard](/assets/2024-05-26/060.png)

## Views verwenden

Grundsätzlich gibt es zwei Möglichkeiten, auf die Daten zuzugreifen:

1. Wir greifen direkt auf die Entität im Dataverse zu, mit allen Attributen und allen Zeilen.
2. Wir verwenden eine *View*.

Eine View zu verwenden, ist der bevorzugte Weg. Views lassen sich direkt in der Power-Apps-Entwicklungsumgebung erstellen. Der folgende Screenshot zeigt eine View so, wie ein Endanwender sie im CRM-Portal sieht. Die View basiert auf der Entität `salesorder` im D365-CRM-System. Sie zeigt mehrere Aufträge für das Versandteam und nur eine sehr begrenzte Zahl von Attributen (Spalten). Darauf greift später unsere Peakboard-Datenquelle zu.

![Dynamics-365-CRM-Ansicht 1.2 Orders for Shipment mit Kundenaufträgen, Status, Beträgen und Land, die Peakboard ausliest](/assets/2024-05-26/070.png)

## Die Datenquelle einrichten

Zurück im Peakboard Designer können wir nun mit der zuvor installierten Extension eine Dynamics-365-Datenquelle anlegen. Für den Zugriff auf die View brauchen wir nur vier Werte:

* Die URL des Dynamics-365- bzw. Dataverse-Systems.
* Die Client-ID.
* Das Client Secret.
* Den Namen der View. Die Combobox listet alle Views im System auf. Jeder Eintrag beginnt mit dem Namen der Entität, gefolgt von einem senkrechten Strich (Pipe) und dem eigentlichen Namen der View. Die Einträge sind alphabetisch nach Entitätsname sortiert.

![Peakboard-Dialog CRM List mit Dynamics-URL, Option Client ID / Secret und Ansicht salesorder 1.2 Orders for Shipment](/assets/2024-05-26/080.png)


## Ergebnis und Fazit

Die eigentliche Ausgabe im Screenshot ist nicht der interessante Teil. Interessant ist, wie wir die registrierte App in Azure eingerichtet, an eine Dataverse-Umgebung gebunden und dann mit Client-ID und Client Secret auf die Daten zugegriffen haben.

Noch einmal der Hinweis: Benutzername und Passwort zu verwenden, ist nicht sicher. Eine registrierte App in Azure ist der richtige Weg, und es ist dringend zu empfehlen, sich daran zu halten, besonders in Produktivumgebungen.

![Peakboard-Tabelle mit Dataverse-Versandaufträgen, Spalten Order Description, Status, Owner und Country](/assets/2024-05-26/090.png)
