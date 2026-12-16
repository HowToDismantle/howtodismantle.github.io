---
title: "SAP-Reports für Peakboard ausführbar machen"
description: "Einen SAP-Report von außen ausführen braucht einen kleinen generischen Baustein. Wir legen DDIC-Struktur und RFC-Baustein an, damit Peakboard Reports startet."
date: 2022-12-15 12:00:00 +0200
en_url: /sap/report-execution/
tags: sap
image: /assets/2022-12-15/title.png
read_more_links:
  - name: Den perfekten RFC-Funktionsbaustein für Peakboard bauen
    url: /de/sap/rfc-funktionsbaustein/
downloads:
  - name: Z_XTRACT_IS_REMOTE_REPORT.txt
    url: /assets/2022-12-15/Z_XTRACT_IS_REMOTE_REPORT.txt
redirect_from:
  - /de/Das-SAP-System-fit-fuer-die-Ausfuehrung-von-Reports-machen.html
permalink: /de/sap/reports-ausfuehren/
---

Einen SAP-Report von außerhalb von SAP auszuführen, erfordert einen kleinen generischen Funktionsbaustein, weil sich ABAP-Reports nicht direkt per RFC aufrufen lassen. In diesem Artikel legen wir die DDIC-Struktur `ZTAB1024` in der `SE11` und den remotefähigen Funktionsbaustein `Z_XTRACT_IS_REMOTE_REPORT` in der `SE37` an, damit Peakboard Reports ausführen und ihre Ausgabe lesen kann.

Peakboard unterstützt viele verschiedene Objekttypen, auf die sich in SAP zugreifen lässt. Neben RFC-Funktionsbausteinen, Queries, Tabellen und MDX-Befehlen ist es auch möglich, ABAP-Reports auszuführen und zu verarbeiten. Dafür muss im SAP-System ein kleiner, generischer Funktionsbaustein installiert werden. Wie das geht, erklärt dieser Artikel.

Zuerst melden wir uns mit einem Benutzer an SAP an, der Entwicklerrechte hat und ABAP-Code installieren darf. Im Lauf des Vorgangs werden eine Entwicklungsklasse und gegebenenfalls ein Transportauftrag benötigt, in dem die neuen Objekte abgelegt werden. Wer nicht weiß, wie das geht, fragt am besten einen Kollegen oder Google.

Der Name des Funktionsbausteins oder der DDIC-Struktur kann nach Bedarf angepasst werden (z. B. an den Namensraum des Unternehmens).

## Die DDIC-Struktur anlegen

Zuerst gehen wir in die Transaktion `SE11`. Dort legen wir eine neue DDIC-Struktur mit dem Namen `ZTAB1024` und einer Komponente an, wie im Screenshot zu sehen. Dann speichern und aktivieren wir das Objekt.

![SAP-SE11-Struktur ZTAB1024 mit der Komponente WA vom Typ CHAR und Länge 1024 für die Report-Ausgabe in Peakboard](/assets/2022-12-15/010.png)

## Den Funktionsbaustein anlegen

In der Transaktion `SE37` oder `SE80` legen wir einen neuen Funktionsbaustein mit dem Namen `Z_XTRACT_IS_REMOTE_REPORT` an.
Wichtig ist, dass er RFC-fähig ist.

![SE37-Eigenschaften von Z_XTRACT_IS_REMOTE_REPORT, Kurztext Peakboard Remote Report Execution, Remote-Enabled Module gewählt](/assets/2022-12-15/020.png)

Das sind die Import-Parameter, die hinzugefügt werden müssen. Sie lassen sich einfach per Copy and Paste übernehmen. Möglicherweise erscheint eine Warnung, dass `LIKE`-Parameter nicht empfohlen werden. Diese Warnung ignorieren wir einfach und drücken Enter.

