---
title: "Office-365-Gruppenkalender mit der MS Graph API auslesen"
description: "Office-365-Gruppenkalender in Peakboard: Wir lesen die Termine eines geteilten Gruppenkalenders über die MS Graph API und grenzen sie mit $filter ein."
date: 2023-08-12 03:00:00 +0200
en_url: /microsoft-365/calendars/group-calendars/
tags: msgraph api office365
image: /assets/2023-08-12/title.png
read_more_links:
  - name: Dokumentation der MS Graph API zum Auflisten der Termine eines Kalenders (Englisch)
    url: https://learn.microsoft.com/en-us/graph/api/calendar-list-events?view=graph-rest-1.0&tabs=http
  - name: Dokumentation der MS Graph API zu Abfrageparametern für angepasste Antworten (Englisch)
    url: https://learn.microsoft.com/en-us/graph/query-parameters?tabs=http
  - name: MS Graph API - Grundlagen und erste Schritte
    url: /de/microsoft-365/graph-api/grundlagen/
redirect_from:
  - /de/MS-Graph-API-O365-Gruppenkalender-zerlegt.html
permalink: /de/microsoft-365/kalender/gruppenkalender/
---
Ein Microsoft-365-Gruppenkalender ist ein Kalender, den ein ganzes Team oder Unternehmen teilt, und Peakboard liest seine Termine über den Graph-Endpunkt `/groups/{group-id}/calendar/events`. In diesem Artikel ermitteln wir die Gruppen-ID, laden mit dem Parameter `$filter` nur kommende Termine und bauen daraus ein Dashboard. Heute ist die [Office-365-Kalender-Datenquelle](/de/microsoft-365/kalender/office-365-kalender/) der einfachere Weg.

Dieser Artikel behandelt einen häufigen Anwendungsfall bei der Verwendung der MS Graph API mit Peakboard: den Zugriff auf Kalendertermine und deren Verarbeitung. Außerdem sehen wir, wie sich der Parameter `$filter` in der Graph API verwenden lässt.

Die Grundlagen zur Verwendung der MS Graph API in Peakboard erklärt dieser Artikel: [MS Graph API - Grundlagen und erste Schritte](/de/microsoft-365/graph-api/grundlagen/)

Office 365 bringt viele Kalender mit (also verschiedene Arten persönlicher und gegebenenfalls geteilter Kalender). Dieser Artikel behandelt Gruppenkalender, die typischerweise vom ganzen Unternehmen oder zumindest von einem Team gemeinsam genutzt werden.

Ein Gruppenkalender wird typischerweise *nicht* verwendet, um die Termine von Ressourcen wie einem Besprechungsraum abzubilden. Dieses Artefakt heißt "Raum" und wird anders abgefragt. Wie sich Raumkalender mit Peakboard abrufen lassen, zeigt [dieser Artikel](/de/microsoft-365/kalender/raumkalender/).

## Die API-Aufrufe

Unser Ziel ist ein MS-Graph-API-Aufruf, der die Termine des Gruppenkalenders liefert. Dafür brauchen wir aber zuerst die ID der Gruppe.

Diese Gruppen-ID ermitteln wir über die API. Dieser Endpunkt listet alle verfügbaren Gruppen im Tenant auf:

{% highlight url %}
https://graph.microsoft.com/v1.0/groups
{% endhighlight %}

Da dieser Aufruf nicht wiederholt werden muss, setzen wir ihn einfach im Graph Explorer ab und kopieren die ID.

![Graph-Explorer-GET-Aufruf auf den Endpunkt groups mit markierter ID des Gruppenkalenders, kopiert für Peakboard](/assets/2023-08-12/010.png)

Mit der ID bilden wir nun den zweiten Aufruf, der uns die Kalendertermine liefert:

{% highlight url %}
https://graph.microsoft.com/v1.0/groups/dbacbdb8-8252-4f3f-98b6-d5ab1c972bd1/calendar/events
{% endhighlight %}

Diese Events-API bietet zusätzliche Filter (Links zur entsprechenden Dokumentation stehen im Abschnitt "Read more" am Ende dieser Seite). Wir fügen einen Filter hinzu, damit wir nur Termine nach dem heutigen Tag erhalten. Termine von vor fünf Jahren wollen wir schließlich nicht sehen.

{% highlight url %}
https://graph.microsoft.com/v1.0/groups/dbacbdb8-8252-4f3f-98b6-d5ab1c972bd1/calendar/events?$filter=start/DateTime gt '2023-06-01T00:00:00Z'
{% endhighlight %}

## Das Dashboard bauen

Jetzt bauen wir unser Dashboard im Peakboard Designer.

