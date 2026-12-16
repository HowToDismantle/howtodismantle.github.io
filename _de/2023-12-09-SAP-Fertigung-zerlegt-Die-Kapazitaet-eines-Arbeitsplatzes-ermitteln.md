---
title: "SAP-Arbeitsplatzkapazität mit Peakboard auslesen"
description: "Für die SAP-Arbeitsplatzkapazität gibt es keinen RFC-Baustein. Wir kapseln CR_CAPACITY_AVAILABLE in einem remotefähigen Baustein und lesen ihn aus Peakboard."
date: 2023-12-09 12:00:00 +0200
en_url: /sap/work-center-capacity/
tags: sap
image: /assets/2023-12-09/title.png
read_more_links:
  - name: Den perfekten RFC-Funktionsbaustein für Peakboard bauen
    url: /de/sap/rfc-funktionsbaustein/
  - name: SAP-Fertigung zerlegt - Die nächsten Aufträge eines Arbeitsplatzes mit der Transaktion COOIS in Peakboard abrufen
    url: /de/sap/coois/
  - name: BAPI_PRODORD_GET_DETAIL zerlegt - Details zu Fertigungsaufträgen aus SAP lesen
    url: /de/sap/bapi-prodord-get-detail/
downloads:
  - name: Source Code for RFC - z_pb_get_workplace.txt
    url: /assets/2023-12-09/z_pb_get_workplace.txt
  - name: SAPWorkplaceCapacity.pbmx 
    url: /assets/2023-12-09/SAPWorkplaceCapacity.pbmx
redirect_from:
  - /de/SAP-Fertigung-zerlegt-Die-Kapazitaet-eines-Arbeitsplatzes-ermitteln.html
permalink: /de/sap/arbeitsplatzkapazitaet/
---

Für die SAP-Arbeitsplatzkapazität bietet SAP keinen freigegebenen RFC-fähigen Funktionsbaustein, aber der interne Baustein `CR_CAPACITY_AVAILABLE` berechnet sie. In diesem Artikel kapseln wir ihn in einem remotefähigen Funktionsbaustein und rufen ihn aus Peakboard auf, um die verfügbare Kapazität eines Arbeitsplatzes für eine Auslastungsanzeige zu lesen.

Einer der fünf häufigsten Anwendungsfälle für Peakboard in der Produktion ist die Anzeige der aktuellen Aufträge, Vorgänge und der Auslastung eines oder mehrerer Arbeitsplätze.

Um die Auslastung eines Arbeitsplatzes zu bestimmen, brauchen wir die Kapazität, die diesem Arbeitsplatz aktuell zur Verfügung steht. Am besten lassen wir die ganze Arbeit von einem SAP-Funktionsbaustein erledigen und rufen ihn einfach aus der Peakboard-Anwendung auf.

Das Problem: SAP bietet keinen RFC-fähigen Standardfunktionsbaustein, um die Kapazität zu ermitteln. Die gute Nachricht ist aber, dass es einen internen Funktionsbaustein namens `CR_CAPACITY_AVAILABLE` gibt, der die Kapazität bestimmen kann.

Dieser Artikel zeigt, wie wir diesen Funktionsbaustein von außen zugänglich machen und aus einer Peakboard-Anwendung aufrufen.

Ganz unten in diesem Artikel findet sich ein Link zum Download des hier verwendeten ABAP-Quellcodes. Die Namen, die in diesem Artikel verwendet werden, lassen sich natürlich beliebig anpassen. Wenn die Benennung an die Konventionen des eigenen Unternehmens angeglichen werden muss, ist das kein Problem. Der Code ist kurz und leicht verständlich.

Noch ein Hinweis: Der RFC-Funktionsbaustein, den wir in diesem Artikel bauen, folgt den [Empfehlungen für einen idealen RFC-Baustein zur Verwendung in Peakboard](/de/sap/rfc-funktionsbaustein/).


## Die Voraussetzungen auf der SAP-Seite schaffen

Für den Austausch der Kapazitätsinformationen verwenden wir eine DDIC-Struktur. Diese Struktur lässt sich mit der Transaktion SE11 anlegen.

![SAP-ABAP-Dictionary-Einstiegsbild in SE11 mit gewähltem Datentyp und dem neuen Namen ZPBWORKPLACE für Peakboard](/assets/2023-12-09/010.png)

