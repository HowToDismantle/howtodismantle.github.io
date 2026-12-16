---
title: "COOIS in SAP erklärt und in einer Peakboard-Anwendung gezeigt"
seo_title: "COOIS in SAP erklärt und in einer Peakboard-App gezeigt"
description: "COOIS in SAP listet Fertigungsaufträge und Vorgänge. Wir führen den Report PPIO_ENTRY aus Peakboard aus und zeigen die nächsten Aufträge am Arbeitsplatz."
date: 2024-01-03 00:00:00 +0200
en_url: /sap/coois/
tags: sap
image: /assets/2024-01-03/title.png
read_more_links:
  - name: SAP-Fertigung zerlegt - Die Kapazität eines Arbeitsplatzes ermitteln
    url: /de/sap/arbeitsplatzkapazitaet/
  - name: Das SAP-System fit für die Ausführung von Reports machen
    url: /de/sap/reports-ausfuehren/
  - name: BAPI_PRODORD_GET_DETAIL zerlegt - Details zu Fertigungsaufträgen aus SAP lesen
    url: /de/sap/bapi-prodord-get-detail/
downloads:
  - name: SAPWorkplaceOperations.pbmx
    url: /assets/2024-01-03/SAPWorkplaceOperations.pbmx
redirect_from:
  - /de/SAP-Fertigung-zerlegt-Die-naechsten-Auftraege-eines-Arbeitsplatzes-mit-der-Transaktion-COOIS-in-Peakboard-abrufen.html
permalink: /de/sap/coois/
---

COOIS ist das Auftragsinformationssystem für Fertigungsaufträge in SAP, die Standard-Transaktion, um Aufträge und Vorgänge mit vielen Selektionsoptionen aufzulisten; dahinter steht der Report `PPIO_ENTRY`. In diesem Artikel führen wir diesen Report aus Peakboard aus und zeigen die nächsten Aufträge eines Arbeitsplatzes an.

In einem anderen Artikel ging es darum, [wie wir die Kapazität eines Arbeitsplatzes ermitteln](/de/sap/arbeitsplatzkapazitaet/). Dieser Artikel behandelt einen gängigen Weg, die Aufträge eines Arbeitsplatzes aufzulisten oder zu verarbeiten.

Um die Aufträge zu bekommen, verwenden wir die Daten der Transaktion COOIS. Technisch gesehen führen wir den Report aus, der hinter der Transaktion COOIS steckt. Dieser Report heißt `PPIO_ENTRY`.

Vom Transaktionsnamen zum Namen des Reports kommen wir ganz einfach: Wir rufen die Transaktion auf, öffnen das Menü System -> Status und suchen das Textfeld `program`. Darin steht der Name des Reports. Bei der Transaktion COOIS steht dort `PPIO_ENTRY`.

Damit sich ein Report in Peakboard ausführen lässt, ist eine kleine Installation auf der SAP-Seite nötig. Alle Details dazu stehen in [diesem Artikel](/de/sap/reports-ausfuehren/).

## COOIS verstehen

COOIS ist die wichtigste Reporting-Transaktion, um sich einen Überblick über alle Fertigungsdaten zu verschaffen. Es gibt Optionen, um Fertigungsdaten auf verschiedenen Ebenen zu selektieren (Kopf, Material, Vorgänge usw.).

Die Selektionsoptionen und das Selektionsbild können sich je nach SAP-Release unterscheiden. Dieser Artikel verwendet die COOIS-Transaktion aus S4/HANA 2019, die im eigenen SAP-System durchaus anders aussehen kann. Das spielt aber keine Rolle, denn das hier erklärte Grundprinzip ist bei allen gängigen SAP-Releases der letzten Jahre gleich.

Nehmen wir an, uns interessieren die Vorgänge eines bestimmten Arbeitsplatzes. Wir füllen also das Selektionsbild mit dem gewünschten Werk und Arbeitsplatz aus. Außerdem schränken wir die Vorgänge auf "nicht rückgemeldet" und "teilrückgemeldet" ein.

Welche Statuswerte hier zu wählen sind, hängt stark vom Customizing des SAP-Fertigungsmoduls ab. Die Werte im Screenshot gelten nur für genau dieses SAP-System.

Außerdem müssen wir uns um das Layout kümmern. Das Layout legt fest, welche Spalten selektiert werden. Unter Umständen ist es sinnvoll, ein eigenes Layout nur für die Verwendung mit Peakboard anzulegen. Alle Spalten, die wir später in der Anwendung brauchen, sollten darin enthalten sein.

