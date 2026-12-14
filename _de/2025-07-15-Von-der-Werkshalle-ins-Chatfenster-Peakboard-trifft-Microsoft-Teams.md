---
title: "Microsoft Teams in eine Peakboard-Anwendung einbinden"
description: "Microsoft Teams in der Fertigung: Mit der Office-365-Teams-Datenquelle bauen wir einen Chat, in dem Werker Kanalnachrichten lesen, senden und beantworten."
date: 2025-07-15 00:00:00 +0000
en_url: /microsoft-365/microsoft-teams/
tags: office365
image: /assets/2025-07-15/title.png
image_header: /assets/2025-07-15/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um Office 365
    url: /de/microsoft-365/
  - name: Mehr Schwung im Arbeitsalltag - Ein Continuous-Improvement-Board der nächsten Generation mit Office 365 To Do
    url: /de/microsoft-365/microsoft-to-do/
downloads:
  - name: TeamsDemo.pbmx
    url: /assets/2025-07-15/TeamsDemo.pbmx
redirect_from:
  - /de/Von-der-Werkshalle-ins-Chatfenster-Peakboard-trifft-Microsoft-Teams.html
permalink: /de/microsoft-365/microsoft-teams/
---
Die Office-365-Teams-Datenquelle in Peakboard liest die Nachrichten eines Teams-Kanals und sendet neue Nachrichten und Antworten, sodass Werker und Büro ohne PC im selben Kanal miteinander sprechen. In diesem Artikel richten wir die Datenquelle ein und bauen einen einfachen Chat-Client in Peakboard. Wie Nachrichten direkt über die Graph API gesendet werden, zeigt [Teams-Nachrichten mit der Graph API senden](/de/microsoft-365/graph-api/teams-nachricht-senden/).

Wir haben schon viele Artikel darüber veröffentlicht, wie sich [Office 365 mit Peakboard](/de/microsoft-365/) integrieren lässt. In diesem Artikel widmen wir uns erneut Office 365 - diesmal aber mit der Frage, wie wir Microsoft Teams in Peakboard integrieren.

## Anwendungsbeispiele

Viele Unternehmen nutzen Microsoft Teams als Bindeglied zwischen den Werkern in der Halle und den Mitarbeitern im Büro. Es liegt also nahe, Teams in eine Peakboard-Anwendung zu integrieren, um die Kommunikation zwischen Büro und Werkshalle weiter zu verbessern.

Peakboard und Teams lassen sich auch nutzen, damit Maschinen in der Werkshalle mit den Mitarbeitern im Büro kommunizieren. Angenommen, eine Maschine - angebunden per OPC UA oder ein anderes Protokoll - läuft auf einen Fehler. Dann kann sie die Büromitarbeiter automatisch über einen Teams-Kanal benachrichtigen. Die Mitarbeiter können das Problem analysieren und besprechen, und zwar direkt im selben Teams-Kanal.

Und das sind nur zwei Beispiele. Die Kombination aus Peakboard und Teams ergibt eine wirkungsvolle Kommunikationslösung, die in vielen Szenarien nützlich ist.

In diesem Artikel zeigen wir, wie wir einen einfachen Chat-Client bauen, der sich in Teams einklinkt. Mit diesem Chat-Client können die Werker mit den Büromitarbeitern kommunizieren. Die Werker können Nachrichten senden, Antworten ansehen und auf Nachrichten antworten.


## Die Datenquelle einrichten

Zuerst legen wir eine neue Teams-Datenquelle an. Dann richten wir die Authentifizierung für die Datenquelle ein. Wie das geht, erklärt unser [Einstiegsleitfaden zu Office 365](/de/microsoft-365/office-365-datenquellen/). Der Authentifizierungsprozess ist für jede Office-365-Datenquelle derselbe.

Als Nächstes wählen wir das Team und den Kanal aus, die die Werker nutzen sollen. Wir wählen das Team *Dismantle Team* und den Kanal *Frontline Operations*.

Dann setzen wir die Einstellung *Retrieve messages from*. Es gibt drei Modi zur Auswahl:
1. Alle Nachrichten abrufen: Nachrichten der obersten Ebene und Antworten.
2. Nachrichten der obersten Ebene abrufen.
3. Die Antworten auf eine bestimmte Nachricht der obersten Ebene abrufen.

Für unser Beispiel wählen wir die erste Option. So sehen die Werker alle Nachrichten im Kanal, einschließlich der Antworten.

