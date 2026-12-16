---
title: "SAP-Rückmeldung zum Fertigungsauftrag mit Peakboard"
description: "SAP-Rückmeldung zum Fertigungsauftrag ohne Code: BAPI_PRODORDCONF_GET_TT_PROP schlägt die Werte vor, BAPI_PRODORDCONF_CREATE_TT bucht sie aus Peakboard."
date: 2024-01-28 12:00:00 +0200
en_url: /sap/production-order-confirmation/
tags: sap
image: /assets/2024-01-28/title.png
read_more_links:
  - name: SAP-Fertigung zerlegt - Die Kapazität eines Arbeitsplatzes ermitteln
    url: /de/sap/arbeitsplatzkapazitaet/
  - name: Den perfekten RFC-Funktionsbaustein für Peakboard bauen
    url: /de/sap/rfc-funktionsbaustein/
  - name: BAPI_PRODORD_GET_DETAIL zerlegt - Details zu Fertigungsaufträgen aus SAP lesen
    url: /de/sap/bapi-prodord-get-detail/
downloads:
  - name: SAPProdOrderConfirmation.pbmx
    url: /assets/2024-01-28/SAPProdOrderConfirmation.pbmx
redirect_from:
  - /de/SAP-Fertigung-zerlegt-Ein-Rueckmeldeterminal-fuer-Fertigungsauftraege-ganz-ohne-Code.html
permalink: /de/sap/rueckmeldung-fertigungsauftrag/
---

Eine SAP-Rückmeldung zum Fertigungsauftrag meldet Gutmenge, Ausschuss und Leistungszeiten eines Vorgangs; von außerhalb von SAP schlägt der BAPI `BAPI_PRODORDCONF_GET_TT_PROP` die Werte zu einer Rückmeldenummer vor, und `BAPI_PRODORDCONF_CREATE_TT` bucht sie. In diesem Artikel bauen wir mit diesen BAPIs ein Rückmeldeterminal in Peakboard, ganz ohne Code.

Peakboard wird in der Produktion häufig zusammen mit SAP eingesetzt. Einer der häufigsten Anwendungsfälle sind interaktive Terminals, an denen Vorgänge von Fertigungsaufträgen rückgemeldet werden.

Ein Vorgang eines Fertigungsauftrags kann mehrere Rückmeldungen erfordern. Zum Beispiel kann eine Rückmeldung für den Start des Vorgangs, für eine Zwischenmeldung und für den Abschluss des Vorgangs nötig sein.

In der Regel verwendet der Werker eine Rückmeldenummer, um die Rückmeldung abzugeben. Diese Nummer ist oft als Barcode auf einem der Papiere aufgedruckt, die mit den Anweisungen zur Durchführung des Vorgangs mitkommen.

Das folgende GIF zeigt unser fertiges interaktives Terminal. Der Werker gibt die Rückmeldenummer ein und bekommt einige Details aus SAP angezeigt (in diesem Fall die Nummer des Fertigungsauftrags und den Vorgang). Danach kann er Gutmenge, Ausschussmenge und Maschinenzeit melden.

![Animierte Demo des Peakboard-Rückmeldeterminals, das Auftragsdaten per Rückmeldenummer lädt und Gutmenge und Ausschuss bucht](/assets/2024-01-28/result.gif)

Natürlich ist das ein Beispiel. In der Praxis werden vielleicht anspruchsvollere Werte gemeldet, und die Maschinenzeit würde von der Peakboard-Anwendung automatisch erfasst.

## Auftragsdetails aus SAP holen

Bevor wir uns um die SAP-Anbindung kümmern, werfen wir zuerst einen Blick auf die Oberfläche. Sie besteht aus einem Textfeld, in das der Werker die Rückmeldenummer eingibt, und einem Textfeld, das die Auftragsnummer anzeigt. Die Magie passiert hinter dem Button.

![Peakboard-Oberfläche des Rückmeldeterminals mit Textfeld für die Rückmeldenummer und der Schaltfläche Load Order Information](/assets/2024-01-28/005.png)

Mit der Rückmeldenummer können wir über den Funktionsbaustein `BAPI_PRODORDCONF_GET_TT_PROP` weitere Informationen abrufen. Dazu legen wir eine SAP-Datenquelle an.

Das folgende XQL füllt die Tabelle `TIMETICKETS` und bekommt den Rückgabewert von SAP in derselben Tabelle zurück. Die eigentliche Nummer wird über den Variablen-Platzhalter in das XQL eingesetzt. Es empfiehlt sich, die Variable zur Designzeit mit einer gültigen Rückmeldenummer vorzubelegen. So lassen sich über den Button zum Laden der Daten gleich ein paar Beispieldaten abrufen.
 
{% highlight sql %}
EXECUTE FUNCTION 'BAPI_PRODORDCONF_GET_TT_PROP'
   TABLES
      TIMETICKETS = ((CONF_NO),
         ('#[ConfirmationNo]#'))
      INTO @RETVAL;
{% endhighlight %}

![Peakboard-SAP-Datenquelle SAPGetConfirmationDetails ruft BAPI_PRODORDCONF_GET_TT_PROP mit der Variable ConfirmationNo auf](/assets/2024-01-28/010.png)