![SAP COOIS Production Order Information System für Peakboard mit Liste Order Headers, Layout 000000000002 und Werk 1710](/assets/2024-01-03/010.png)

![COOIS-Selektion auf Vorgangsebene für Peakboard mit Arbeitsplatz Z_ASM3 und leeren Feldern für Werk und Statusprofil](/assets/2024-01-03/015.png)

Probieren wir die Selektion aus und prüfen das Ergebnis.

Am Rande: Es kann nötig sein, *nach* der Selektion zusätzliche Filter auf das Ergebnis anzuwenden. In diesem Fall müssen die Filter zusammen mit dem Layout gesichert werden. Anschließend muss das Layout im Selektionsbild angegeben werden.

![COOIS-Ergebnis Order Info System Order Headers für Peakboard mit drei YBM1-Aufträgen für Material MZ-FG-C990 in Werk 1710](/assets/2024-01-03/020.png)

Nachdem wir das Ergebnis geprüft haben, gehen wir zurück zur Selektion und sichern sie als Variante. Bewährt hat sich, den Arbeitsplatz aus der Selektion in den Namen der Variante aufzunehmen.

![COOIS-Selektionsbild für Peakboard mit hervorgehobener Schaltfläche Save as Variant über der Liste Order Headers](/assets/2024-01-03/030.png)

![SAP-Variantendialog mit Variantenname und Beschreibung PB_Z_ASM3 für die COOIS-Selektion der Peakboard-Datenquelle](/assets/2024-01-03/035.png)

## Den Report aus Peakboard aufrufen

Im Peakboard Designer legen wir eine weitere SAP-Datenquelle an und hinterlegen das folgende XQL. Es führt den Report `PPIO_ENTRY` mit der eben angelegten Variante `PB_Z_ASM3` aus.

{% highlight sql %}
EXECUTE REPORT 'PPIO_ENTRY' USING 'PB_Z_ASM3'
{% endhighlight %}

Der folgende Screenshot zeigt die Datenquelle zusammen mit der Vorschau. Das Ergebnis sollte mit dem übereinstimmen, was wir vorher direkt in der Transaktion COOIS geprüft haben.

Hinweis: Die Namen der Reportspalten sind sprachabhängig. Wenn wir also die Anmeldesprache ändern, ändern sich auch die Spaltennamen, und sämtliche Metadaten geraten durcheinander.

![Peakboard-SAP-Datenquelle führt EXECUTE REPORT PPIO_ENTRY USING PB_Z_ASM3 aus, die Vorschau zeigt drei Fertigungsaufträge](/assets/2024-01-03/040.png)

## Endergebnis

Mit einem normalen Tabellen-Control, angepassten Spaltenbreiten, Formaten und Spaltennamen entsteht ganz einfach eine schicke Tabelle mit den Vorgängen des Arbeitsplatzes. Diese Screenshots zeigen die Tabelle im Designer und zur Laufzeit.

![Peakboard-Designer-Tabelle mit Datenquelle WorkplaceOperations und dem Dialog Edit table columns für Beschriftung und Breite](/assets/2024-01-03/050.png)

![Peakboard-Tabelle zur Laufzeit, Workplace ASM_90 Bike Assembly Station, mit den nächsten Fertigungsaufträgen für MZ-FG-C990](/assets/2024-01-03/060.png)

## Weitere Hinweise

Hier noch ein paar Punkte, die es zu beachten gilt:

1. Falls die Transaktion COOIS aus irgendeinem Grund nicht ausreicht, lässt sich stattdessen auch eine Query bauen und verwenden.
2. Das in diesem Artikel beschriebene Vorgehen ist vollständig sprachabhängig. Das gilt auch für die Systemstatuswerte. Schränken wir die Vorgänge zum Beispiel auf "rückgemeldet" ein, lautet der englische Status "CNF", der deutsche dagegen "RÜC". Der Selektionswert muss also angepasst werden, wenn sich die Anmeldesprache ändert.
3. Bei der Datenselektion über Reports kommen alle Datumswerte im Format der aktuellen Sprache zurück. Das typische SAP-Datumsformat `YYYYMMDD` lässt sich hier nicht verwenden. Die Werte müssen in Peakboard in das gewünschte Format umgewandelt werden.
4. In unserem Beispiel haben wir für die Selektion die Ebene "Auftragsköpfe" gewählt. Je nach Anwendungsfall kann es sinnvoller sein, "Vorgänge" oder andere Ebenen zu wählen.