Die Struktur enthält nur gängige Standard-Komponententypen. Nachdem wir den Beschreibungstext und die Komponenten hinzugefügt haben, dürfen wir nicht vergessen, die Struktur zu aktivieren, damit sie verfügbar ist.

![SE11-Struktur ZPBWORKPLACE für Peakboard mit den Komponenten ARBPL, WERKS, OPTIME, CAPACITY, STARTTIME und ENDTIME](/assets/2023-12-09/020.png)

Im nächsten Schritt legen wir den eigentlichen Funktionsbaustein an. Ganz wichtig ist, ihn als *Remote-Enabled* zu kennzeichnen, weil wir die Funktion später von außen aufrufen wollen.

Entwicklungspaket und Funktionsgruppe sind Pflichtangaben. Welche davon verwendet werden, hängt von den Gepflogenheiten im jeweiligen SAP-System ab. Es empfiehlt sich, eine eigene Funktionsgruppe und ein eigenes Paket für dieses und alle künftigen Peakboard-Entwicklungsobjekte anzulegen.

![Function Builder mit Z_PB_GET_WORKPLACE in der Gruppe ZPBPRODUCTION, Peakboard Production RFCs, als Remote-Enabled markiert](/assets/2023-12-09/030.png)

Dieser Screenshot zeigt alle Importparameter. Um die Kapazität des Arbeitsplatzes zu bestimmen, brauchen wir das Startdatum, das Enddatum, den Arbeitsplatz und das Werk. Alle vier Parameter sind Importparameter.

![Import-Reiter des Peakboard-RFC Z_PB_GET_WORKPLACE mit I_STARTDATE, I_ENDDATE, Vorschlag SY-DATUM, sowie I_ARBPL und I_WERKS](/assets/2023-12-09/040.png)

Zum Schluss definieren wir eine Tabelle. Wie im Screenshot zu sehen ist, verweist der Typ der Tabelle auf die DDIC-Struktur, die wir vorher angelegt haben.

![Tabellen-Reiter des Peakboard-RFC-Bausteins Z_PB_GET_WORKPLACE mit der optionalen Tabelle T_WORKPLACE LIKE ZPBWORKPLACE](/assets/2023-12-09/050.png)

Nachdem alle diese Schritte erledigt sind, kopieren wir den ABAP-Code in den Quelltexteditor:

![Quelltext-Reiter von Z_PB_GET_WORKPLACE für Peakboard mit lokaler Schnittstelle und DATA-Deklarationen für Kapazität, Zeiten](/assets/2023-12-09/060.png)

Und schließlich sichern und aktivieren wir den gesamten Funktionsbaustein.

## So funktioniert der Code

Sehen wir uns jetzt an, wie der ABAP-Code eigentlich funktioniert.

Im ersten Teil wird der Name des Arbeitsplatzes in die Kapazitäts-ID übersetzt, indem sie in den Tabellen CRHD und KAKO nachgeschlagen wird.

![ABAP-Code des Peakboard-RFC liest per SELECT SINGLE den Arbeitsplatz aus Tabelle CRHD und die Kapazitäts-ID aus Tabelle KAKO](/assets/2023-12-09/070.png)

Dann rufen wir den eigentlichen Funktionsbaustein `CR_CAPACITY_AVAILABLE` auf.

![ABAP-Aufruf CALL FUNCTION CR_CAPACITY_AVAILABLE im Peakboard-RFC mit datuv, datub und kapid, Rückgabe von optime und value](/assets/2023-12-09/080.png)

Die Rückgabewerte werden in die Elemente der Rückgabestruktur übertragen. Dabei ist zu beachten, dass die Kapazität in Sekunden zurückgeliefert wird. Wir rechnen die Sekunden schon in Minuten um, bevor wir die Werte an den Aufrufer zurückgeben. Je nach Anwendungsfall kann es sinnvoller sein, hier Stunden zu verwenden.

![ABAP-Code des Peakboard-RFC füllt optime, capacity, starttime und endtime von t_workplace vor dem APPEND t_workplace](/assets/2023-12-09/090.png)

Neben der Kapazität werden auch die Einsatzzeit sowie die tägliche Start- und Endzeit berechnet.

## Den RFC-Funktionsbaustein in Peakboard verwenden

