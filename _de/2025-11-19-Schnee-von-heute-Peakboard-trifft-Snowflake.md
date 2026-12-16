---
title: "Snowflake mit Peakboard verbinden"
description: "Snowflake mit Peakboard verbinden: Wir installieren den ODBC-Treiber, bauen den Verbindungsstring und lesen und schreiben eine Tabelle aus Peakboard."
date: 2025-11-19 03:00:00 +0200
en_url: /data-integration/bi/snowflake/
tags: bi 
image: /assets/2025-11-19/title.png
image_landscape: /assets/2025-11-19/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Snowflake-ODBC-Treiber herunterladen (Englisch)
    url: https://www.snowflake.com/en/developers/downloads/odbc/
  - name: Snowflake-Dokumentation zum Download des ODBC-Treibers (Englisch)
    url: https://docs.snowflake.com/en/developer-guide/odbc/odbc-download
  - name: SAP Hana trifft Peakboard - ODBC-Integration Schritt für Schritt meistern
    url: /de/sap/sap-hana-odbc/
downloads:
  - name: Snowflake.pbmx
    url: /assets/2025-11-19/Snowflake.pbmx
redirect_from:
  - /de/Schnee-von-heute-Peakboard-trifft-Snowflake.html
permalink: /de/datenintegration/bi/snowflake/
---
Peakboard verbindet sich mit dem Cloud-Data-Warehouse Snowflake über den ODBC-Treiber von Snowflake und seine ODBC-Datenquelle, die Tabellen liest und auch Daten zurückschreibt. In diesem Artikel installieren wir den Treiber, richten in Snowflake eine Beispieldatenbank ein, bauen den Verbindungsstring und lesen und schreiben Daten aus einer Peakboard-Anwendung. Weitere Datenbanken liegen in unserem Ordner [BI und Datenbanken](/de/datenintegration/bi/).

