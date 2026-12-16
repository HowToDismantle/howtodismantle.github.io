---
title: "E-Mail-Nutzungsstatistiken mit der MS Graph API in Peakboard anzeigen"
seo_title: "E-Mail-Statistiken mit der MS Graph API in Peakboard"
description: "Nutzungsberichte der Graph API zeigen, wie ein Microsoft-365-Tenant Outlook nutzt. Wir lesen die E-Mail-Aktivität von 30 Tagen und zeigen sie im Diagramm."
date: 2023-07-02 12:00:00 +0200
en_url: /microsoft-365/graph-api/email-usage-reports/
tags: msgraph
image: /assets/2023-07-02/title.png
redirect_from:
  - /de/MS-Graph-API-Statistiken-zur-E-Mail-Nutzung-im-Unternehmen-mit-Reports-anzeigen.html
permalink: /de/microsoft-365/graph-api/e-mail-statistiken/
---
Die Microsoft Graph API bietet Nutzungsberichte, die Administratoren Einblick in ihren Microsoft-365-Tenant geben, zum Beispiel `getEmailActivityCounts`, der die Zahl der gesendeten, empfangenen und gelesenen E-Mails pro Tag für die ganze Organisation liefert. In diesem Artikel rufen wir diesen Bericht für die letzten 30 Tage aus Peakboard ab, bereiten die Daten auf und zeigen sie in einem Diagramm.

Die Graph API bietet jede Menge Monitoring-Reports, die Systemadministratoren Einblicke in ihren Office-365-Tenant geben. Die offizielle Dokumentation dazu findet sich [hier](https://learn.microsoft.com/en-us/graph/api/resources/report?view=graph-rest-1.0). Im heutigen Artikel sehen wir uns einen Report an, der die aggregierte Outlook-Aktivität pro Tag für eine gesamte Organisation auflistet. [Hier](https://learn.microsoft.com/en-us/graph/api/reportroot-getemailactivityusercounts?view=graph-rest-1.0) ist die zugehörige Dokumentation.

Die Grundlagen zur Verwendung der MS Graph API in Peakboard erklärt dieser Artikel: [MS Graph API - Grundlagen und erste Schritte](/de/microsoft-365/graph-api/grundlagen/)

## Die Datenquelle konfigurieren

Die richtige URL für den Report lautet:

{% highlight url %}
https://graph.microsoft.com/beta/reports/microsoft.graph.getEmailActivityCounts(period='D30')
{% endhighlight %}

Mit dem zusätzlichen Parameter `period='D30'` geben wir an, dass wir nur die Daten der letzten 30 Tage haben wollen. Als Datenquelle verwenden wir eine _App-only_-Liste der Graph-Extension, die keine Benutzerdelegation erfordert. Je nachdem, wie die im AD registrierte App konfiguriert ist, muss dort die Berechtigung `Reports.Read.All` erteilt sein.

![Peakboard-MS-Graph-App-Only-Liste mit Custom Call auf den Report getEmailActivityCounts und Vorschau von Send, Receive, Read](/assets/2023-07-02/010.png)

## Die Daten vorbereiten

Alle Daten kommen als String-Datentypen an, deshalb lassen sie sich später nur schwer in einem Diagramm verwenden. Wir fügen unterhalb der Datenquelle einen Dataflow hinzu, um die Spalten für die spätere Verwendung anzupassen.

![Peakboard-Designer-Explorer mit der benutzerdefinierten Liste EmailUsageReport und dem Dataflow AdjustEmailUsage darunter](/assets/2023-07-02/020.png)

Wir wandeln die beiden Spalten `Send` und `Receive` in Zahlen um.

![Peakboard-Dataflow AdjustEmailUsage mit Schritt Change column data type, der die Spalten Send und Receive in Number umwandelt](/assets/2023-07-02/030.png)

Außerdem entfernen wir alle überflüssigen Spalten bis auf das Datum und die beiden Zahlen, die uns interessieren. Das war's.

![Peakboard-Dataflow nach mehreren Remove-columns-Schritten, in der Vorschau bleiben nur Send, Receive und Report_Date übrig](/assets/2023-07-02/040.png)

## Das Diagramm bauen

Ein Linien- und Flächendiagramm eignet sich gut, um die Daten darzustellen. In diesem Fall verwenden wir zwei Datenreihen: eine für die empfangenen und eine für die gesendeten E-Mails. Die x-Achse ist jeweils das Datum. Die Konfiguration ist unkompliziert, da wir die Daten bereits gut vorbereitet haben.

![Peakboard-Dialog Edit chart series mit Flächen- und Linienserie, Quelle AdjustEmailUsage, X-Achse Report_Date, Y-Achse Send](/assets/2023-07-02/050.png)

Werfen wir einen Blick auf das Endergebnis:

![Peakboard-Dashboard Email Usage mit türkiser Fläche für gesendete und gelber Linie für empfangene E-Mails über 30 Tage](/assets/2023-07-02/title.png)

* Download [GraphEmailUsageReport.pbmx](/assets/2023-07-02/GraphEmailUsageReport.pbmx)
