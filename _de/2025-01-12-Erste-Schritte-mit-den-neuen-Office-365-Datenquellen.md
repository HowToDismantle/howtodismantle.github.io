---
title: "Office-365-Datenquellen in Peakboard im Überblick"
description: "Seit 2025 hat Peakboard eigene Datenquellen für Office 365, die die Graph API kapseln. Wir erklären Anmeldung und Berechtigungen für alle davon."
date: 2025-01-12 00:00:00 +0000
en_url: /microsoft-365/office-365-data-sources/
tags: office365
image: /assets/2025-01-12/title.jpg
image_header: /assets/2025-01-12/title_landscape.jpg
read_more_links:
  - name: Artikel rund um Office 365
    url: /de/microsoft-365/
  - name: Mehr Schwung im Arbeitsalltag - Ein Continuous-Improvement-Board der nächsten Generation mit Office 365 To Do
    url: /de/microsoft-365/microsoft-to-do/
redirect_from:
  - /de/Erste-Schritte-mit-den-neuen-Office-365-Datenquellen.html
permalink: /de/microsoft-365/office-365-datenquellen/
---
Seit Anfang 2025 hat Peakboard eingebaute Office-365-Datenquellen für Kalender, Outlook, Teams, To Do und SharePoint-Listen, die im Hintergrund die Microsoft Graph API nutzen, ganz ohne eigene API-Aufrufe. In diesem Artikel erklären wir, wie sich diese Datenquellen authentifizieren und welche Berechtigungen sie brauchen, die gemeinsame Grundlage aller anderen Artikel in unserem Ordner [Microsoft 365](/de/microsoft-365/).

Vor über einem Jahr haben wir eine Artikelserie über die [Microsoft Graph API](/de/microsoft-365/graph-api/) veröffentlicht. Darin haben wir die Graph API genutzt, um auf verschiedene Objekte aus Office 365 zuzugreifen: Kalender, SharePoint-Listen, Teams-Chats und mehr.

Anfang 2025 hat Peakboard neue Datenquellen eingeführt, mit denen sich Office-365-Objekte ohne direkte Nutzung der Graph API ansprechen lassen. Unter der Haube kommt zwar weiterhin die Graph API zum Einsatz, sie ist aber in den Datenquellen gekapselt. Für Peakboard-Anwender wird das Ganze dadurch deutlich einfacher.

In diesem Artikel geben wir eine grundlegende Einführung in die neuen Office-365-Datenquellen und konzentrieren uns dabei auf Authentifizierung und Autorisierung. So müssen wir diese Informationen in künftigen Artikeln nicht jedes Mal wiederholen.

## Autorisierungsmethoden

Es gibt zwei Methoden, mit denen sich eine Datenquelle Zugriff auf das Office-365-Backend verschaffen kann.

Die erste Methode ist die Multi-Tenant-Anwendung. Dabei meldet sich Peakboard mit einem gültigen Benutzerkonto an, liest Daten und ändert sie gegebenenfalls. Damit das funktioniert, muss der Office-365-Admin diese Art von externem Zugriff erlauben. Das ist die einfachere Methode, weil im Backend-System keine zusätzlichen Objekte konfiguriert werden müssen.

Die zweite Methode, die auch von Microsoft empfohlen wird, ist eine Single-Tenant-Anwendung über eine registrierte App. Der große Vorteil: Der Office-365-Admin behält die volle Kontrolle darüber, welche Berechtigungen vergeben werden. So kann er genau die Berechtigungen erteilen, die wirklich nötig sind. Außerdem kann der Admin der App die Berechtigungen jederzeit für alle Benutzer wieder entziehen, ohne andere Aktivitäten im Unternehmen zu beeinträchtigen. Bei großen Unternehmenslösungen ist das also vermutlich der richtige Weg.

![Peakboard-Office-365-Datenquelle, Connection mit den Optionen Use multi-tenant Application samt Authorize und single-tenant](/assets/2025-01-12/005.png)