Die Schnittstelle der RFC-Funktion ist perfekt auf die Verwendung in Peakboard zugeschnitten. Hier ist der XQL-Aufruf für den RFC-Baustein. Wir sehen die vier Parameter, die wir beim Anlegen des Bausteins verwendet haben: Startdatum, Enddatum, Arbeitsplatz und Werk.

{% highlight sql %}
EXECUTE FUNCTION 'Z_PB_GET_WORKPLACE'
   EXPORTS
      I_STARTDATE = '20231120',
      I_ENDDATE   = '20231125',
      I_ARBPL     = '1320',
      I_WERKS     = '1000'
   TABLES
      T_WORKPLACE INTO @RETVAL
{% endhighlight %}

Und so sieht das Ganze beim Bearbeiten der Datenquelle aus.

![Peakboard-SAP-Datenquelle ruft Z_PB_GET_WORKPLACE für Arbeitsplatz 1320, Werk 1000 auf, Vorschau OPTIME 2100, CAPACITY 8400](/assets/2023-12-09/100.png)

In unserer Beispielanwendung können wir Textfelder ganz einfach an die Datenquelle binden. Außerdem verwenden wir ein benutzerdefiniertes Format, um die Werte für den Endanwender aufzubereiten (z. B. Einheit für die Kapazität, Zeitformat usw.). Die Beispiel-PBMX steht zum Download bereit.

![Peakboard-Designer-Bildschirm mit an WorkplaceCapacity gebundenen Textfeldern, Kapazität 8.400 min mit eigenem Format](/assets/2023-12-09/110.png)

## Der Code

Hier ist der vollständige Code von `Z_PB_GET_WORKPLACE`. Er steht auch ganz unten auf dieser Seite zum Download bereit.

{% highlight abap %}
FUNCTION z_pb_get_workplace.
*"----------------------------------------------------------------------
*"*"Local Interface:
*"  IMPORTING
*"     VALUE(I_STARTDATE) TYPE  SYST_DATUM DEFAULT SY-DATUM
*"     VALUE(I_ENDDATE) TYPE  SYST_DATUM DEFAULT SY-DATUM
*"     VALUE(I_ARBPL) TYPE  ARBPL
*"     VALUE(I_WERKS) TYPE  WERKS_D
*"  TABLES
*"      T_WORKPLACE STRUCTURE  ZPBWORKPLACE OPTIONAL
*"----------------------------------------------------------------------

  DATA xkapid TYPE kapid.
  DATA xoptime TYPE rc65d-periodint.
  DATA xcapacity TYPE rc65d-periodint.
  DATA xbeginn TYPE sy-uzeit.
  DATA xende TYPE sy-uzeit.

  t_workplace-arbpl = i_arbpl.
  t_workplace-werks = i_werks.

  CLEAR: xoptime.

  SELECT SINGLE * FROM crhd WHERE arbpl = t_workplace-arbpl AND werks = t_workplace-werks.

  IF sy-subrc EQ 0.
    xkapid = crhd-kapid.
    SELECT SINGLE * FROM kako WHERE kapid = crhd-kapid.
    IF sy-subrc EQ 0.
      IF NOT kako-refid IS INITIAL.
        xkapid = kako-refid.
      ENDIF.

      CALL FUNCTION 'CR_CAPACITY_AVAILABLE'
        EXPORTING
          datub                        = i_enddate
          datuv                        = i_startdate
          kapid                        = xkapid
*         PDAYS_ONLY                   = ' '
*         DURATION                     =
        IMPORTING
          optime                       = xoptime
*         PDAYS                        =
          value                        = xcapacity
*         WDAY_FIRST                   =
*         WDAY_LAST                    =
*         OPTIME_WDAY_FIRST            =
          starttime_wday_first         = xbeginn
*         OPTIME_WDAY_LAST             =
          endtime_wday_last            = xende
*         FLAG_OVERMIDNIGHT            =
        EXCEPTIONS
          not_found                    = 1
          missing_parameter            = 2
          no_capacity                  = 3
          date_outside_factorycalendar = 4
          invalid_parameter            = 5
          OTHERS                       = 6.

      xoptime = xoptime / 60.
      xcapacity = xcapacity / 60.

      t_workplace-optime = xoptime.
      t_workplace-capacity = xcapacity.
      t_workplace-starttime = xbeginn.
      t_workplace-endtime = xende.


    ENDIF.

    APPEND t_workplace.

  ENDIF.

ENDFUNCTION.
{% endhighlight %}
