---
title: "Raumkalender mit der MS Graph API in Peakboard anzeigen"
description: "Raumkalender in Peakboard: Wir listen alle Besprechungsräume mit dem Graph-Aufruf findRooms auf und zeigen die Termine des gewählten Raums in einem Dashboard."
date: 2023-10-11 12:00:00 +0200
en_url: /microsoft-365/calendars/room-calendars/
tags: msgraph office365
image: /assets/2023-10-11/title.png
read_more_links:
  - name: MS Graph API - Grundlagen und erste Schritte
    url: /de/microsoft-365/graph-api/grundlagen/
  - name: Dokumentation der MS Graph API zu findRooms (Englisch)
    url: https://learn.microsoft.com/en-us/graph/api/user-findrooms
  - name: Dokumentation der MS Graph API zu list events (Englisch)
    url: https://learn.microsoft.com/en-us/graph/api/user-list-events
downloads:
  - name: GraphRooms.pbmx
    url: /assets/2023-10-11/GraphRooms.pbmx
redirect_from:
  - /de/MS-Graph-API-Zugriff-auf-die-Raumkalender-des-Unternehmens.html
permalink: /de/microsoft-365/kalender/raumkalender/
---
Besprechungsräume sind in Microsoft 365 Ressourcenpostfächer mit eigenem Kalender, deshalb listet Peakboard sie mit dem Graph-Aufruf `findRooms` auf und liest die Termine jedes Raums über `/users/{raum}/events`. In diesem Artikel bauen wir ein Dashboard, in dem der Benutzer einen Raum aus einer Liste wählt und dessen Buchungen sieht. Heute ist die [Office-365-Kalender-Datenquelle](/de/microsoft-365/kalender/office-365-kalender/) der einfachere Weg.

In diesem Artikel sehen wir uns an, wie sich Raumkalender mit der Graph API von Microsoft in Peakboard integrieren lassen.

Wir bauen ein Dashboard, in dem der Anwender einen Raum auswählt und anschließend die Termine dieses Raums angezeigt bekommt.

So sieht das fertige Dashboard aus. Nach dem Klick auf einen Raum ändert sich die Liste der Termine.

![Peakboard-Dashboard Office 365 Meeting Rooms mit Raum-Buttons links und einer Buchungstabelle mit Start, End und Occupied by](/assets/2023-10-11/010.gif)

Hier ein Überblick über die Schritte, mit denen wir dieses Dashboard bauen:

1. **Eine Variable für den ausgewählten Raum anlegen.** Damit behalten wir im Blick, welcher Raum ausgewählt ist.
1. **Eine Datenquelle für die Liste aller Räume anlegen.** Damit wissen wir, welche Räume der Anwender auswählen kann.
1. **Eine Datenquelle für die Termine des ausgewählten Raums anlegen.**
1. **Eine Raumauswahl mit einer Styled List anlegen.** Damit wählt der Anwender den Raum aus, den er sehen möchte.
1. **Ein Tabellen-Control anlegen, das die Termine des ausgewählten Raums anzeigt.**
1. **Ein Text-Control anlegen, das den ausgewählten Raum anzeigt.**

Die Grundlagen zur Verwendung der MS Graph API in Peakboard erklärt [dieser Artikel](/de/microsoft-365/graph-api/grundlagen/).

Dieser Artikel behandelt Raumkalender, nicht Gruppenkalender. Wie sich Gruppenkalender in Peakboard integrieren lassen, zeigt [dieser Artikel](/de/microsoft-365/kalender/gruppenkalender/).


## Eine Variable für den ausgewählten Raum anlegen

Wir brauchen eine Möglichkeit, uns den ausgewählten Raum zu merken. Dafür verwenden wir eine Variable. Wir aktualisieren diese Variable, wenn der Anwender einen Raum auswählt, und wir lesen sie aus, um zu wissen, welche Termine wir anzeigen sollen.

Wir legen also eine neue Variable an.

![Peakboard-Designer-Explorer mit geöffnetem Kontextmenü des Ordners Variables und hervorgehobenem Eintrag Add variable](/assets/2023-10-11/020.png)

Wir nennen sie `ActiveRooms` und stellen sicher, dass ihr Datentyp auf *String* steht.

![Peakboard-Dialog Add variable mit Variablenname ActiveRooms und Datentyp String, beide mit roten Kreisen markiert](/assets/2023-10-11/030.png)


## Eine Datenquelle für die Liste aller Räume anlegen

Wir brauchen eine Liste aller Räume, auf die unser API-Benutzer Zugriff hat.

