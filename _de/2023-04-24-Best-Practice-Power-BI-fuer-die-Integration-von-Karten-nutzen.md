---
title: "Karten aus Power BI in Peakboard einbinden"
description: "Karten im Peakboard-Dashboard über Power BI: Wir bauen einen Bericht mit Blasenkarte, heften ihn an ein Dashboard und betten die Karte in Peakboard ein."
date: 2023-04-24 12:00:00 +0200
en_url: /microsoft-365/power-bi/maps/
tags: tutorial bestpractice office365
image: /assets/2023-04-24/title.png
read_more_links:
  - name: Microsoft Power BI Playground für Einsteiger (Englisch)
    url: https://playground.powerbi.com/en-us/
  - name: Microsoft-Dokumentation - Einen Bericht einbetten (Englisch)
    url: https://learn.microsoft.com/en-us/javascript/api/overview/powerbi/embed-report
downloads:
  - name: PowerBIMapIntegration.pbmx
    url: /assets/2023-04-24/PowerBIMapIntegration.pbmx
redirect_from:
  - /de/Best-Practice-Power-BI-fuer-die-Integration-von-Karten-nutzen.html
permalink: /de/microsoft-365/power-bi/karten/
---
Eine Peakboard-Anwendung kann eine Karte zeigen, indem sie eine Kachel aus einem Power-BI-Dashboard einbettet, sodass Kartenvisuals aus Power BI neben Live-Daten aus anderen Quellen auf demselben Bildschirm stehen. In diesem Artikel bauen wir einen Power-BI-Bericht mit einer Blasenkarte der zehn größten Volkswirtschaften Asiens, heften die Karte an ein Dashboard und setzen sie auf eine Peakboard-Oberfläche. Weitere Artikel liegen in unserem Ordner [Power BI](/de/microsoft-365/power-bi/).

Viele nutzen Peakboard als Medium, um Power-BI-Dashboards mit anderen Daten zusammenzubringen und ein Dashboard zu bauen, das Visuals und Daten aus Power BI mit solchen aus anderen Quellen kombiniert. Im heutigen Artikel sehen wir uns an, wie genau das funktioniert. Wir bauen einen Power-BI-Bericht mit bestimmten Elementen, darunter eine Karte, die wir auf ein Peakboard-Canvas setzen.

## Den Power-BI-Bericht bauen

Unser Beispielbericht enthält eine Tabelle der zehn größten Volkswirtschaften Asiens mit ihrem BIP. Neben der Tabelle stellt eine Karte die Daten dar. Jede Blase steht für ein Land. Die PBIX-Datei steht [hier](/assets/2023-04-24/GDPPerCountry.pbix) zum Download bereit.

![Power-BI-Desktop-Bericht mit BIP-Tabelle von zehn asiatischen Ländern und Blasenkarte, später in Peakboard eingebettet](/assets/2023-04-24/010.png)

Diesen Bericht laden wir in einen Power-BI-Arbeitsbereich hoch. Außerdem legen wir dort ein neues, leeres Dashboard an.

![Power-BI-Arbeitsbereich DismantleWorkspace mit Dashboard DismantleDashboard und Bericht GDPPerCountry für Peakboard](/assets/2023-04-24/020.png)

Wir öffnen den Bericht aus der Übersicht des Arbeitsbereichs und klicken auf die Pinnadel in der rechten oberen Ecke des Karten-Visuals. Dann heften wir es an das Dashboard an. Das war's! Das Visual muss nur irgendwo an einem Dashboard angeheftet sein, damit wir es später in Peakboard auswählen können. In der Sprache von Power BI heißt so etwas dann _Kachel_.

![Power-BI-Dialog Pin to dashboard heftet das Kartenvisual an das bestehende DismantleDashboard für Peakboard an](/assets/2023-04-24/025.png)

## Voraussetzungen für das Einbetten von Power-BI-Artefakten

Um Power-BI-Berichte und -Kacheln in externe Anwendungen einzubetten, brauchen wir zuerst eine registrierte App im Azure AD. Wie das geht, steht in der [Peakboard-Dokumentation](https://help.peakboard.com/controls/Extended/en-power-bi.html). Dort ist jeder Schritt erklärt, insbesondere wie wir an die Client-ID und die Tenant-ID kommen, die wir später brauchen.

Daneben brauchen wir die Anmeldedaten eines Benutzers, der Zugriff auf den zuvor angelegten Arbeitsbereich hat.
Neben der App-Registrierung ist also ein echter Benutzer nötig. Das ergibt nicht besonders viel Sinn, aber Microsoft hat es nun einmal so entworfen; Beschwerden gehen also an Microsoft. Ebenfalls unglücklich: Dieses Verfahren unterstützt keine Zwei-Faktor-Authentifizierung. Falls also eine 2FA-Richtlinie aktiv ist, muss sie für genau diesen Benutzer deaktiviert werden, und seine Berechtigungen sollten so weit wie möglich eingeschränkt werden, um ein akzeptables Sicherheitsniveau zu halten.

## Das Board bauen

Auf der Peakboard-Seite ziehen wir zunächst ein neues Power-BI-Control auf das Canvas. Das Control fragt nach den IDs, die wir bei der Einrichtung der App-Registrierung gesammelt haben. Außerdem fragt es nach einem Benutzer mit ausreichenden Berechtigungen für den Arbeitsbereich. Nachdem alle Angaben eingetragen sind, melden wir uns an.

![Reiter Authentication des Peakboard-Power-BI-Controls mit Client-ID, Tenant-ID, Benutzername, Passwort und Log in](/assets/2023-04-24/030.png)

Im nächsten Bereich lässt sich der Name des freigegebenen Arbeitsbereichs auswählen. Ist der Benutzer, der den Arbeitsbereich angelegt hat, derselbe wie der hier verwendete, handelt es sich möglicherweise um einen _privaten_ statt um einen _freigegebenen_ Arbeitsbereich.

Peakboard kann zwei Arten von Objekten einbetten: Berichte oder Dashboard-Kacheln. In der Praxis bevorzugen die meisten eine einzelne Kachel eines Dashboards statt eines ganzen Berichts, weil das sauberer und einfacher ist. Die Entscheidung hängt aber vom Anwendungsfall ab. Wir bleiben bei unserem Beispiel-Dashboard, wie im Screenshot zu sehen.

![Einstellungen des Peakboard-Power-BI-Controls mit Shared Workspace, Dashboard Tile, DismantleDashboard und Kachel Sum of GDP](/assets/2023-04-24/040.png)

Und schon ist alles bereit, und unsere Dashboard-Kachel erscheint als Teil des Peakboard-Canvas.

![Peakboard-Designer-Canvas mit Titel Asian Country's GDP und eingebetteter Power-BI-Blasenkarte asiatischer Volkswirtschaften](/assets/2023-04-24/050.png)

## Fehlerbehebung und Tipps

- Bei den API-Berechtigungen während der App-Registrierung ist große Sorgfalt nötig. Die Berechtigungen sind in der Hilfe aufgeführt, können aber je nach Anwendungsfall abweichen. Unter Umständen müssen zusätzliche Berechtigungen hinzugefügt werden.
- Auch mit Benutzername und Passwort ist sorgfältig umzugehen, besonders wenn 2FA abgeschaltet wird. Die Berechtigungen des Benutzers sollten so weit wie möglich eingeschränkt sein.
- In den meisten Fällen sind Dashboard-Kacheln besser als ein ganzer Bericht. Im Zweifel also lieber die Kacheln verwenden.
