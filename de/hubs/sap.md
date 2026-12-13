---
title: SAP
heading: SAP RFC und BAPI erklärt und mit Peakboard genutzt
seo_title: SAP RFC und BAPI erklärt und mit Peakboard genutzt
description: "SAP RFC und BAPI erklärt: wie externe Systeme SAP-Funktionsbausteine aufrufen und wie Peakboard sie nutzt. Mit allen SAP-Tutorials dieses Blogs an einem Ort."
category: sap
layout: category
hub: true
weight: 2000
icon: fa-cubes
lang: de
en_url: /sap/
permalink: /de/sap/
redirect_from:
  - /de/category/sap.html
faq:
  - q: Was ist ein RFC in SAP?
    a: "RFC steht für Remote Function Call. Das ist die Standardschnittstelle von SAP, über die ein anderes System oder ein anderes SAP-System einen Funktionsbaustein so aufruft, als wäre er lokal. Aufrufen lassen sich so nur Funktionsbausteine, die in der Transaktion SE37 als remotefähig gekennzeichnet sind."
  - q: Was ist der Unterschied zwischen RFC und BAPI?
    a: "RFC ist das Protokoll, ein BAPI ist eine besondere Art von Funktionsbaustein, der darüber aufgerufen wird. Jedes BAPI ist ein remotefähiger Funktionsbaustein, aber zusätzlich eine freigegebene, dokumentierte Geschäftsschnittstelle, die SAP über Releases hinweg stabil hält, etwa `BAPI_PRODORD_GET_DETAIL` für Fertigungsaufträge. Ein eigener RFC-Funktionsbaustein hat diese Garantie nicht."
  - q: Wie ruft man einen SAP-Funktionsbaustein von außen auf?
    a: "Ein externes Programm braucht einen RFC-Connector, die Verbindungsdaten des SAP-Systems (Applikationsserver, Systemnummer, Mandant) und einen SAP-Benutzer mit RFC-Berechtigung. In Peakboard übernimmt das die SAP-Datenquelle: Wir tragen die Verbindungsdaten einmal ein und rufen den Funktionsbaustein mit einer XQL-Anweisung wie `EXECUTE FUNCTION 'BAPI_PRODORD_GET_DETAIL'` auf."
---
SAP RFC (Remote Function Call) ist die Schnittstelle, über die ein externes System Funktionsbausteine in SAP aufruft, und BAPIs sind die freigegebenen, dokumentierten Funktionsbausteine, die SAP genau dafür bereitstellt. Peakboard nutzt RFC, um SAP-Daten ohne Middleware zu lesen und zurückzuschreiben, und diese Seite erklärt die Grundlagen und sammelt alle SAP-Artikel dieses Blogs.

**Kurz gefasst**

- RFC ist das Protokoll; ein BAPI ist ein freigegebener Funktionsbaustein mit stabiler Schnittstelle, der über RFC aufgerufen wird.
- Peakboard verbindet sich per RFC direkt mit SAP und ruft Funktionsbausteine, BAPIs, SAP Queries und Reports mit der SQL-ähnlichen Sprache XQL auf.
- Neben RFC erreicht Peakboard SAP-Daten auch über OData-Services, SAP HANA per ODBC und die SAP Integration Suite.
- Typische Einsätze in der Fertigung sind Fertigungsaufträge, Rückmeldungen, Inventur, Zeiterfassung, Dokumente und Kanban-Signale.

## Was ist ein RFC in SAP?

Ein RFC ist der Aufruf eines SAP-Funktionsbausteins von außerhalb seines eigenen Systems. Aufrufen kann ein anderes SAP-System oder jedes externe Programm mit einem RFC-Connector, zum Beispiel Peakboard. Der Funktionsbaustein muss in der Transaktion `SE37` als *remotefähig* gekennzeichnet sein; dann lässt er sich mit seinen Importparametern aufrufen und liefert Exportparameter und Tabellen zurück. Zu jedem Aufruf gehört ein SAP-Benutzer mit den passenden Berechtigungen, das Berechtigungskonzept von SAP bleibt also erhalten.

Viele Standardbausteine sind bereits remotefähig. Passt keiner davon, können wir einen [eigenen RFC-Funktionsbaustein anlegen](/de/sap/rfc-funktionsbaustein/) und seine Schnittstelle so gestalten, dass er genau die Daten liefert, die die Anwendung braucht.

## Was ist ein BAPI?

