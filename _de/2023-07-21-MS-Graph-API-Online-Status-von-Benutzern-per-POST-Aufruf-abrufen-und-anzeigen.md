---
title: "Online-Status von Nutzern mit der MS Graph API anzeigen"
description: "Wer ist gerade online? Wir kombinieren zwei Aufrufe der Graph API, die Benutzerliste und einen POST auf getPresencesByUserId, und zeigen den Status an."
date: 2023-07-21 03:00:00 +0200
en_url: /microsoft-365/graph-api/user-presence/
tags: msgraph api office365
image: /assets/2023-07-21/title.png
read_more_links:
  - name: Dokumentation der MS Graph API zum Abrufen der Anwesenheitsinformationen mehrerer Benutzer (Englisch)
    url: https://learn.microsoft.com/en-us/graph/api/cloudcommunications-getpresencesbyuserid?view=graph-rest-1.0&tabs=http
  - name: MS Graph API - Grundlagen und erste Schritte
    url: /de/microsoft-365/graph-api/grundlagen/
downloads:
  - name: GraphUsers.pbmx
    url: /assets/2023-07-21/GraphUsers.pbmx
redirect_from:
  - /de/MS-Graph-API-Online-Status-von-Benutzern-per-POST-Aufruf-abrufen-und-anzeigen.html
permalink: /de/microsoft-365/graph-api/online-status/
---
Um zu zeigen, wer in einem Microsoft-365-Tenant gerade online ist, liest eine Peakboard-Anwendung zuerst alle Benutzer über den Graph-Endpunkt `/users` und schickt ihre IDs dann per POST an `/communications/getPresencesByUserId`, der für jeden Benutzer die Verfügbarkeit liefert. In diesem Artikel bauen wir beide Aufrufe und zeigen, wie zwei voneinander abhängige API-Aufrufe in Peakboard zusammenspielen.

Dieser Artikel behandelt einen schönen Anwendungsfall für MS Graph: alle Benutzer eines Tenants auflisten, die gerade aktiv oder online sind. Gleichzeitig ist er ein gutes Beispiel dafür, wie sich zwei verschiedene API-Aufrufe kombinieren lassen, die voneinander abhängen.

Die Grundlagen zur Verwendung der MS Graph API in Peakboard erklärt dieser Artikel: [MS Graph API - Grundlagen und erste Schritte](/de/microsoft-365/graph-api/grundlagen/)

## Die Aufrufe

Für diesen Anwendungsfall brauchen wir zwei verschiedene API-Aufrufe.

Der erste listet alle Benutzer eines Tenants auf, egal ob es Menschen sind oder nicht und egal ob sie online oder offline sind. Jeder Benutzer hat eine ID, genauer gesagt eine GUID. Diese IDs brauchen wir im zweiten Aufruf.

{% highlight url %}
https://graph.microsoft.com/v1.0/users
{% endhighlight %}

Der zweite Aufruf fragt den Status eines Benutzers ab.

{% highlight url %}
https://graph.microsoft.com/v1.0/communications/getPresencesByUserId
{% endhighlight %}

Es ist nicht nötig, für jeden Benutzer einen eigenen Aufruf abzusetzen. Stattdessen senden wir einfach eine Liste von Benutzer-IDs im Request Body. Mehr dazu steht in der [Spezifikation](https://learn.microsoft.com/en-us/graph/api/cloudcommunications-getpresencesbyuserid?view=graph-rest-1.0&tabs=http) dieses Aufrufs. Hier ein Beispiel, wie der JSON-String bei der Abfrage mehrerer Benutzer aussieht:

{% highlight json %}
{
	"ids": ["fa8bf3dc-eca7-46b7-bad1-db199b62afc3", "66825e03-7ef5-42da-9069-724602c31f6b"]
}
{% endhighlight %}


## Die Umsetzung

Als erste Datenquelle bauen wir die Abfrage der Benutzerliste. Für diesen Aufruf müssen wir keine URL angeben, da die Benutzerliste eine eingebaute Funktion der Graph-Extension ist.

![Peakboard-App-Only-Liste ApplicationUserList mit Request Data Users und aktivem Trigger reload flows with data change](/assets/2023-07-21/010.png)

Die zweite Datenquelle ist ein Aufruf mit einer eigenen URL (die URL steht im vorigen Abschnitt). Der Trick dabei: Im Request Body verwenden wir einen Platzhalter, der auf Variablen namens IDs verweist. Diese enthalten alle Benutzer-IDs in der Form `FirstUserID`, `SecondUserID` usw.

![Peakboard-Liste GetMultiUserStatus mit Presence.Read.All, Custom Call auf getPresencesByUserId und Variable IDs im Body](/assets/2023-07-21/020.png)

Wie füllen wir diese Variablen nun mit den Benutzer-IDs? Dafür nutzen wir das `Refereshed`-Skript der ersten Datenquelle. Im Screenshot ist zu sehen, dass eine Schleife über die Benutzerliste läuft. Jede ID wird in Apostrophe eingeschlossen. Außer bei der letzten ID wird ein Komma angehängt, damit der gesamte String gültiges JSON ergibt.

![Peakboard-Refreshed-Skript im Block Mode durchläuft ApplicationUserList und baut eine kommagetrennte root_id-Liste in IDs](/assets/2023-07-21/030.png)

Zum Schluss müssen wir sicherstellen, dass die zweite Datenquelle erst ausgeführt wird, nachdem *sowohl* die erste Datenquelle *als auch* das `Refereshed`-Skript erfolgreich ausgeführt wurden. Dafür brauchen wir einen Reload Flow, der die Ausführungsreihenfolge festlegt. Idealerweise wird dieser Reload Flow in der zweiten Datenquelle gepflegt, wie im Screenshot gezeigt.

![Peakboard-Reload-Flow MyReloadFlow lädt erst ApplicationUserList, dann GetMultiUserStatus, mit Reload State On Reload Flow](/assets/2023-07-21/040.png)

Der letzte Zauber passiert in einem Dataflow, der an die zweite Datenquelle angehängt wird. Zuerst verknüpfen wir beide Datenquellen über die ID.

![Peakboard-Dataflow NameAndStatusJoin mit InnerJoin auf ApplicationUserList über die Spalte root_id beider Datenquellen](/assets/2023-07-21/050.png)

Dann entfernen wir alle überflüssigen Spalten und behalten nur den Online-Status, die E-Mail-Adresse und natürlich den Namen des Benutzers.

![Peakboard-Dialog Remove columns, nicht angehakt sind root_id, root_availability, root_activity, root_displayName, root_mail](/assets/2023-07-21/060.png)

Im letzten Schritt filtern wir auf alle Benutzer, die weder offline noch unbekannt sind. Das war's!

![Peakboard-Dataflow-Schritt Filter im Script Mode schließt Benutzer mit root_availability Offline oder PresenceUnknown aus](/assets/2023-07-21/070.png)

Hier das Endergebnis:

![Peakboard-Dashboard People Availability mit Tabelle aus Name, Availability und Activity für Benutzer mit Away und Available](/assets/2023-07-21/080.png)
