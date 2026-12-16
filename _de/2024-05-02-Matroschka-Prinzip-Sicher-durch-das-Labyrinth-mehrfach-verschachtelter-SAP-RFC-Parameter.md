---
title: "Verschachtelte RFC-Parameter in Peakboard verarbeiten"
description: "Verschachtelte RFC-Parameter sind Tabellen, deren Zellen weitere Tabellen enthalten, etwa bei dynamischen Selektionen. Wir füllen sie mit XQL ab Peakboard 3.8."
date: 2024-05-02 01:00:00 +0200
en_url: /sap/nested-rfc-parameters/
tags: sap
image: /assets/2024-05-02/title.png
read_more_links:
  - name: Artikel rund um SAP
    url: https://how-to-dismantle-a-peakboard-box.com/de/sap/
  - name: Feuer und Flamme für SAP - Lua-Skripte perfekt mit SAP verbinden
    url: /de/sap/lua-scripting/
  - name: BAPI_PRODORD_GET_DETAIL zerlegt - Details zu Fertigungsaufträgen aus SAP lesen
    url: /de/sap/bapi-prodord-get-detail/
downloads:
  - name: SAPMultinestedTables.pbmx
    url: /assets/2024-05-02/SAPMultinestedTables.pbmx
redirect_from:
  - /de/Matroschka-Prinzip-Sicher-durch-das-Labyrinth-mehrfach-verschachtelter-SAP-RFC-Parameter.html
permalink: /de/sap/verschachtelte-rfc-parameter/
---

Verschachtelte RFC-Parameter sind Tabellenparameter, in denen eine Zelle wieder eine Tabelle enthält, wie bei dynamischen Selektionstabellen, etwa `I_SELOPT` in unserem Beispielbaustein `Z_PB_MAT_SELECTION`. In diesem Artikel füllen wir diese mehrfach verschachtelten Tabellen mit XQL, das Peakboard ab Version 3.8 unterstützt.

In den 90ern war der Aufruf von SAP-RFC-Funktionsbausteinen noch ziemlich überschaubar. Es gab Import-, Export- und Tabellenparameter. Import- und Exportparameter waren entweder skalar oder strukturiert - und damit war die Sache erledigt.

Im Lauf der Jahre wurden immer komplexere Parameter in dieses Schema gepresst, und moderne SAP-Systeme unterstützen inzwischen auch "Changings".

In diesem Artikel geht es um mehrfach verschachtelte Tabellen und darum, wie wir sie in XQL handhaben. Diese XQL-Funktion wird ab Peakboard-Version 3.8 unterstützt.

## Der RFC-Funktionsbaustein

Für diesen Artikel sehen wir uns einen Beispiel-RFC mit einem Importparameter namens `I_SELOPT` an. Dieser Parameter ist ein tabellenartiger Importparameter. Er ist aber keine einfache Tabelle, sondern eine mehrfach verschachtelte Tabelle.

Das bedeutet, dass jede Zeile eine Zelle haben kann, die selbst wieder eine Tabelle ist. Der häufigste Anwendungsfall dafür sind Tabellen für eine dynamische Datenselektion. Jede Zeile bezieht sich auf ein bestimmtes Feld, und die Tabelle in der jeweiligen Zeile enthält eine Menge von Selektionsoptionen. Mehrfach verschachtelte Tabellen ermöglichen so eine vollständig generische Selektion, ohne dass die Importparameter geändert werden müssen, wenn ein weiteres Filterfeld nötig wird.

![Import-Reiter des SAP-Funktionsbausteins Z_PB_MAT_SELECTION mit Tabellenparameter I_SELOPTS vom Typ ZTABRANGE für Peakboard](/assets/2024-05-02/010.png)

Sehen wir uns den zugehörigen Typ `ZTABRANGE` genauer an. Er verweist auf die Struktur `ZSINGLERANGE`.

![SAP-Tabellentyp ZTABRANGE mit Zeilentyp ZSINGLERANGE als Teil des verschachtelten Selektionsparameters für Peakboard-XQL](/assets/2024-05-02/020.png)

Im Zeilentyp `ZSINGLERANGE` finden wir das skalare Feld `FIELDNAME` für den Feldnamen und außerdem die Tabelle `SELOP` für den generischen Filter.

![SAP-Struktur ZSINGLERANGE mit FIELDNAME und der verschachtelten Tabelle SELOP vom Typ ZTRSDSSELOPT, befüllt per Peakboard-XQL](/assets/2024-05-02/030.png)

Der Tabellentyp `ZTRSDSSELOPT` verweist auf den Zeilentyp `RSDSSELOPT`.

![SAP-Tabellentyp ZTRSDSSELOPT, Table of Select Options, mit Zeilentyp RSDSSELOPT für die innere Filtertabelle in Peakboard-XQL](/assets/2024-05-02/040.png)

Der Standard-Zeilentyp `RSDSSELOPT` enthält vier Einzelwerte, die zusammen eine Filterzeile bilden:
- `SIGN`: `I` für *include* (einschließen), `E` für *exclude* (ausschließen).
- `OPTION`: ein Operator (zum Beispiel `EQ` für *equals*, also gleich, oder `BT` für *between*, also zwischen).
- `LOW`: der untere Wert.
- `HIGH`: der optionale obere Wert.

![SAP-Struktur RSDSSELOPT mit den Komponenten SIGN, OPTION, LOW und HIGH, aus denen jede Filterzeile der Peakboard-XQL besteht](/assets/2024-05-02/050.png)

## So bauen wir das XQL

Wir beginnen mit einer ganz einfachen Version und bauen eine nicht verschachtelte XQL-Tabelle, um den Funktionsbaustein aufzurufen. Die Tabelle hat nur eine Spalte namens `FIELDNAME` und zwei Zeilen mit den Werten `MATNR` und `WERKS`.

{% highlight sql %}
EXECUTE FUNCTION 'Z_PB_MAT_SELECTION'
   EXPORTS
      I_SELOPTS = ((FIELDNAME),
         ('MATNR'),
         ('WERKS'))
   CHANGING
      C_MATTAB INTO @RETVAL
{% endhighlight %}

Jetzt müssen wir jeder Selektionszeile eine weitere Tabelle hinzufügen. Die Spalte für diese Tabellen heißt `SELOP`, und jede `SELOP`-Zelle ist eine Tabelle mit den vier oben genannten Spalten.

In unserem Beispiel hat die erste `SELOP`-Tabelle genau eine Zeile. Sie enthält eine Selektionsoption für die Materialnummer `100-100`.

Die zweite `SELOP`-Tabelle hat zwei Filterzeilen. Der erste Filter enthält das Kriterium `EQUALS 1000`, die zweite Filterzeile lautet `BETWEEN 2000 and 3000`.

Bei den Klammern ist große Sorgfalt gefragt. Es empfiehlt sich dringend, die Schreibweise aus diesem Beispiel mit den passenden Zeilenumbrüchen und Einrückungen zu übernehmen.

{% highlight sql %}
EXECUTE FUNCTION 'Z_PB_MAT_SELECTION'
   EXPORTS
      I_SELOPTS = ((FIELDNAME, SELOP),
         ('MATNR', ((SIGN,OPTION,LOW,HIGH), 
                    ('I','EQ','100-100', '')) ),
         ('WERKS', ((SIGN,OPTION,LOW,HIGH), 
                    ('I','EQ','1000', ''), 
                    ('I','BT','2000', '3000')) 
                  ))
   CHANGING
      C_MATTAB INTO @RETVAL
{% endhighlight %}