### Die Datenquelle hinzufügen

Im ersten Schritt fügen wir unsere Datenquelle hinzu. Wir legen eine neue Datenquelle vom Typ "Microsoft Graph UserAuth List" an.

"Permissions" setzen wir auf `user.read offline_access Calendars.Read Group.Read.All`.

Dann setzen wir "Custom Call" auf den API-Aufruf, den wir vorhin gebaut haben.

 ![Peakboard Designer fügt eine Microsoft-Graph-UserAuth-Liste mit Calendars.Read, Group.Read.All und Custom Call hinzu](/assets/2023-08-12/020.png)

### Den Dataflow hinzufügen

Als Nächstes fügen wir unserer Datenquelle einen Dataflow hinzu. Dieser Dataflow bereinigt, formatiert und sortiert die Daten. So erscheinen die Daten genau so, wie wir sie haben wollen, wenn wir sie in einer Tabelle visualisieren.

Zuerst legen wir einen neuen Dataflow für unsere Datenquelle an.

![Peakboard-Kontextmenü der Datenquelle mit Process data with a dataflow, das den neuen Dataflow ExtendedEvents öffnet](/assets/2023-08-12/030.png)

Dann fügen wir einen Schritt "Remove columns" hinzu, um alle Spalten zu entfernen, die wir nicht brauchen. In diesem Fall behalten wir nur den Betreff, die Startzeit und die Endzeit.

![Peakboard-Dialog Remove columns im Dataflow ExtendedEvents, behalten werden root_subject sowie Start- und Endzeit](/assets/2023-08-12/040.png)

Als Nächstes fügen wir einen Schritt hinzu, der die Spalte `root_start_dateTime` dupliziert. Die neue Spalte nennen wir `SortDate`.

Später formatieren wir diese Spalte und sortieren die Daten damit chronologisch. Warum sortieren wir nicht einfach nach der vorhandenen Spalte mit dem Startdatum? Weil der Zeitanteil des Zeitstempels die automatische Sortierung durcheinanderbringt.

Wir fügen also einen Schritt "Add column" hinzu und setzen folgende Codezeile ein:

{% highlight c %}
return item.root_start_dateTime
{% endhighlight %}

![Peakboard-Editor Add column im Script Mode erzeugt die String-Spalte SortDate mit return item.root_start_dateTime](/assets/2023-08-12/050.png)

Jetzt ändern wir das Format der Spalte `SortDate` in `yyyy-MM-dd`. Damit können wir die Daten später nach dieser Spalte sortieren.

Dazu fügen wir einen Schritt "Set date/time format (as string)" hinzu. Als zu ändernde Spalte wählen wir `SortDate`. Dann klicken wir auf die drei Punkte, um ein eigenes Format festzulegen.

![Peakboard-Schritt Set date/time format mit String-Spalte SortDate, Format Custom Format und markiertem Drei-Punkte-Button](/assets/2023-08-12/060.png)

Das Ausgabeformat setzen wir auf `yyyy-MM-dd`. Das Eingabeformat wird automatisch erkannt, darum müssen wir uns also nicht kümmern.

![Peakboard-Dialog Custom format unter Date/Time mit Ausgabeformat yyyy-MM-dd, Beispiel 2023-08-03 und Auto-Erkennung](/assets/2023-08-12/070.png)

Zum Schluss fügen wir einen Schritt "Sort" hinzu und wählen `SortDate`. Damit werden unsere Daten aufsteigend chronologisch sortiert.

![Peakboard-Dialog Sort Columns im Dataflow mit markierter Spalte SortDate für die aufsteigende chronologische Sortierung](/assets/2023-08-12/080.png)

### Die Tabelle hinzufügen

Jetzt fügen wir ein Tabellen-Control hinzu, um unsere Daten zu visualisieren.

Wir fügen ein neues Tabellen-Control in unseren Arbeitsbereich ein. Als Datenquelle verwenden wir unseren Dataflow von vorhin.

![Peakboard-Dialog Connect control with data source einer Tabelle, als Datenquelle wird der Dataflow ExtendedEvents gewählt](/assets/2023-08-12/090.png)

Zum Schluss formatieren wir die Tabelle noch etwas.

![Peakboard-Tabelleneigenschaften mit Größe 1400 mal 780, Rahmen- und Kopfzeilenfarbe #FF283593, Schrift header3, Max Rows 40](/assets/2023-08-12/100.png)

So sieht das fertige Ergebnis aus:

![Peakboard-Dashboard Group Calendar mit dunkelblauer Tabelle der kommenden Gruppentermine und Spalten Subject, Start und End](/assets/2023-08-12/110.png)