{% highlight abap %}
PROGRAM_NAME	LIKE	RPY_PROG-PROGNAME	                     
ACTIONID	LIKE	RPY_PROG-PROG_TYPE	'0'
VARIANT	LIKE	AQADEF-VARI	                     
JOBNAME	LIKE	TBTCJOB-JOBNAME	'XTRACT'
SPOOLID	LIKE	TSP01-RQIDENT	                     
JOBCOUNT	LIKE	TBTCP-JOBCOUNT	                     
SPOOLDESTINATION	LIKE	PRI_PARAMS-PDEST	'LOCL'`
{% endhighlight %}

![Import-Reiter von Z_XTRACT_IS_REMOTE_REPORT für Peakboard mit LIKE-Parametern PROGRAM_NAME, VARIANT, JOBNAME, SPOOLID](/assets/2022-12-15/030.png)

Das sind die Export-Parameter:

{% highlight abap %}
JOBNUMBER	LIKE	TBTCJOB-JOBCOUNT
JOBSPOOLID	LIKE	TBTCP-LISTIDENT
JOBSTATUS	LIKE	TBTCO-STATUS`
{% endhighlight %}

![Export-Reiter des Peakboard-Report-Bausteins mit JOBNUMBER, JOBSPOOLID und JOBSTATUS, typisiert auf TBTCJOB, TBTCP, TBTCO](/assets/2022-12-15/040.png)

Und das sind die Tabellen. Der zweite Parameter bezieht sich auf die neue DDIC-Struktur.

{% highlight abap %}
SELECTION_TABLE	LIKE	RSPARAMS
LIST_OUTPUT	LIKE	ZTAB1024
TEXTELEMENTS	LIKE	TEXTPOOL`
{% endhighlight %}

![Tabellen-Reiter des Peakboard-Report-Bausteins mit SELECTION_TABLE, LIST_OUTPUT auf Basis von ZTAB1024 und TEXTELEMENTS](/assets/2022-12-15/050.png)

Und das sind die Ausnahmen:

{% highlight abap %}
REPORT_NOT_FOUND
LIST_FROM_MEMORY_NOT_FOUND
LIST_FROM_MEMORY_OTHERS
LIST_TO_ASCI_EMPTY
LIST_TO_ASCT_INDEX_INVALID
LIST_TO_ASCT_OTHERS
REFRESH_FROM_SELECTOPTIONS
RPY_PROGRAM_READ_FAILURE
NOT_AUTHORIZED
JOB_CLOSE_EXCEPTION
JOB_OPEN_EXCEPTION
JOBID_NOT_FOUND_EXCEPTION
JOBSTATUS_NOT_FOUND_EXCEPTION`
{% endhighlight %}

![Ausnahmen-Reiter des Peakboard-Report-Bausteins mit REPORT_NOT_FOUND, NOT_AUTHORIZED und weiteren Job-Ausnahmen](/assets/2022-12-15/060.png)

Den Quellcode gibt es in [dieser Datei](/assets/2022-12-15/Z_XTRACT_IS_REMOTE_REPORT.txt).

![Quelltext-Reiter des Remote-Report-Funktionsbausteins für Peakboard mit lokaler Schnittstelle und IMPORTING-Parametern](/assets/2022-12-15/070.png)

Zum Schluss speichern und aktivieren wir den Funktionsbaustein.

## Die RFC-Funktion in XQL verwenden

Nachdem der Funktionsbaustein erfolgreich installiert ist, können wir ihn in unseren XQL-Anweisungen verwenden. Dieses Beispiel zeigt, wie sich ein einfacher Report mit einer Variante aufrufen lässt.

{% highlight sql %}
EXECUTE REPORT 'RLT10010' USING 'VAR01'
{% endhighlight %}

![Peakboard-SAP-Datenquelle führt EXECUTE REPORT RLT10010 USING VAR01 aus, die Vorschau zeigt Lagertypen mit Bezeichnungen](/assets/2022-12-15/080.png)

Wurde ein eigener Name oder Namensraum gewählt, ergänzen wir einfach die Erweiterung `With-Options`, wie in diesem Beispiel:
 
{% highlight sql %}
EXECUTE REPORT 'RQMELL10' USING 'OFFEN'
With-Options (CustomFunction = 'Z_MY_REPORT_FUNCTION')
{% endhighlight %}