![Einstellungen der Teams-Datenquelle im Peakboard Designer](/assets/2025-07-15/010.png)

## Die Dataflows bauen

Als Nächstes bauen wir einige Dataflows, um die Ausgabe der Datenquelle zu verarbeiten.

### Die Ausgabe der Datenquelle bereinigen

Zuerst bauen wir einen Dataflow, der die Rohdaten der Datenquelle bereinigt:
1. Das Datum formatieren.
1. Alle Zeilen mit leeren Nachrichten herausfiltern.
1. Eine neue Spalte anlegen, mit der wir die Nachrichten später in einer Styled List anzeigen.

![Dataflow, der die Ausgabe der Teams-Datenquelle bereinigt](/assets/2025-07-15/020.png)

### Nachrichten der obersten Ebene abrufen

Wir wollen auch nur die Nachrichten der obersten Ebene anzeigen können. Dafür legen wir einen weiteren Dataflow an. Dieser Dataflow filtert alle Antworten heraus, indem er jede Nachricht entfernt, die ein übergeordnetes Element hat.

![Dataflow, der nur die Nachrichten der obersten Ebene liefert](/assets/2025-07-15/030.png)

### Antworten auf eine Nachricht abrufen

Außerdem wollen wir die Antworten auf eine Nachricht anzeigen können. Dafür legen wir eine Variable namens `ActiveChannelMessageID` an. Sobald der Benutzer auf den Button klickt, um die Antworten auf eine Nachricht der obersten Ebene anzusehen, wird diese Variable mit der ID der Nachricht gefüllt. Unser Dataflow sucht dann mit einem Filter die Nachrichten, deren Wert in `Parent` dieser Nachrichten-ID entspricht.

![Dataflow, der die Antworten auf die aktive Nachricht filtert](/assets/2025-07-15/040.png)

## Die Oberfläche bauen

Jetzt bauen wir die Oberfläche.

### Nachrichten der obersten Ebene anzeigen
Für die Nachrichten der obersten Ebene verwenden wir eine Styled List. Wir binden sie an den Dataflow mit den Nachrichten der obersten Ebene.

![Styled List mit den Nachrichten der obersten Ebene](/assets/2025-07-15/050.png)

### Der Button für die Antworten
Als Nächstes erstellen wir ein Building-Blocks-Skript für den Button *view replies*. So funktioniert es:
1. Die Variable `ActiveChannelMessageID` wird auf die ID der Nachricht gesetzt, deren Antworten der Benutzer sehen möchte.
1. Der Dataflow für die Antworten wird neu geladen. So aktualisiert der Dataflow seine Ausgabe für die neue `ActiveChannelMessageID`.

### Antworten anzeigen
Für die Antworten verwenden wir eine zweite Styled List. Sie macht sich automatisch sichtbar, sobald die Variable `ActiveChannelMessageID` gesetzt ist. Das erledigt eine bedingte Formatierung. Weitere Details stecken in der [PBMX](/assets/2025-07-15/TeamsDemo.pbmx) zu diesem Beispiel.

![Zweite Styled List mit den Antworten auf eine Nachricht](/assets/2025-07-15/055.png)

### Nachricht senden
Sobald der Benutzer auf den Button *New post* klickt, wird eine Gruppe von Controls sichtbar. Sie funktionieren wie ein Pop-up-Fenster. Über diese Controls sendet der Benutzer seine Nachricht.

![Controls zum Verfassen einer neuen Nachricht](/assets/2025-07-15/060.png)

Um die neue Nachricht an Teams weiterzuleiten, verwenden wir einen Building Block, den die Datenquelle bereitstellt (zu finden unter *Controls > Teams*). Der Benutzer kann eine Nachricht der obersten Ebene senden (wie im folgenden Screenshot) oder eine Antwort. Für eine Antwort muss die ID der Kanalnachricht angegeben werden.

![Building Block, der eine Nachricht an Teams sendet](/assets/2025-07-15/065.png)

## Ergebnis

Das folgende Video zeigt das fertige Ergebnis in Aktion. Der Benutzer klickt auf den Antworten-Button, und der Thread öffnet sich auf der rechten Seite des Bildschirms. Danach sendet der Benutzer eine Antwort, die die Anwendung an Teams weiterleitet.

![Die fertige Teams-Chat-Anwendung in Aktion](/assets/2025-07-15/result.gif)

