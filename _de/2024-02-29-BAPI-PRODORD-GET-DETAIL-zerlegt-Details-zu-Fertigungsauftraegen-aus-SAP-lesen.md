---
title: "BAPI_PRODORD_GET_DETAIL erklärt mit Beispiel in Peakboard"
description: "BAPI_PRODORD_GET_DETAIL liest Details von SAP-Fertigungsaufträgen wie die Komponenten in Peakboard ein. Mit Parametern, XQL-Aufruf, Screenshots und Download."
date: 2024-02-29 12:00:00 +0200
en_url: /sap/bapi-prodord-get-detail/
tags: sap
image: /assets/2024-02-29/title.png
read_more_links:
  - name: SAP-Fertigung zerlegt - Die Kapazität eines Arbeitsplatzes ermitteln
    url: /de/SAP-Fertigung-zerlegt-Die-Kapazitaet-eines-Arbeitsplatzes-ermitteln.html
  - name: Den perfekten RFC-Funktionsbaustein für Peakboard bauen
    url: /de/Den-perfekten-RFC-Funktionsbaustein-fuer-Peakboard-bauen.html
  - name: SAP-Fertigung zerlegt - Die nächsten Aufträge eines Arbeitsplatzes mit der Transaktion COOIS in Peakboard abrufen
    url: /de/SAP-Fertigung-zerlegt-Die-naechsten-Auftraege-eines-Arbeitsplatzes-mit-der-Transaktion-COOIS-in-Peakboard-abrufen.html
downloads:
  - name: SAPProdOrderGetDetails.pbmx
    url: /assets/2024-02-29/SAPProdOrderGetDetails.pbmx
redirect_from:
  - /de/BAPI-PRODORD-GET-DETAIL-zerlegt-Details-zu-Fertigungsauftraegen-aus-SAP-lesen.html
permalink: /de/sap/bapi-prodord-get-detail/
---
`BAPI_PRODORD_GET_DETAIL` ist ein Standard-BAPI von SAP, das die Details eines Fertigungsauftrags liefert: Der Importparameter `NUMBER` nimmt die Auftragsnummer auf, und die Struktur `ORDER_OBJECTS` legt fest, welche Teile zurückkommen, etwa Kopfdaten, Vorgänge oder Komponenten. In diesem Artikel rufen wir es per XQL aus Peakboard auf und zeigen die Komponenten eines Fertigungsauftrags in einer Tabelle an.

Peakboard harmoniert mit vielem, was rund um die SAP-Fertigung passiert. In diesem Artikel sehen wir uns an, wie wir auf die Komponenten eines Fertigungsauftrags in SAP zugreifen.

Mit *Komponenten* sind die Produkte gemeint, die zur Erfüllung eines Fertigungsauftrags benötigt werden, zum Beispiel:

* Die Teile, aus denen das Zielprodukt gebaut wird.
* Zusätzliche Artikel, die mit in den Karton gepackt werden (etwa eine Anleitung).

Materialien können optional an einen bestimmten Vorgang im Fertigungsauftrag gebunden sein.

Nachdem wir den Fertigungsauftrag in SAP aufgerufen haben (Transaktion `CO03`), sehen wir uns die Komponenten über den Komponenten-Button an.

![Bild](/assets/2024-02-29/005.png)

In der Regel lösen die benötigten Komponenten weitere logistische Prozesse aus (etwa das Material aus dem Lager holen und für die Montage bereitstellen).

![Bild](/assets/2024-02-29/010.png)

## `BAPI_PRODORD_GET_DETAIL` verstehen

Der RFC-Funktionsbaustein `BAPI_PRODORD_GET_DETAIL` fragt Informationen zu einem Fertigungsauftrag in SAP ab. Er ist ein Standard-BAPI (Business Application Programming Interface) und in jedem SAP-System verfügbar, in dem das Fertigungsmodul aktiv ist.

Der folgende Screenshot zeigt den Funktionsbaustein in der Transaktion `SE37`. Dort lassen sich alle nötigen Details zum Funktionsbaustein nachlesen.
Im Screenshot ist zu sehen, dass dieser Funktionsbaustein zwei Importparameter hat, die für uns relevant sind.
* `NUMBER` ist die Nummer des Fertigungsauftrags.
* `ORDER_OBJECTS` ist eine Struktur, die festlegt, welche Teile des Auftrags in der Antwort auf den Aufruf enthalten sein sollen.

![Bild](/assets/2024-02-29/020.png)

Sehen wir uns die Struktur `ORDER_OBJECTS` genauer an. Sie enthält eine Liste von Elementen, aus denen wir diejenigen auswählen, die in der Antwort enthalten sein sollen. Weil uns die Komponenten interessieren, wählen wir das Attribut `COMPONENTS` der Struktur aus.

Der Funktionsbaustein arbeitet so, um die Komplexität des Aufrufs gering zu halten. Interessiert sich der Aufrufer zum Beispiel nicht für die Kopfdaten, lassen wir `HEADER` einfach weg. Dadurch läuft der Aufruf deutlich schneller, weil unnötige interne Datenbankabfragen entfallen.

![Bild](/assets/2024-02-29/030.png)

Weiter zum Tabellenbereich. Der Aufruf liefert mehrere Tabellen zurück. Uns interessiert nur die Tabelle `COMPONENTS`.

![Bild](/assets/2024-02-29/040.png)

Jetzt, da wir wissen, wie der Funktionsbaustein bedient wird, welche Attribute zu füllen sind und was zurückkommt, bauen wir eine XQL-Anweisung, die den BAPI aufruft. Hier ist die XQL-Anweisung:

{% highlight sql %}
EXECUTE FUNCTION 'BAPI_PRODORD_GET_DETAIL'
   EXPORTS
      NUMBER = '000060003912',
      ORDER_OBJECTS-COMPONENTS = 'X'
   TABLES
      COMPONENT
      INTO @RETVAL;
{% endhighlight %}

Wenn wir den Aufruf später in der Peakboard-Anwendung verwenden, ersetzen wir die feste Auftragsnummer durch eine Variable, damit die Auftragsnummer dynamisch übergeben wird.

## Die Peakboard-App bauen

Für die Peakboard-App legen wir ein Textfeld, einen Button und eine Tabelle an, die das Ergebnis des BAPI-Aufrufs anzeigt.

![Bild](/assets/2024-02-29/045.png)

Im eigentlichen XQL steckt der Platzhalter `#[OrderNo]#`. So wird der Wert aus dem Inhalt der Variablen `OrderNo` übernommen. Der Reload-Status steht auf Manual, weil es keinen Sinn ergibt, dass die Datenquelle automatisch läuft. Sie soll nur durch den Code hinter dem Button ausgelöst werden.

![Bild](/assets/2024-02-29/050.png)

Werfen wir einen Blick auf das Building-Block-Skript hinter dem Button. Es schreibt den Wert des Textfelds (den der Benutzer eingegeben hat) in die Variable und stößt dann ein Neuladen an.

![Bild](/assets/2024-02-29/060.png)

## Ergebnis und Fazit

Die folgende Aufzeichnung zeigt die Peakboard-App in Aktion. Wie wir in diesem Artikel gesehen haben, braucht es nur wenige Schritte, um den Funktionsbaustein auszuführen und das Ergebnis sauber zu verarbeiten. Viele SAP-Standardfunktionsbausteine sind eher kompliziert, dieser hier ist aber einfach zu bedienen und zu handhaben.

![Bild](/assets/2024-02-29/result.gif)
