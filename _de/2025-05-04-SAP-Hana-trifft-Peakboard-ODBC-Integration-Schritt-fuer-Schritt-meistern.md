---
title: "SAP-HANA-ODBC-Verbindung für Peakboard einrichten"
description: "SAP HANA über ODBC mit dem Treiber HDBODBC: Wir installieren den HANA-Client, bauen den Connection String und lesen und schreiben HANA-Daten in Peakboard."
date: 2025-05-04 03:00:00 +0200
en_url: /sap/sap-hana-odbc/
tags: sap bi
image: /assets/2025-05-04/title.png
image_landscape: /assets/2025-05-04/title_landscape.png
bg_alternative: true
read_more_links:
  - name: SAP HANA Client-Tools herunterladen (Englisch)
    url: https://tools.hana.ondemand.com/#hanatools
downloads:
  - name: SAPHanaTest.pbmx
    url: /assets/2025-05-04/SAPHanaTest.pbmx
  - name: warehousetable.txt
    url: /assets/2025-05-04/warehousetable.txt
redirect_from:
  - /de/SAP-Hana-trifft-Peakboard-ODBC-Integration-Schritt-fuer-Schritt-meistern.html
permalink: /de/sap/sap-hana-odbc/
---

Eine SAP-HANA-ODBC-Verbindung nutzt den ODBC-Treiber `HDBODBC` aus dem SAP-HANA-Client und einen Connection String mit SQL-Endpunkt, Benutzer und Passwort. In diesem Artikel installieren wir den Treiber und lesen und schreiben eine SAP-HANA-Datenbank auf der SAP BTP mit der ODBC-Datenquelle von Peakboard.

2011 brachte SAP mit SAP Hana eine völlig neue Art von Datenbank auf den Markt. Sie sollte SQL Server, Oracle und Informix als bevorzugtes Datenbank-Backend für SAP-Systeme ablösen. Heute, mehr als ein Jahrzehnt später, ist ein SAP-System mit etwas anderem als Hana kaum noch vorstellbar.

Hana lässt sich aber auch "direkt" als ganz normale Datenbank nutzen, außerhalb des SAP-Kontexts. In diesem Artikel zeigen wir, wie eine Peakboard-Anwendung aus SAP-Hana-Datenbanken liest und in sie schreibt.

## Den Endpunkt unserer SAP-Hana-Datenbank ermitteln

Für diesen Artikel verwenden wir eine Hana-Instanz, die auf SAP BTP gehostet ist, einem Cloud-Service von SAP. Für Hana-Instanzen, die woanders laufen (z. B. AWS, Azure, on-prem), sind die Schritte identisch. Nur der SQL-Endpunkt ist ein anderer.

Der folgende Screenshot zeigt unsere Hana-Instanz, wie sie im Hana-Administrations-Dashboard erscheint. Um [den SQL-Endpunkt](https://help.sap.com/docs/hana-cloud-data-lake/interactive-sql-dbisql-context-sensitive-help-for-data-lake-relational-engine/get-sap-hana-database-connection-properties) unserer Datenbank zu ermitteln, gehen wir so vor:
1. Wir öffnen das Kontextmenü unseres Endpunkts.
2. Wir wählen **Copy SQL Endpoint**.

![SAP HANA Cloud Central mit laufender Instanz dismantlehana und dem Kontextmenüeintrag Copy SQL Endpoint für Peakboard-ODBC](/assets/2025-05-04/010.png)

## Client-Tools einrichten

Für den Zugriff auf die Datenbank verwenden wir den ODBC-Treiber von Hana. Installiert wird er so:

1. Wir laden die [64-Bit-Binaries für Windows](https://tools.hana.ondemand.com/#hanatools) herunter.
2. Wir entpacken die Datei.
3. Wir starten `dbinst.exe`, um alle nötigen Client-Bibliotheken zu installieren, darunter auch den ODBC-Treiber.

![SAP HANA Cloud Central mit laufender Instanz dismantlehana und dem Kontextmenüeintrag Copy SQL Endpoint für Peakboard-ODBC](/assets/2025-05-04/010.png)

## Eine ODBC-Datenquelle hinzufügen

Um den Hana-ODBC-Treiber im Peakboard Designer zu nutzen, legen wir eine neue ODBC-Datenquelle an. Sie erwartet zwei Strings:
* "Connection string", der der Datenquelle sagt, wie sie sich mit unserer Datenbank verbindet.
* "Statement", die SQL-Anweisung, die gegen die Datenbank ausgeführt wird.

### Connection String
Der Connection String besteht aus diesen Teilen:

- `DRIVERS`, der technische Name des ODBC-Treibers.
- `SERVERNODE`, der SQL-Endpunkt, den wir vorhin kopiert haben.
- `UID`, der Benutzername für die Datenbank.
- `PWD`, das Passwort für die Datenbank.

Ein Beispiel für einen Connection String:

{% highlight text %}
DRIVER={HDBODBC};SERVERNODE=f0dfd2cf-d606-4bef-b9ac-8d7baebccb11.hana.trial-us10.hanacloud.ondemand.com:443;UID=DBADMIN;PWD=MyDirtySecret;
{% endhighlight %}

### SQL-Anweisung

Für unser Beispiel greifen wir auf eine Demotabelle mit einigen Bestandsinformationen zu. Wer das Beispiel nachbauen und die Demotabelle selbst anlegen möchte, kann diese [SQL-Anweisungen](/assets/2025-05-04/warehousetable.txt) verwenden.

Um die Daten aus der Tabelle zu holen, verwenden wir diese SQL-Anweisung:
{% highlight sql %}
select * from stock_information
{% endhighlight %}

![Peakboard-ODBC-Datenquelle SAPHanaDBStockInfo mit HDBODBC-Verbindungszeichenfolge, Abfrage auf stock_information und Vorschau](/assets/2025-05-04/030.png)

## Den ODBC-Treiber auf der Peakboard Box installieren

Damit unsere Anwendung auch auf einer Peakboard Box funktioniert, installieren wir den ODBC-Treiber auf der Box:

1. Die Installations-Binaries in den Freigabeordner `\\{Boxname}\Share` kopieren (dafür sind Admin-Anmeldedaten nötig).
2. Die Binaries entpacken.
3. Eine PowerShell-Sitzung starten und sich mit der Box verbinden, wie in [diesem Artikel](/de/administration/fernwartung/powershell-remote-desktop/) beschrieben.
4. In der PowerShell-Sitzung `\\{Boxname}\Share\dbinst.exe` ausführen.

## Ergebnis und Fazit

Mit ODBC lässt sich unkompliziert auf Datenbanken zugreifen, die Peakboard nicht nativ unterstützt. Den richtigen Connection String zu finden, kann manchmal etwas knifflig sein. Ganz wichtig ist, den ODBC-Treiber auch auf der Box zu installieren. Sonst lässt sich die Peakboard-Anwendung dort nicht richtig laden.

Dieser Screenshot zeigt unsere Demoanwendung, die direkt auf einer Box läuft:

![Peakboard-Box-App My SAP Hana Warehouse mit den Produkten P1001 bis P1010 samt Lieferant, Menge, Preis und letzter Bewegung](/assets/2025-05-04/040.png)
