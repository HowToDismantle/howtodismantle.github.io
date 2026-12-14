---
title: "SharePoint-Listen mit der Graph-Extension lesen und schreiben"
seo_title: "SharePoint-Listen mit der Graph-Extension lesen und ändern"
description: "SharePoint-Listen mit Multi-Faktor-Authentifizierung: Wir lesen und schreiben Listeneinträge aus Peakboard mit der MS-Graph-Extension, auch numerische Spalten."
date: 2024-01-20 12:00:00 +0200
en_url: /microsoft-365/sharepoint/lists-graph-extension/
tags: msgraph office365
image: /assets/2024-01-20/title.png
read_more_links:
  - name: MS Graph API - Grundlagen und erste Schritte
    url: /de/microsoft-365/graph-api/grundlagen/
  - name: Dokumentation der MS Graph API zu findRooms (Englisch)
    url: https://learn.microsoft.com/en-us/graph/api/user-findrooms
  - name: Dokumentation der MS Graph API zu list events (Englisch)
    url: https://learn.microsoft.com/en-us/graph/api/user-list-events
  - name: MS Graph Explorer (Englisch)
    url: https://developer.microsoft.com/en-us/graph/graph-explorer
downloads:
  - name: SharePointListWithGraphAPI.pbmx
    url: /assets/2024-01-20/SharePointListWithGraphAPI.pbmx
redirect_from:
  - /de/SharePoint-Listen-mit-der-Graph-Extension-lesen-und-schreiben.html
permalink: /de/microsoft-365/sharepoint/listen-graph-extension/
---
Um SharePoint-Listen in einem Tenant mit Multi-Faktor-Authentifizierung aus Peakboard zu lesen und zu schreiben, ruft die MS-Graph-Extension die Listen-Endpunkte der Graph API mit einem delegierten Benutzer auf. In diesem Artikel lesen wir die Einträge einer Beispielliste und legen Einträge an und ändern sie, auch numerische Spalten, die die API anders behandelt als Text. Heute deckt die [Office-365-SharePoint-Datenquelle](/de/microsoft-365/sharepoint/listen-office-365-datenquelle/) das meiste davon ab.

In diesem Artikel sehen wir uns an, wie sich eine SharePoint-Liste in einer Office-365-Umgebung lesen und schreiben lässt. Voraussetzung ist ein Grundverständnis der [MS-Graph-API-Extension](/de/microsoft-365/graph-api/grundlagen/).

Peakboard bietet einen nativen Zugriff auf SharePoint-Listen.
Die eingebaute Datenquelle unterstützt allerdings keine Multi-Faktor-Authentifizierung.
Wird keine Multi-Faktor-Authentifizierung benötigt und sollen die Daten nur gelesen werden, reicht die eingebaute Datenquelle völlig aus.

Ist Multi-Faktor-Authentifizierung dagegen Pflicht, zeigt dieser Artikel, wie sich das Problem mit der MS Graph API lösen lässt.

Wir verwenden eine Beispielliste wie die im Screenshot. Neben den Textspalten gibt es eine numerische Spalte für Mengen. Diese wird etwas anders behandelt als Strings.

![Beispielliste in SharePoint mit Textspalten und einer Mengenspalte](/assets/2024-01-20/005.png)

## Die SharePoint-IDs ermitteln

