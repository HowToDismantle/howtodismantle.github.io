---
title: "Kontaktformular mit der HubSpot API in Peakboard bauen"
description: "Ein Selbstbedienungsterminal, das Kontakte direkt an HubSpot schickt: Wir bauen ein Formular in Peakboard und legen den Kontakt per REST-Aufruf in HubSpot an."
date: 2024-01-12 12:00:00 +0200
en_url: /data-integration/rest-api/hubspot-api/
tags: api
image: /assets/2024-01-12/title.png
read_more_links:
  - name: Dokumentation der HubSpot API (Englisch)
    url: https://developers.hubspot.com/docs/api/crm/contacts
downloads:
  - name: HubspotContactGenerator.pbmx
    url: /assets/2024-01-12/HubspotContactGenerator.pbmx
redirect_from:
  - /de/HubSpot-API-zerlegt-Interaktives-Formular-zur-direkten-Uebermittlung-von-Kontaktdaten-an-HubSpot-per-REST-API.html
permalink: /de/datenintegration/rest-api/hubspot-api/
---
Eine Peakboard-Anwendung kann über die REST-API von HubSpot direkt Kontakte anlegen und macht so aus einem Touchscreen ein Selbstbedienungsformular für Messen, Läden oder Gewinnspiele. In diesem Artikel bauen wir ein solches Formular für einen Eisstand, setzen das JSON für den Kontakt zusammen und schicken es per REST-Aufruf an HubSpot. Weitere APIs liegen in unserem Ordner [REST API](/de/datenintegration/rest-api/).

In den letzten Jahren hat sich HubSpot zu einem der führenden Tools für Marketing-Automatisierung und Vertrieb entwickelt. Ein typischer Anwendungsfall ist es, alle möglichen Kontakte in HubSpot zu sammeln, die das Unternehmen auf den unterschiedlichsten Wegen gewinnt.

Dieser Artikel zeigt, wie sich ein Self-Service-Formular bauen lässt, das Kontaktdaten an HubSpot übermittelt.

Nehmen wir an, ein Eishersteller stellt dieses Self-Service-Terminal neben einen Eisstand, um seine Kunden nach ihrer Lieblingssorte zu fragen. Die Kunden können außerdem an einer Verlosung teilnehmen und Preise gewinnen.

Natürlich möchte das Unternehmen diese Daten so schnell wie möglich in HubSpot haben, um sich bei den Kunden zu melden und ihnen einen Newsletter und weiteres Vertriebsmaterial zu schicken. Das Beispiel in diesem Artikel zeigt, wie wir einen JSON-String aufbauen und an eine echte API übermitteln.

## Die HubSpot API

Die HubSpot API ist nicht besonders kompliziert und basiert auf typischen REST-Webservices. Wir verwenden den Endpunkt `https://api.hubapi.com/crm/v3/objects/contacts`. Zum besseren Verständnis der API lohnt sich ein Blick in den [HubSpot API Dev Guide](https://developers.hubspot.com/docs/api/crm/contacts).

Da wir in HubSpot einen Kontakt anlegen wollen, müssen wir einen JSON-String im Body des HTTP-Aufrufs übermitteln. Hier ein sehr einfaches Beispiel dafür, wie das JSON aussehen muss, damit der HubSpot-Server es versteht. Wir übergeben den Namen, die E-Mail-Adresse und ein benutzerdefiniertes HubSpot-Feld namens `favourite_ice_cream`, das die im Formular gewählte Sorte enthält.

{% highlight json %}
{
  "properties": {
    "email": "uli1990@gmail.com",
    "firstname": "Ulrike",
    "favourite_ice_cream": "Vanilla"
  }
}
{% endhighlight %}

Zur Authentifizierung müssen wir ein API-Token mitschicken. Um ein Token zu bekommen, öffnen wir die Einstellungen unseres HubSpot-Accounts und legen eine Private App an. Das Token heben wir für später auf, wenn Peakboard den Aufruf auslöst.

![HubSpot-Einstellungen Private Apps mit der privaten App DismantleApp und dem Popup Access token für den Peakboard-REST-Aufruf](/assets/2024-01-12/010.png)

## Den Anwendungsbildschirm bauen

Jetzt bauen wir die Anwendung in Peakboard.

Der Benutzer soll seine Sorte aus einer Combobox auswählen können. Damit die Combobox die passenden Werte enthält, legen wir eine Variablenliste mit allen verfügbaren Sorten an. Es ist eine einfache Liste mit nur einer Spalte.

![Peakboard-Variablenliste Icecreamflavors mit der String-Spalte Flavor und den Werten Vanilla, Chocolate und Strawberry](/assets/2024-01-12/020.png)

Der Bildschirm ist einfach gehalten. Wir wählen ein schönes Hintergrundbild, fügen den Text hinzu und platzieren die interaktiven Elemente auf dem Bildschirm. Um die Combobox mit Werten zu füllen, verbinden wir sie mit der Variablenliste. Außerdem geben wir allen drei Eingabe-Controls einen sinnvollen Namen, damit wir sie aus unserem Code heraus ansprechen können.

![Peakboard-Designer-Eisformular mit Textfeldern für E-Mail und Name und Dropdown-Liste cmdFlavor aus Icecreamflavors](/assets/2024-01-12/030.png)

## Den REST-Aufruf bauen

Sehen wir uns nun den Code hinter dem Submit-Button an. Folgendes passiert:

1. Der JSON-String wird in einer Variablen gespeichert, die drei Platzhalter enthält. Alle beginnen mit einem `@`-Zeichen, damit sie leichter zu erkennen sind.
2. Die Platzhalter werden durch die tatsächlichen Werte aus den drei Eingabe-Controls auf dem Bildschirm ersetzt.
3. Das ist der eigentliche HTTP-Aufruf. Laut Dokumentation ist es ein POST-Aufruf. Damit er funktioniert, müssen wir zwei Header hinzufügen.
    * Der erste Header ist `Authorization`. Hier übergeben wir den Wert `Bearer <mytoken>`.
    * Der zweite Header ist `Content-Type`. Er muss auf `application/json` gesetzt werden, sonst weiß HubSpot nichts mit dem String im HTTP-Body anzufangen.

Wäre das hier nicht nur ein Beispiel, würden wir die Antwort auf Fehler prüfen. Der Einfachheit halber schreiben wir die Antwort stattdessen nur ins Log.

![Peakboard-Building-Blocks-Skript ersetzt Platzhalter im JSON und sendet einen POST-Request mit Bearer-Token an HubSpot](/assets/2024-01-12/040.png)

## Das Ergebnis

So sieht das Board in voller Aktion aus.

![Peakboard-Eisformular für das Gewinnspiel mit E-Mail, Name, Lieblingssorte Strawberry und dem Button Submit my Details](/assets/2024-01-12/050.png)

Werfen wir einen Blick ins Log. Dort sehen wir das dynamisch aufgebaute JSON und die Antwort des HubSpot-API-Servers.

![Peakboard-Log mit dem dynamisch erzeugten Kontakt-JSON und der Antwort der HubSpot-API mit den Daten des neuen Kontakts](/assets/2024-01-12/060.png)

Und hier ist das Ergebnis in HubSpot.

![HubSpot-Kontaktliste mit dem von Peakboard angelegten neuen Kontakt und Strawberry in der eigenen Spalte Favourite Ice Cream](/assets/2024-01-12/070.png)
