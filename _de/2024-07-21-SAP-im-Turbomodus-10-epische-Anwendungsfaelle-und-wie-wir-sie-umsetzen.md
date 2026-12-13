---
title: "SAP-Anwendungsfälle in der Fertigung mit Peakboard"
description: "Zehn SAP-Anwendungsfälle mit Peakboard, vom Auslieferungsmonitor über Rückmeldungen und Transportaufträge bis zur Inventur, mit den SAP-Objekten dahinter."
date: 2024-07-21 12:00:00 +0200
en_url: /sap/use-cases/
tags: sap
image: /assets/2024-07-21/title.png
read_more_links:
  - name: SAP-Fertigung zerlegt - Die Kapazität eines Arbeitsplatzes ermitteln
    url: /de/sap/arbeitsplatzkapazitaet/
  - name: Den perfekten RFC-Funktionsbaustein für Peakboard bauen
    url: /de/sap/rfc-funktionsbaustein/
  - name: SAP-Fertigung zerlegt - Die nächsten Aufträge eines Arbeitsplatzes mit der Transaktion COOIS in Peakboard abrufen
    url: /de/sap/coois/
redirect_from:
  - /de/SAP-im-Turbomodus-10-epische-Anwendungsfaelle-und-wie-wir-sie-umsetzen.html
permalink: /de/sap/anwendungsfaelle/
---

Die häufigsten SAP-Anwendungsfälle mit Peakboard sind Monitore und Terminals in Fertigung und Lager, etwa ein Monitor für Auslieferungen, Rückmeldungen zu Fertigungsaufträgen, Transportaufträge, Qualitätsmeldungen und Inventuren. In diesem Artikel stellen wir zehn SAP-Anwendungsfälle vor und erklären, welche SAP-Objekte jeder davon nutzt.

Neben dem SQL Server ist SAP die meistgenutzte Datenquelle in Peakboard-Anwendungen. Auf diesem Blog gibt es bereits zahlreiche [SAP-Artikel](/de/sap/).
In diesem Artikel stellen wir die 10 häufigsten Anwendungsfälle für die SAP-Datenquelle vor und skizzieren kurz, wie sie sich umsetzen lassen. Natürlich passt nicht jedes Beispiel in dieser Liste genau zum jeweiligen Bedarf. In den meisten Fällen sind sie aber ein guter Ausgangspunkt oder eine Inspiration für eigene, individuelle Anwendungen.

## 1. Monitor für Auslieferungen