Ein BAPI (Business Application Programming Interface) ist ein remotefähiger Funktionsbaustein, den SAP als offizielle Schnittstelle zu einem Geschäftsobjekt freigegeben hat. BAPIs sind dokumentiert, halten ihre Schnittstelle über SAP-Releases hinweg stabil und melden Probleme in einer Tabelle `RETURN`, statt Ausnahmen auszulösen. Ein gutes Beispiel ist [BAPI_PRODORD_GET_DETAIL](/de/sap/bapi-prodord-get-detail/), das Kopfdaten, Vorgänge und Komponenten eines Fertigungsauftrags liefern kann. Wie wir die Meldungen in `RETURN` sauber auswerten, erklärt unser Leitfaden zu [BAPI-Return-Tabellen](/de/sap/bapi-return/).

Der Unterschied zwischen RFC und BAPI liegt also auf einer anderen Ebene: RFC ist der Weg, auf dem der Aufruf reist, ein BAPI ist das, was aufgerufen wird. Auch Bausteine, die keine BAPIs sind, leisten über RFC gute Dienste, zum Beispiel [RFC_READ_TEXT für SAP-Langtexte](/de/sap/rfc-read-text/).

## Welche SAP-Schnittstellen kann Peakboard nutzen?

Die meisten unserer Artikel nutzen die SAP-Datenquelle von Peakboard, die RFC spricht und XQL versteht. Je nach Aufgabe gibt es mehrere Wege an die Daten:

- **Funktionsbausteine und BAPIs:** der klassische Weg, von [verschachtelten RFC-Parametern](/de/sap/verschachtelte-rfc-parameter/) über [SAP-Aufrufe aus Lua-Skripten](/de/sap/lua-scripting/) bis zur [SAP-Fehlerbehandlung in Lua](/de/sap/fehlerbehandlung-lua/).
- **SAP Queries und Reports:** [SAP Queries](/de/sap/sap-query/) liefern komplexe Verknüpfungen ohne ABAP, und SAP lässt sich [für die Ausführung von Reports vorbereiten](/de/sap/reports-ausfuehren/).
- **SAP BW:** [MDX-Abfragen auf SAP BW](/de/sap/sap-mdx/) bringen analytische Daten auf den Bildschirm.
- **OData, HANA und Integration Suite:** [SAP-OData-Services](/de/sap/sap-odata/), [SAP HANA per ODBC](/de/sap/sap-hana-odbc/), die [SAP Integration Suite mit dem Peakboard Hub](/de/sap/sap-integration-suite/) und [eigene Funktionsbausteine über Integration Flows](/de/sap/eigene-funktionsbausteine/).

## Wie ruft Peakboard einen SAP-Funktionsbaustein auf?

In Peakboard legen wir eine SAP-Datenquelle an, tragen die Verbindungsdaten des SAP-Systems ein und schreiben eine XQL-Anweisung. Ein Aufruf von `BAPI_PRODORD_GET_DETAIL` sieht so aus:

{% highlight sql %}
EXECUTE FUNCTION 'BAPI_PRODORD_GET_DETAIL'
   EXPORTS
      NUMBER = '000060003912',
      ORDER_OBJECTS-COMPONENTS = 'X'
   TABLES
      COMPONENT
      INTO @RETVAL;
{% endhighlight %}

Die zurückgegebene Tabelle wird zu einer normalen Peakboard-Datenquelle, die wir an Tabellen binden, in Data Flows filtern oder in Skripten verarbeiten. Platzhalter wie `#[OrderNo]#` ersetzen feste Werte durch Variablen, sodass die Auftragsnummer am Bildschirm eingegeben werden kann. Mehr zur Verbindung selbst steht auf der [Peakboard-Seite zur SAP-Anbindung](https://www.peakboard.com/datenanbindung/sap).

## SAP-Anwendungsfälle in der Fertigung

Einen guten Überblick geben die [zehn SAP-Anwendungsfälle](/de/sap/anwendungsfaelle/). Im Detail haben wir uns angesehen:

- **Fertigung:** [die nächsten Aufträge mit COOIS](/de/sap/coois/), die [Arbeitsplatzkapazität](/de/sap/arbeitsplatzkapazitaet/), ein [Rückmeldeterminal für Fertigungsaufträge](/de/sap/rueckmeldung-fertigungsauftrag/) und die [SAP-Fehlteilliste](/de/sap/fehlteilliste/).
- **Logistik und Inventur:** [Inventurdifferenzen mit MI05](/de/sap/mi05/) und [SAP-Kanban-Signale von der Peakboard Box](/de/sap/sap-kanban/).
- **Dokumente und Zeiten:** [SAP-DMS-Dokumente anzeigen](/de/sap/sap-dms/), [in das SAP DMS hochladen](/de/sap/sap-dms-upload/), [Zeiten in SAP CATS erfassen](/de/sap/sap-cats/) und [wieder auslesen](/de/sap/sap-cats-auslesen/).
- **Lean und papierlos:** ein [automatisches Safety Cross](/de/sap/safety-cross/) und [Woutex-E-Ink-Displays mit SAP-Daten](/de/sap/woutex/).