Klickt der Werker auf **Load Information**, wird seine Eingabe in die Variable geschrieben und die Datenquelle neu geladen:

![Peakboard-Bausteine setzen die Variable ConfirmationNo aus dem Textfeld txtConfirmationNo und laden die SAP-Datenquelle neu](/assets/2024-01-28/020.png)

Um die Daten, die die Datenquelle zurückliefert, in das Ausgabe-Textfeld zu schreiben, verwenden wir ein paar einfache Blöcke im *refreshed*-Skript. (Profi-Tipp: Die Daten lassen sich auch per Data Binding in die Textfelder bringen. Das funktioniert ebenfalls gut.)

![Peakboard-Refreshed-Skript schreibt ORDERID und OPERATION aus SAPGetConfirmationDetails in das Textfeld txtOrderNoOperation](/assets/2024-01-28/030.png)


## Die Rückmeldung an SAP senden

Um die Eingaben des Werkers an SAP zu übergeben, gehen wir nach demselben Muster vor wie im vorigen Teil.

Das XQL ist etwas komplizierter. Wir verwenden den Funktionsbaustein `BAPI_PRODORDCONF_CREATE_TT`. Die eigentlichen Daten werden in der Tabelle `TIMETICKET` übergeben. Im XQL müssen wir verschiedene Spalten füllen. Die Felder `CONF_NO`, `YIELD` und `SCRAP` erklären sich von selbst.

Für die Übergabe eines Zeitwerts (in unserem Fall die Maschinenzeit) bietet diese Tabelle dynamische Werte, die vom Vorgang abhängen. Wenn wir uns den Vorgang in der SAP-Oberfläche ansehen, erkennen wir, dass die Maschinenzeit das zweite Zeitattribut ist. Deshalb müssen wir die Spalte `ONF_ACTIVITY2` füllen. `CONF_ACTI_UNIT2` wird auf `H` für Stunde gesetzt. `CONF_TEXT` ist ein beliebiger Text mit zusätzlichen Informationen.

![SAP-Leistungen des Vorgangs mit nummerierten Zeilen Setup, Machine und Labor zur Zuordnung von CONF_ACTIVITY für Peakboard](/assets/2024-01-28/040.png)

Hier ist das fertige XQL. Wichtig: Wir müssen zusätzlich einen zweiten Funktionsbaustein namens `BAPI_TRANSACTION_COMMIT` aufrufen. Ohne diesen Aufruf rollt SAP den Befehl zurück und tut gar nichts.

Die Tabelle `DETAIL_RETURN` enthält die Rückmeldung von SAP. Wir brauchen sie später und definieren sie deshalb als Ausgabe der Datenquelle.

{% highlight sql %}
EXECUTE FUNCTION 'BAPI_PRODORDCONF_CREATE_TT'
   TABLES
      TIMETICKETS = ((CONF_NO, YIELD, SCRAP, CONF_ACTIVITY2, CONF_ACTI_UNIT2, CONF_TEXT),
         ('#[ConfirmationNo]#', '#[YieldQuantity]#', '#[ScrapQuantity]#', 
            '#[MachineTime]#', 'H', 'Submitted by Peakboard')),
      DETAIL_RETURN INTO @RETVAL;

EXECUTE FUNCTION 'BAPI_TRANSACTION_COMMIT'
{% endhighlight %}

Die fertige Datenquelle sieht so aus:

![Peakboard-SAP-Datenquelle SAPSubmitConfirmation ruft BAPI_PRODORDCONF_CREATE_TT und BAPI_TRANSACTION_COMMIT mit Rückgabe auf](/assets/2024-01-28/045.png)

Auf der Arbeitsfläche ergänzen wir ein paar Textfelder für die Eingaben des Werkers sowie einen Button, mit dem die Rückmeldung abgeschickt wird.

![Peakboard-Oberfläche mit Eingabefeldern für Gutmenge, Ausschuss und Maschinenzeit neben der Schaltfläche Submit Confirmation](/assets/2024-01-28/050.png)

Hinter dem Button zum Absenden wandeln wir die Eingaben in Zahlen um, schreiben sie in die globalen Variablen und laden die Datenquelle neu, die die eigentliche Arbeit erledigt.

![Peakboard-Bausteine wandeln txtYield, txtScrap und txtMachineTime in Zahlen um und laden SAPSubmitConfirmation neu](/assets/2024-01-28/060.png)

Zum Schluss noch das *refreshed*-Skript des Aufrufs. Über die Ausgabe der Datenquelle reichen wir die Meldung von SAP an den Werker weiter. Dafür verwenden wir eine ganz normale Pop-up-Benachrichtigung.

![Peakboard-Refreshed-Skript von SAPSubmitConfirmation zeigt die SAP-Spalte MESSAGE fünf Sekunden als Info-Benachrichtigung](/assets/2024-01-28/070.png)

## Fazit

Dieses Beispiel zeigt, wie einfach sich Rückmeldungen zu Fertigungsaufträgen mit den Standard-BAPIs von SAP lesen und schreiben lassen. Sie eignen sich hervorragend für den Einsatz mit Peakboard.