Bevor wir die MS Graph API für SharePoint-Listen in Peakboard nutzen können,
brauchen wir die SharePoint Site ID und die SharePoint List ID.
Der folgende API-Aufruf liefert eine Liste aller Sites der SharePoint-Instanz. [Hier](https://learn.microsoft.com/en-us/graph/api/site-list?view=graph-rest-1.0&tabs=http) ist die Dokumentation dazu.

{% highlight url %}
https://graph.microsoft.com/v1.0/sites?Search=*
{% endhighlight %}

Führen wir den Aufruf im Graph Explorer aus, finden wir die ID in der Antwort.

![Site ID in der Antwort im Graph Explorer](/assets/2024-01-20/010.png)

Mit dem folgenden Aufruf erhalten wir alle verfügbaren Listen der Site. Wir müssen nur die Site ID einsetzen. [Hier]( https://learn.microsoft.com/en-us/graph/api/list-list?view=graph-rest-1.0&tabs=http) ist die Dokumentation dazu.

{% highlight url %}
https://graph.microsoft.com/v1.0/sites/{site-id}/lists
{% endhighlight %}

Der folgende Screenshot zeigt, wo die List ID in der Antwort des Aufrufs steht.

![List ID in der Antwort des Aufrufs](/assets/2024-01-20/020.png)

## Die Datenquelle einrichten

Im Peakboard Designer müssen wir verstehen, wie die API die Einträge der Liste liefert. Die Dokumentation dazu findet sich [hier](https://learn.microsoft.com/en-us/graph/api/listitem-list?view=graph-rest-1.0&tabs=http). Der Aufruf sieht so aus:

{% highlight url %}
https://graph.microsoft.com/v1.0/sites/{site-id}/lists/{list-id}/items?expand=fields(select=Column1,Column2)
{% endhighlight %}

Mit der ermittelten Site ID und List ID sowie den Spalten `MaterialNo`, `Description`, `Color` und `QuantityOnStock` lautet der tatsächliche Aufruf:

{% highlight url %}
https://graph.microsoft.com/v1.0/sites/xxx.sharepoint.com,0ca4593b-ac3b-45d3-88aa-xx75a54b93,96c52b38-7eb7-4f20-923c-2e8fe2cb3595
    /lists/276aadc7-77ee-48xxxx-2fd264778fde/
    items?expand=fields(select=MaterialNo,Description,Color,QuantityOnStock)
{% endhighlight %}

So sieht das Ganze im Peakboard Designer mit der UserAuthCustomList aus. Wichtig: Vor der Authentifizierung muss die Berechtigung `Sites.Read.All` gesetzt werden.

Die gesuchten Spalten stehen alle ganz rechts in der Spaltenliste. Die ersten 10 bis 12 Spalten enthalten nur Verwaltungsinformationen (Erstellungsdatum, Ersteller usw.).

![UserAuthCustomList-Datenquelle im Peakboard Designer](/assets/2024-01-20/030.png)

Zum Schluss bauen wir ein schönes Tabellen-Control und binden die Datenquelle daran.

![Tabellen-Control mit den Einträgen der SharePoint-Liste](/assets/2024-01-20/040.png)

## In die Liste schreiben

Wie sich Daten zurück nach SharePoint schreiben lassen, beschreibt [diese Dokumentation](https://learn.microsoft.com/en-us/graph/api/listitem-create?view=graph-rest-1.0&tabs=http). Die API erwartet einen POST-Aufruf an diesen Endpunkt:

{% highlight url %}
https://graph.microsoft.com/v1.0/sites/{site-id}/lists/{list-id}/items
{% endhighlight %}

Im POST-Aufruf senden wir einen JSON-Body mit den Namen und Werten der Spalten der Zeile, die wir der Liste hinzufügen wollen:

{% highlight json %}
{
  "fields": {
    "MaterialNo": "0815",
    "Color": "Black",
    "QuantityOnStock": 90,
    "Description": "Lady's Shirt"
  }
}
{% endhighlight %}

Als Nächstes legen wir eine MsGraphCustomFunctionsList-Datenquelle an. Wir fügen der Liste eine neue Funktion mit der richtigen URL hinzu (Site ID und List ID werden durch die tatsächlichen Werte ersetzt) und hinterlegen unser JSON-Objekt als Body.

Die tatsächlichen Werte haben wir durch Platzhalter wie `$s_materialno$` ersetzt. Da die Mengenspalte unserer Liste numerisch ist, muss ihr Platzhalter mit `d` (für Double) beginnen: `$d_quantity$`.

![Neue Funktion in der MsGraphCustomFunctionsList-Datenquelle mit Platzhaltern im JSON-Body](/assets/2024-01-20/050.png)

Danach bauen wir ein kleines Formular mit Eingabefeldern, in die der Benutzer die Daten für die neue Zeile eintragen kann.

![Formular mit Eingabefeldern für eine neue Listenzeile](/assets/2024-01-20/060.png)

Sehen wir uns nun den Code hinter dem Button **Add...** an. Wir verwenden einen Extension-Functions-Block. Weil wir im JSON-Body Platzhalter verwendet haben, bietet der Building-Blocks-Editor automatisch die passenden Sockets für unsere dynamischen Strings aus den Textfeldern an. Nach dem Absenden laden wir die Liste neu, damit die Daten aktuell sind. Das war's.

![Building Blocks hinter dem Button Add...](/assets/2024-01-20/070.png)

Und so sieht das Ergebnis in Aktion aus:

![Die fertige Anwendung in Aktion](/assets/2024-01-20/result.gif)