## Multi-Tenant-Zugriff

Beim Multi-Tenant-Zugriff müssen wir lediglich den üblichen Office-365-Autorisierungsprozess durchlaufen. Je nach Konfiguration des Sicherheits-Backends geschieht das meist mit 2FA oder weiteren Schritten.

![Peakboard-Office-365-Datenquelle mit Multi-Tenant-Option und Fenster Authorization, das die Microsoft-Anmeldeseite zeigt](/assets/2025-01-12/006.png)

Sobald Peakboard die entsprechenden Berechtigungen erteilt wurden, lässt sich die Datenquelle sofort verwenden.

## Single-Tenant-Anwendung

Die Methode mit der Single-Tenant-Anwendung ist etwas aufwendiger: Wir müssen dafür eine registrierte App im Backend von Microsoft Entra ID einrichten. Dazu öffnen wir das [Azure Portal](https://portal.azure.com/#view/Microsoft_AAD_IAM/ActiveDirectoryMenuBlade/~/RegisteredApps). Falls der Link nicht funktioniert, ist Microsoft Entra ID jederzeit auch über das normale Menü erreichbar.

Die App-Registrierung finden wir im Menü auf der linken Seite. Dort legen wir einen neuen Eintrag an:

![Microsoft-Entra-ID-Seite App registrations mit markiertem Menüpunkt App registrations und New registration für Peakboard](/assets/2025-01-12/010.png)

Wir geben der neuen Registrierung einen schönen Namen und belassen alle Werte auf ihren Standardeinstellungen (sofern nicht anders angegeben):

![Entra-ID-Formular Register an application mit Name MyDismantleApp und Single-Tenant-Kontotyp für die Peakboard-Datenquellen](/assets/2025-01-12/020.png)

Der wichtigste Schritt ist, der registrierten App die nötigen Berechtigungen zu geben. Der folgende Screenshot zeigt eine typische API-Berechtigung. `Tasks` steht für die To-do-Einträge in Office, und `ReadWrite` steht für die Berechtigung, die Aufgaben zu lesen und zu ändern. Alle möglichen Berechtigungen sind über einen Berechtigungsbaum erreichbar, der beim Hinzufügen einer neuen Berechtigung erscheint.

Neben den Graph-API-Berechtigungen, die die Grundlage für die Office-365-Datenquelle in Peakboard bilden, gibt es noch weitere Berechtigungen, zum Beispiel für den Zugriff auf Power BI.

![Entra-ID-API-Berechtigungen von MyDismantleApp mit Add a permission, delegiertem Tasks.ReadWrite und User.Read für Peakboard](/assets/2025-01-12/030.png)

Zum Schluss müssen wir noch "public client flows" für den Authentifizierungsprozess erlauben. Das ist für alle externen Desktop-Anwendungen wie den Peakboard Designer zwingend erforderlich.

![Entra-ID-Seite Authentication von MyDismantleApp mit Allow public client flows auf Yes, nötig für den Peakboard Designer](/assets/2025-01-12/040.png)

Die Application ID und die Client ID der registrierten App tragen wir in der Datenquelle ein und durchlaufen anschließend den Autorisierungsprozess.

![Entra-ID-Übersicht von MyDismantleApp mit markierter Application Client ID und Directory Tenant ID für Peakboard](/assets/2025-01-12/050.png)

![Peakboard-Office-365-Datenquelle mit Option Use single-tenant Application, ausgefüllter Client- und Tenant-ID und Authorize](/assets/2025-01-12/060.png)

## Ergebnis und Fazit

Nach erfolgreicher Authentifizierung können wir die neue Datenquelle sofort nutzen. Wenn mehrere Datenquellen auf Basis der Office-365-Anbindung angelegt werden, empfiehlt es sich sehr, die Verbindung wiederzuverwenden.
