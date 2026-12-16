---
title: "Tableau in Peakboard-Anwendungen einbinden"
description: "Tableau-Dashboards in Peakboard: Wir erzeugen mit der Extension Tableau Token Generator ein Zugriffstoken und betten das Dashboard mit dem HTML-Control ein."
date: 2024-02-05 00:00:00 +0200
en_url: /data-integration/bi/tableau/
tags: tutorial bestpractice api
image: /assets/2024-02-05/title.png
read_more_links:
  - name: Embedding-Objekte und -Komponenten konfigurieren (Englisch)
    url: https://help.tableau.com/current/api/embedding_api/en-us/docs/embedding_api_configure.html
  - name: Tableau-Token-Generator-Extension (Englisch)
    url: https://templates.peakboard.com/extensions/Tableau-Token-Generator/en
  - name: Best Practice - Power BI für die Integration von Karten nutzen
    url: /de/microsoft-365/power-bi/karten/
downloads:
  - name: TableauInPeakboard.pbmx
    url: /assets/2024-02-05/TableauInPeakboard.pbmx
redirect_from:
  - /de/Gekonnt-verschmolzen-Ein-Leitfaden-fuer-die-nahtlose-Tableau-Integration-in-Peakboard-Anwendungen.html
permalink: /de/datenintegration/bi/tableau/
---
Peakboard bettet Tableau-Dashboards mit dem HTML-Control ein, weil es kein eigenes Tableau-Control gibt, und die Extension Tableau Token Generator liefert das Token, das den Zugriff auf das Tableau-Portal erlaubt. In diesem Artikel richten wir die Tableau-Seite ein, erzeugen das Token in einer Datenquelle und bauen das HTML, das das Dashboard anzeigt. Weitere BI-Werkzeuge liegen in unserem Ordner [BI und Datenbanken](/de/datenintegration/bi/).