Die Überwachung von Auslieferungen ist ein sehr verbreiteter und einfacher Anwendungsfall für Peakboard. Die Anwendung lädt alle aktiven Lieferungen samt Positionen herunter und verdichtet sie nach Versandstelle, Lagernummer oder Lagerort. So lässt sich typischerweise die Frage beantworten: "Wo stehen wir, und wo sollten wir stehen?" Ein Beispiel für diesen Anwendungsfall ist das Template [Area coordination in the warehouse](https://templates.peakboard.com/Warehouse-Management-Areas-Coordination-With-SAP/en).

Für das technische Backend gibt es mehrere Möglichkeiten:

1. Die Tabellen **LIKP** und **LIPS** werden direkt über den XQL-Befehl für Table Select in Peakboard heruntergeladen.
2. Wir legen einen Z-Funktionsbaustein an und überlassen Join, Aggregation und Selektion der Daten der SAP-Seite. Das ist der anspruchsvollere Ansatz. Mehr dazu in [Den perfekten RFC-Funktionsbaustein für Peakboard bauen](/de/sap/rfc-funktionsbaustein/).
3. Wir legen in der Transaktion **SQ01** ein SAP Query an, das die Lieferinformationen selektiert. Mehr dazu in [Spaß mit SAP Queries](/de/sap/sap-query/).

## 2. Monitor für Arbeitsplatzkapazität und -status

Der häufigste Anwendungsfall in einer SAP-Produktionsumgebung ist, die Kapazität und Auslastung eines oder mehrerer Arbeitsplätze zu ermitteln und anzuzeigen.
Leider gibt es keinen Standard-BAPI, der die Kapazität eines Arbeitsplatzes ermittelt. Es gibt allerdings einen Funktionsbaustein für den internen Gebrauch. Am einfachsten ist es daher, diesen internen Baustein in einen RFC-fähigen Funktionsbaustein zu verpacken. Mehr dazu in [Die Kapazität eines Arbeitsplatzes ermitteln](/de/sap/arbeitsplatzkapazitaet/).

Die Auslastung korrekt zu ermitteln, ist sehr knifflig. Als SAP-Anwender würde man mit den **COOIS**-Transaktionen alle Fertigungsaufträge für einen bestimmten Arbeitsplatz in einem bestimmten Zeitraum auflisten.
Mehr dazu in [Die nächsten Aufträge eines Arbeitsplatzes abrufen](/de/sap/coois/).
Sobald alle nötigen Vorgänge und die Gesamtkapazität vorliegen, ist die Auslastung leicht zu berechnen.

## 3. Rückmeldung von Fertigungsaufträgen

Einen Fertigungsauftrag zurückzumelden, heißt nicht unbedingt, ihn abzuschließen. Genauso wichtig ist es, regelmäßig den Fortschritt des Auftrags zu melden - in Bezug auf Personal- und Maschinenzeit, aber auch auf die aktuelle Menge der gefertigten Teile (normalerweise Gutmenge, Ausschuss und Ausbeute).

SAP bietet mit **BAPI_PRODORDCONF_GET_TT_PROP** einen praktischen Standard-Funktionsbaustein, der alle möglichen Rückmeldeaktivitäten abdeckt.
Die eigentliche Rückmeldung kann von einer Person oder automatisch von der Maschine kommen. Mehr dazu in [Ein Rückmeldeterminal für Fertigungsaufträge ganz ohne Code](/de/sap/rueckmeldung-fertigungsauftrag/).

Es kann sinnvoll sein, die Rückmeldung zuerst in einer Datenbank oder im Peakboard Hub zu speichern, bevor sie an SAP übertragen wird. Das macht das System robuster gegenüber SAP-Ausfällen oder anderen IT-Problemen, sodass die Produktion nicht stillsteht, wenn eine Rückmeldung nicht sofort verarbeitet werden kann.

## 4. Monitor für Transportaufträge

Transportaufträge sind Objekte im SAP-Modul Logistics Execution (LE) bzw. Warehouse Management (WM). Die zugehörige Transaktion zum Anlegen ist **LT03**.

Die Daten rund um Transportaufträge werden häufig an Arbeitsstationen für automatische Fördertechnik oder automatische Hochregallager angezeigt. Oft sehen wir, dass dabei Maschinen- oder Sensordaten mit den Transportaufträgen kombiniert werden. Dasselbe gilt für den Einsatz von Barcodescannern. Beides ist möglich - nicht nur zur Anzeige des Auftrags, sondern auch für dynamische Interaktionen durch den Anwender.

Für die Anzeige der Aufträge können wir den Standardbaustein **BAPI_WHSE_TO_GET_LIST** nutzen, um die Schlüssel abzufragen, und anschließend **BAPI_WHSE_TO_GET_DETAIL**, um die Details zu holen. Wird es zu mühsam, das auf so viele Aufrufe aufzuteilen (weil viele Aufträge in der Listenübersicht stehen), ist es sinnvoll, eine Z-Funktion zu bauen, die die Tabellen **LTBK** (Köpfe) und **LTBP** (Positionen) direkt liest und eine einzige Tabelle an Peakboard zurückgibt. Die Situation ähnelt stark dem Anwendungsfall der Auslieferungen unter Nummer 1.

## 5. Qualitätsmeldungen

Qualitätsmeldungen entstehen in vielen Situationen. Für Peakboard-Anwendungen gibt es drei typische Anwendungsfälle:
1. Fehlermeldung 1: Das gefertigte Teil weist im Produktionsprozess Fehler auf. Die Fehler können nicht innerhalb des Prozesses behoben werden, sonst käme der Prozess zum Stillstand. Das kann während der Produktion oder während des Prüfschritts passieren.
2. Fehlermeldung 2: Das in der Produktion verwendete Material weist Fehler auf, die bisher unentdeckt geblieben sind. In der Regel muss das gesamte Material sofort gesperrt werden, damit andere Produktionseinheiten es nicht verwenden, und es sind weitere Schritte nötig.
3. Meldung von Vorfällen in Arbeitsschutz, Gesundheit und Umwelt: Vorfälle, die Gesundheit, Sicherheit oder Umwelt betreffen, möglicherweise aufgrund von Qualitätsproblemen in Prozessen oder Materialien. Dazu gehören auch Arbeitsunfälle im Zusammenhang mit Anlagen oder Gefahrstoffen.

Beim Bau der Peakboard-Anwendung ist in der Regel keine ABAP-Entwicklung nötig, denn die Standard-BAPIs **BAPI_QUALNOT_CREATE**, **BAPI_QUALNOT_SAVE** und **BAPI_QUALNOT_CHANGE** können die Meldungen an SAP übertragen.

## 6. Verpacken einer Lieferung

In einem typischen Auslieferungsprozess wird die Lieferung nach dem Kommissionieren der Ware verpackt. Im SAP-Standard kommen dafür die Transaktionen **VL01** und **VL02N** zum Einsatz. Je nach Anwendungsfall kann es nötig sein, zusätzliche Informationen an SAP zu übertragen, zum Beispiel die Größe des verwendeten Packmittels.

Zu den am häufigsten genutzten BAPIs gehört hier **BAPI_OUTB_DELIVERY_CHANGE**, zusammen mit **BAPI_HU_CREATE** und **BAPI_HU_PACK**. Wir sehen aber auch viele eigene Funktionsbausteine, weil dieser Prozess meist kundenspezifisch abläuft.

In einem noch anspruchsvolleren Anwendungsfall können wir die Peakboard-Anwendung um eine Kamera ergänzen. Die Kamera kann die verpackte Ware gegenprüfen oder systematisch ein Foto der Ware im Paket aufnehmen und speichern, um Inhalt und Verpackungsweise zu dokumentieren.

## 7. Technische Zeichnungen und andere Dokumente

Peakboard konzentriert sich in der Regel darauf, dem Anwender ein Dashboard zum Ansehen und Interagieren zu bieten. Das Hauptziel von Peakboard-Anwendungen ist also, alle nötigen Informationen zum Anwender zu bringen. Meist handelt es sich dabei um strukturierte Daten. Es gibt aber einige Anwendungsfälle, in denen Dokumente im Spiel sind - typischerweise technische Zeichnungen oder Dokumente mit zusätzlichen Anweisungen zu bestimmten Prozessen.

Zwei Situationen sind besonders häufig:

* Montageanleitungen für Anwender, die Montagetätigkeiten ausführen.
* Prüfanweisungen für Anwender, die Qualitätsprüfungen durchführen.

Die Dokumente werden in SAP über die Transaktionen **CV0XX** (Dokumentinfosatz) verwaltet. Der Dokumentinfosatz verweist in der Regel auf die Originalquelle des Dokuments, das hängt aber vom zugrunde liegenden Dokumentenmanagementsystem (DMS) ab.

Meist ist das einfach ein HTTP-Endpunkt, der sich direkt in Peakboard nutzen lässt, ähnlich wie beim Herunterladen eines Dokuments aus SharePoint. Dieses Muster beschreiben wir in [Technische Zeichnungen in einer SharePoint-Dokumentbibliothek ablegen](/de/SharePoint-zerlegt-Technische-Zeichnungen-in-einer-Dokumentbibliothek-ablegen-und-dynamisch-in-Peakboard-laden.html).

## 8. Monitor für Verladetore
Beim Versand von Auslieferungspaketen werden Paletten je nach Spediteur oft über verschiedene Verladetore auf Lkw verladen. Läuft das falsch, kann das sehr ärgerliche Probleme verursachen.

Es gibt eine einfache Variante eines Verladetor-Monitors, die nur Zielregion, Spediteur und alles Weitere anzeigt, was dem Verlader hilft zu prüfen, ob sein Paket auf den Lkw hinter dem Verladetor gehört (siehe [Your dashboard for truck loading](https://templates.peakboard.com/Overview-Truck-Loading/en)).

Die anspruchsvollere Variante nutzt zusätzliche Hardware, die mit der Peakboard-Anwendung verbunden ist, um den Prozess aktiv gegenzuprüfen, zum Beispiel einen Barcodescanner oder ein RFID-Lesegerät. Die Peakboard-Anwendung kann dann direkt prüfen und an SAP zurückmelden, dass die Auslieferung auf den Lkw verladen wurde.

## 9. Inventur
Die Peakboard-Anwendung läuft hier meist auf einem mobilen Gerät und ersetzt die gedruckte Inventurliste. Am häufigsten kommen dafür standardisierte BAPIs wie **BAPI_MATPHYSINV_GETITEMS** und **BAPI_MATPHYSINV_CHANGECOUNT** zum Einsatz. Der gesamte Prozess wird in der Regel über die **MI0X**-Transaktionen gesteuert und kann ganz oder teilweise von der Peakboard-Anwendung übernommen werden.

## 10. Maschinendaten aus OPC UA und SPS erfassen
Maschinendaten werden erfasst und an SAP übertragen (meist an SAP MES oder SAP PP, aber nicht nur). Auf der Peakboard-Seite gibt es dafür die typischen Maschinenschnittstellen wie OPC UA und native Verbindungen zur SPS (Siemens, Beckhoff, Rockwell usw.).

Typische Werte sind der Maschinenstatus (Nutzungszeit, Fehlercodes), die Taktzeit und natürlich Gut- und Ausschussmenge. Je nach Daten und Verwendung kann es sinnvoll sein, sie direkt in Echtzeit zu übertragen, oder sie zunächst in einer lokalen Datenbank des Peakboard Hub zu speichern und asynchron zu übertragen. Da dieser Prozess stark individuell ist, wird er auf SAP-Seite meist über eigene Z-Funktionsbausteine umgesetzt.