Dazu legen wir eine neue Datenquelle vom Typ *Microsoft Graph User-Delegated Access* an.

Die Berechtigungen setzen wir auf `user.read offline_access User.Read.All`.

Den Custom Call setzen wir auf:

{% highlight url %}
https://graph.microsoft.com/beta/me/findRooms
{% endhighlight %}

Dieser API-Aufruf liefert eine Liste von Räumen in Form ihrer E-Mail-Adressen. Die MS Graph API identifiziert Räume über ihre E-Mail-Adresse, deshalb funktioniert das so.

Weitere Informationen zu diesem Endpunkt finden sich in der [offiziellen Dokumentation](https://learn.microsoft.com/en-us/graph/api/user-findrooms).

![Peakboard-MS-Graph-User-Delegated-Liste mit User.Read.All, Custom Call findRooms und Vorschau von root_name und root_address](/assets/2023-10-11/040.png)


## Eine Datenquelle für alle Termine des ausgewählten Raums anlegen

Als Nächstes brauchen wir eine Datenquelle, die die Termine des ausgewählten Raums abruft.

Wir legen eine Datenquelle vom Typ *Microsoft Graph App-Only Access* an.

Den Custom Call setzen wir auf:

{% highlight url %}
https://graph.microsoft.com/v1.0/users/#[ActiveRoom]#/events
{% endhighlight %}

Damit der API-Aufruf die Termine des ausgewählten Raums liefert, betten wir unsere Variable `ActiveRooms` direkt in den API-Aufruf ein. Zur Laufzeit wird `#[ActiveRoom]#` durch den Wert von `ActiveRoom` ersetzt.

Weitere Informationen zu diesem Endpunkt finden sich in der [offiziellen Dokumentation](https://learn.microsoft.com/en-us/graph/api/user-list-events).


## Eine Raumauswahl mit einer Styled List anlegen

Jetzt fügen wir eine Raumauswahl hinzu, damit der Anwender den gewünschten Raum auswählen kann.

Wir legen eine neue Styled List an. Als Datenquelle für die Liste dient unsere Datenquelle `UserGetAllRooms`.

In das Template setzen wir zwei Text-Controls. Eines zeigt die Spalte `root_name` an, also den Namen des Raums. Das andere zeigt die Spalte `root_address` an, also die E-Mail-Adresse des Raums.

![Peakboard-Dialog Edit template der Styled List bindet das Textfeld für den Raumnamen an die Spalte root_name](/assets/2023-10-11/060.png)

Für die Auswahlfunktion fügen wir dem Text-Control `root_name` ein Tapped-Event hinzu. Außerdem vergrößern wir das Text-Control so, dass es den größten Teil des Templates abdeckt und sich leicht antippen lässt.

![Peakboard-Dialog Edit template mit vergrößertem Textfeld für den Raumnamen und markiertem Button für das Tapped-Event-Skript](/assets/2023-10-11/070.png)

Hier das Skript für das Tapped-Event:

![Peakboard-Bausteine setzen ActiveRoom auf root_address der angetippten UserGetAllRooms-Zeile und laden die Terminliste neu](/assets/2023-10-11/080.png)

Es setzt die Variable `ActiveRoom` auf die E-Mail-Adresse des angeklickten Raums.


## Das Tabellen-Control für die Termine eines Raums anlegen

Nun fügen wir ein Tabellen-Control hinzu, das alle Termine des ausgewählten Raums anzeigt. Als Datenquelle setzen wir unsere Datenquelle `ApplicationGetEventsFromRoom`. Dann wählen wir die gewünschten Spalten aus.

![Peakboard-Spalteneditor der Tabelle für ApplicationGetEventsFromRoom mit Start, End und Occupied by als Spaltenbeschriftung](/assets/2023-10-11/050.png)


## Ein Text-Control für den aktuellen Raum anlegen

Zum Schluss fügen wir ein einfaches Text-Control hinzu, dessen Text auf die Datenquelle `ActiveRoom` gesetzt ist. So sieht der Anwender, welcher Raum gerade ausgewählt ist.

![Peakboard Designer mit Textfeld über der Termintabelle, gebunden an die Variable ActiveRoom für den gewählten Raum](/assets/2023-10-11/090.png)

## Fazit

Wir haben gesehen, wie sich mit der MS Graph API alle vorhandenen Räume auflisten und die Termine des ausgewählten Raums anzeigen lassen.

Das [fertige Dashboard](/assets/2023-10-11/GraphRooms.pbmx) steht zum Download bereit und kann direkt ausprobiert werden.