Peakboard-Anwendungen werden häufig zusammen mit BI-Tools eingesetzt. In [diesem Artikel](/de/microsoft-365/power-bi/karten/) haben wir das Thema bereits behandelt und eine Power-BI-Karte eingebettet. Heute machen wir etwas Ähnliches, diesmal aber mit [Tableau](https://www.tableau.com/).

Anders als für Power BI gibt es für Tableau-Dashboards kein eigenes Control. Stattdessen verwenden wir das HTML-Control und füllen es mit dynamischem HTML-Code. Das Control verarbeitet diesen Code und zeigt das HTML-basierte Dashboard an.

Knifflig ist dabei die Authentifizierung. Tableau stellt ein Token bereit, mit dem eine externe App auf das Tableau-Portal und das Dashboard zugreifen kann. Um dieses Token zu erhalten, brauchen wir eine Peakboard-Extension namens *Tableau Token Generator*. In unserer Peakboard-Anwendung gehen wir so vor:
1. Ein Tableau-Token erzeugen.
2. Dynamisches HTML erzeugen.
3. Das frisch erzeugte Token in das dynamische HTML einsetzen.

## Das Tableau-Portal einrichten

Zuerst legen wir in Tableau eine Connected App an. Dazu öffnen wir die Einstellungen des Tableau-Portals und klicken auf **Connected Apps**. Dort erstellen wir eine neue Connected App, erzeugen ein Secret dafür und kopieren *Secret ID*, *Secret Value* und *Client ID*. Diese Werte brauchen wir später.

![Tableau-Einstellungen Connected Apps mit New Connected App und dem Dialog Create Connected App für DismantleApp für Peakboard](/assets/2024-02-05/010.png)

![Tableau-Connected-App DismantleApp mit Secret-ID, verdecktem Secret-Wert und Client-ID für den Peakboard-Token-Generator](/assets/2024-02-05/020.png)

## Die Datenquelle zum Erzeugen des Tokens vorbereiten

Für das Authentifizierungs-Token benötigen wir die Tableau-Token-Generator-Extension. Um sie dem Peakboard Designer hinzuzufügen, wählen wir **Data Source&nbsp;> Add Data Source&nbsp;> Manage Extension**, suchen die Extension und installieren sie.

![Peakboard-Designer-Dialog Manage extensions mit hervorgehobener Erweiterung Tableau Token Generator und ihrem Install-Button](/assets/2024-02-05/030.png)

Die Datenquelle braucht die folgenden vier Parameter:
1. Benutzername für das Tableau-Portal
2. Client ID
3. Client Secret
4. Secret Value

Sind alle Werte eingetragen, klicken wir auf den Button zum Laden der Daten und prüfen, ob das Token korrekt erzeugt wurde. Die Ausgabe der Datenquelle besteht aus einer Spalte und einer Zeile mit dem Token.

![Peakboard-Datenquelle TokenDataSource des Tableau Token Generators mit Username, ClientId, Secret, SecretValue und Token](/assets/2024-02-05/040.png)

## HTML erzeugen

Im Tableau-Portal suchen wir das Dashboard oder die Visualisierung, die wir in Peakboard verwenden möchten, und kopieren die URL.

![Tableau-Dashboard Stock Tracking im Browser mit markierter URL views/Regional/Stocks zum Einbetten in Peakboard](/assets/2024-02-05/050.png)

Sehen wir uns nun das HTML an, das wir erzeugen müssen. Im folgenden Code gibt es drei wichtige Parameter: den Server, die URL des Tableau-Dashboards und das Token.

{% highlight html %}
<script type="module" src="https://MyServer/javascripts/api/tableau.embedding.3.latest.min.js">
    </script>
<tableau-viz id="tableauViz" src="MyVisURL" width="1920" height="883" toolbar="bottom" iframe-auth token="MyToken">
  </tableau-viz>
{% endhighlight %}

Später legen wir zwei globale Variablen an: eine für den Server und eine für die URL. Natürlich könnten wir auch feste Werte ins HTML schreiben - aber das ist schlechter Stil. Mit Variablen lässt sich das Tableau-Dashboard oder die Visualisierung austauschen, ohne den eigentlichen HTML-Code anzufassen.

![Peakboard-Designer-Dialog Edit variable für die String-Variable Servername mit dem Hostnamen des Tableau-Servers als Wert](/assets/2024-02-05/055.png)

![Peakboard-Designer-Dialog Edit variable für die String-Variable URL mit der Adresse des Tableau-Dashboards Regional als Wert](/assets/2024-02-05/056.png)

Zum Schluss platzieren wir ein HTML-Control in der Mitte der Arbeitsfläche und geben ihm einen sinnvollen Namen.

![Peakboard-Designer-HTML-Element unter dem Titel My Tableau Stocks mit aktiviertem Used in scripting und dem Namen html](/assets/2024-02-05/060.png)

Die eigentliche Magie passiert im *Refreshed-Skript* der Token-Generator-Datenquelle. Wie im Screenshot zu sehen, bauen wir dort den HTML-Code zusammen und setzen die drei dynamischen Werte an den passenden Stellen ein. Nachdem alles zusammengefügt ist, weisen wir den HTML-Code der HTML-Eigenschaft des HTML-Controls zu.

![Peakboard-Refreshed-Skript von TokenDataSource setzt den HTML Code von html aus Servername, URL und der Spalte Token zusammen](/assets/2024-02-05/070.png)

Und so sieht das Ergebnis aus:

![Fertige Peakboard-Anwendung My Tableau Stocks mit eingebettetem Tableau-Dashboard Stock Tracking samt Rendite und Volumen](/assets/2024-02-05/080.png)

## Fazit und Ausblick

Nachdem das Authentifizierungsproblem mit dem Token gelöst war, waren die übrigen Schritte einfach. Das Erzeugen des HTML-Codes war geradlinig und nicht besonders kompliziert.

Nicht behandelt haben wir in diesem Artikel, wie sich das Tableau-Dashboard einschränken lässt, etwa um Toolbars oder Tabs auszublenden, Filter zu setzen oder bestimmte Stufen der Interaktivität zu erlauben oder zu unterbinden. All das lässt sich bequem im dynamischen HTML konfigurieren. Details dazu finden sich in der [Tableau-Dokumentation](https://help.tableau.com/current/api/embedding_api/en-us/docs/embedding_api_configure.html).