In den letzten Jahren hat sich [Snowflake](https://www.snowflake.com/) zu einem der weltweit führenden Anbieter für Cloud-Data-Warehousing und BI-Backends entwickelt. Snowflake vereint Flexibilität, Governance und eine beeindruckende Elastizität in einer einzigen Plattform - und bleibt dabei auch für neue Teams erstaunlich zugänglich.

In diesem Artikel zeigen wir, wie sich eine Peakboard-Anwendung über einen ODBC-Treiber mit einer Snowflake-Datenbank verbinden lässt. (Es gibt allerdings auch noch andere Möglichkeiten, eine Verbindung zu Snowflake herzustellen.)

Snowflake bietet eine JSON-basierte REST API und eine ganze Palette sprachspezifischer Konnektoren. Die [Dokumentation zur REST API](https://docs.snowflake.com/en/developer-guide/snowflake-rest-api/snowflake-rest-api) liefert mehr Details und hilft dabei, die verschiedenen Schnittstellen zu vergleichen und die für die jeweilige Anwendung passende zu finden.

## Den ODBC-Treiber installieren

Im ersten Schritt laden wir den [ODBC-Treiber für Windows](https://www.snowflake.com/en/developers/downloads/odbc/) herunter (die [Dokumentation zum Download des ODBC-Treibers](https://docs.snowflake.com/en/developer-guide/odbc/odbc-download) ist dabei eine Lektüre wert). Nach dem Download installieren wir den Treiber auf **zwei Rechnern**:
* Dem Rechner mit dem Peakboard Designer. Auf diesem Rechner bauen wir die Peakboard-Anwendung.
* Der Peakboard Box bzw. der Peakboard-BYOD-Instanz. Auf diesem Rechner läuft später die Peakboard-Anwendung.

Den [ODBC-Einrichtungsprozess für Peakboard](/de/sap/sap-hana-odbc/) haben wir bereits in einem früheren Artikel erklärt. Dort steht die vollständige Schritt-für-Schritt-Anleitung.

Bei der Installation ist darauf zu achten, die passende Architektur (32 oder 64 Bit) für die Peakboard-Runtime zu wählen. Außerdem sollte der Treiber immer aktuell gehalten werden - Snowflake veröffentlicht regelmäßig neue Treiber mit Sicherheitspatches und Performance-Verbesserungen.

## Die Snowflake-Datenbank einrichten

Im Snowflake-Backend legen wir von Hand eine neue Tabelle namens `ACLOG` an, die unsere Beispielanwendung verwenden wird:
![Snowflake Database Explorer mit Tabelle DISMANTLEDB.PUBLIC.ACLOG, definiert mit TS, TEMPERATURE und COOLING für Peakboard](/assets/2025-11-19/snowflake-temperature-table-sample.png)

Die Tabelle enthält Zeitreihendaten einer Klimaanlage. Sie hat folgende Spalten:
* `TS`, den Zeitstempel.
* `TEMPERATURE`, die Temperatur.
* `COOLING`, einen booleschen Wert, der angibt, ob die Klimaanlage gerade kühlt.

Die Idee für diese Anwendung stammt aus einem OPC-UA-Artikel von vor zwei Jahren darüber, [wie man eine Klimaanlage per OPC UA anbindet](/de/opc-ua/opc-ua-testserver/).

Für produktive Workloads würde man die Tabelle typischerweise über ein automatisiertes Deployment-Skript anlegen, passende Clustering Keys definieren und die Time-Travel-Aufbewahrung aktivieren, um Rollbacks und Audits abzusichern.

## Den Connection String erstellen

Für die Verbindung zu unserer Snowflake-Datenbank brauchen wir einen Connection String. Das ist der Connection String, den wir für unsere Datenbank verwenden:

{% highlight text %}
Driver=SnowflakeDSIIDriver; Server=VAAHZZD-XF03787.snowflakecomputing.com; UID=zuteilungsreif; PWD=supersecret; Warehouse=COMPUTE_WH; Database=DISMANTLEDB; Schema=PUBLIC; Role=SYSADMIN;
{% endhighlight %}

Unser Connection String kann als Vorlage dienen; Server, UID usw. werden einfach durch die eigenen Werte ersetzt. Weitere Details stehen in der offiziellen [Dokumentation der ODBC-Verbindungsparameter](https://docs.snowflake.com/en/developer-guide/odbc/odbc-parameters). Dort ist auch beschrieben, wie sich zusätzliche Einstellungen wie `Authenticator=externalbrowser` oder `Tracing=6` zur Fehlersuche ergänzen lassen. Die Dokumentation leistet gute Dienste, es lohnt sich also, sie beim Konfigurieren des Treibers und beim Dokumentieren des Setups offen zu halten.

## Die ODBC-Datenquelle erstellen

Damit ist der schwierige Teil geschafft. Als Nächstes fügen wir im Peakboard Designer eine neue ODBC-Datenquelle hinzu:

![Peakboard-Dialog Add ODBC data für MySnowflakeACLog mit Verbindungszeichenfolge SnowflakeDSIIDriver und Vorschau von ACLOG](/assets/2025-11-19/snowflake-odbc-connection-setup.png)

In das Feld **Connection string** tragen wir unseren Connection String ein.

In das Feld **Statement** tragen wir ein SQL-Statement ein, das festlegt, welche Daten wir aus unserer Snowflake-Datenbank holen wollen. Wir verwenden dieses:
```sql
select * from DISMANTLEDB.PUBLIC.ACLOG
```

Es liest alle Spalten der Tabelle `ACLOG` in der Datenbank `DISMANTLEDB`.

Beim Schreiben eigener SQL-Statements ist auf den richtigen Namespace für die gewünschten Tabellen zu achten. Unser Connection String enthält bereits ein Standardschema. Streng genommen brauchen wir im SQL-Statement also keinen vollqualifizierten Namen - solange wir nicht auf Tabellen außerhalb des Standard-Namespace zugreifen müssen:
```sql
select * from ACLOG
```

Sollen Tabellen aus anderen Schemas gejoint werden, stellt man ihnen den Datenbanknamen voran oder passt das Standardschema im Connection String an. Außerdem sollte geprüft werden, ob die zugewiesene Snowflake-Rolle die nötigen Berechtigungen hat.

## Daten in eine Snowflake-Datenbank schreiben

Große Datenmengen effizient hochzuladen ist ein Alleinstellungsmerkmal der Snowflake-Datenbank. Üblicherweise werden die Daten als CSV-Datei in einen Datenspeicher (zum Beispiel Azure Blob Storage) hochgeladen. Von dort wird die CSV-Datei dann in die Snowflake-Datenbank geladen. Ausgelöst wird dieser Vorgang in der Regel über [REST-API-Aufrufe](https://docs.snowflake.com/en/developer-guide/snowflake-rest-api/snowflake-rest-api).

In unserem Beispiel gehen wir allerdings einen anderen Weg. Wir verwenden ein SQL-`INSERT`-Statement und verlassen uns auf die automatische Transaktionsverwaltung von Snowflake, die die Daten konsistent hält. Das ist weniger effizient, aber einfacher umzusetzen und hält den Prozess auch für kleinere Teams beherrschbar. Und solange die eingefügte Datenmenge nicht riesig ist, ist es sehr zuverlässig.

So könnte ein `INSERT`-Statement zum Beispiel aussehen:

{% highlight sql %}
INSERT INTO DISMANTLEDB.PUBLIC.ACLOG (TS, Temperature, Cooling)
VALUES    ('2025-07-03 15:15:01', 27.5, False);
{% endhighlight %}

Und hier die Statement-Vorlage mit Platzhaltern, die wir im Peakboard Designer verwenden können:
{% highlight sql %}
INSERT INTO DISMANTLEDB.PUBLIC.ACLOG (TS, Temperature, Cooling)
VALUES    ('#[TS]#', #[Temperature]#, #[Cooling]#);
{% endhighlight %}

Der folgende Screenshot zeigt, wie wir das SQL-Statement ausführen und die Platzhalter mit einem Building Block mit echten Werten füllen:

![Peakboard-Building-Block Run SQL query auf der ODBC-Verbindung fügt in ACLOG TS, Temperature 23.8 und Cooling TRUE ein](/assets/2025-11-19/snowflake-sql-insert-building-block.png)

Der Ablauf lässt sich noch verbessern, etwa durch eine vorgeschaltete Validierung, die doppelte Zeitstempel erkennt, oder indem die Ausführung in einen einfachen Retry-Block gepackt wird, um mit vorübergehenden Verbindungsproblemen umzugehen (vor allem, wenn die Peakboard Box in Netzwerken mit schwankender Bandbreite läuft).


## Ergebnis und Fazit

Wir haben gesehen, wie einfach sich per ODBC auf eine Snowflake-Datenbank zugreifen lässt, lesend wie schreibend. Für das Hochladen von Daten gilt: Solange der Durchsatz nicht übermäßig groß ist, sind SQL-`INSERT`-Statements deutlich einfacher als der klassische Weg über eine dateibasierte Schnittstelle.

Wichtig ist außerdem, die Zugangsdaten im Connection String abzusichern, die Warehouse-Nutzung im Blick zu behalten, um unerwartete Kosten zu vermeiden, und über Snowflake-Rollen den Zugriff auf genau die Tabellen zu beschränken, die die Peakboard-Anwendung benötigt.
