---
title: "SAP-Kanban-Signale von der Peakboard Box auslösen"
description: "SAP-Kanban-Regelkreise schalten Behälter zwischen voll und leer. Wir lesen sie mit BAPI_KANBAN_GETLIST_ALL und setzen den Status von einer Peakboard Box aus."
date: 2026-09-07 00:00:00 +0000
en_url: /sap/sap-kanban/
tags: sap usecase
image: /assets/2026-09-07/title.png
image_header: /assets/2026-09-07/title.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um SAP
    url: /de/sap/
downloads:
  - name: SAPKanban.pbmx
    url: /assets/2026-09-07/SAPKanban.pbmx
redirect_from:
  - /de/Aus-leer-mach-voll-SAP-Kanban-Ereignisse-von-einer-Peakboard-Box-ausloesen.html
permalink: /de/sap/sap-kanban/
---

SAP Kanban steuert den Materialfluss über Regelkreise, deren Behälter zwischen voll und leer wechseln, zu sehen in der Transaktion `PKMC`; von außerhalb von SAP liest `BAPI_KANBAN_GETLIST_ALL` die Behälter, und `BAPI_KANBAN_CHANGESTATUS` setzt einen neuen Status. In diesem Artikel zeigen wir einen Regelkreis in Peakboard an und lösen SAP-Kanban-Signale von einer Peakboard Box aus.

Kanban ist eine schlanke, verbrauchsgesteuerte Methode zur Steuerung des Materialflusses in der Fertigung. Statt nach einer Prognose zu produzieren oder nachzuschieben, wird jeder Behälter (oder jede "Box") mit Teilen erst dann wieder befüllt, wenn er leer ist. Das hält die Bestände niedrig und meldet den Bedarf in Echtzeit. SAP setzt dieses Konzept über Kanban-Regelkreise um: Jeder Regelkreis legt eine feste Anzahl von Behältern fest, die ständig zwischen dem Status voll und leer wechseln, während Teile verbraucht und wieder aufgefüllt werden.

In SAP können wir einen Regelkreis und den Status seiner Behälter mit der Transaktion `PKMC` ansehen. Der Screenshot unten zeigt einen Regelkreis mit fünf Kanban-Behältern und ihrem jeweiligen Status - einige voll, einige leer. Genau diese Metadaten wollen wir in unsere Peakboard-Anwendung holen.
![SAP-Regelkreis 27 in PKMC für Material R-1330 mit fünf Kanbans, einer FULL und vier WAIT, die Daten für Peakboard](/assets/2026-09-07/sap-kanban-control-cycle-pkmc.png)

Das Ziel dieses Artikels ist zweigeteilt. Erstens wollen wir die Kanban-Metadaten - den Regelkreis und den Status jedes Behälters - aus SAP in eine Peakboard-Anwendung laden, damit wir jederzeit eine Live-Sicht auf die Behälter in der Fertigung haben. Zweitens wollen wir das Kanban-Ereignis in dem Moment an SAP zurückmelden, in dem ein Behälter leer wird, denn genau das stößt den Nachschubprozess an. Dabei muss das Erkennen eines leeren Behälters nicht von Hand passieren: Ein Sensor, der per Modbus an die Peakboard Box angeschlossen ist, kann den Leerstatus automatisch melden und dasselbe Ereignis auslösen.

Bevor wir irgendetwas davon bauen, lohnt sich ein Blick darauf, wie das Ereignis manuell ausgelöst wird. In SAP lässt sich ein Behälter mit der Transaktion `PK21` auf leer setzen, wie unten zu sehen. Genau diesen Standardschritt werden wir mit unserer Peakboard-Anwendung ersetzen - oder automatisieren.
![SAP-Transaktion PK21 Kanban Signal mit Kanban ID Number 97 und Next Status, der Schritt, den Peakboard automatisiert](/assets/2026-09-07/fire-sap-kanban-event-pk21.png)

## Die Metadaten des Regelkreises lesen

Sehen wir uns nun an, wie wir aus Peakboard auf die Metadaten eines Kanban-Regelkreises zugreifen. SAP stellt sie über den Funktionsbaustein `BAPI_KANBAN_GETLIST_ALL` bereit, der die Behälter eines Regelkreises samt ihrem aktuellen Status zurückliefert. Um das Ergebnis auf die Behälter einzugrenzen, die uns tatsächlich interessieren, identifizieren wir den Regelkreis über seinen typischen Schlüssel - das Werk und die Materialnummer - und übergeben beide als Selektionsbereiche. Das folgende XQL füllt die beiden Selektionstabellen `MATERIAL_RANGE` und `PLANT_RANGE` und liest die passenden Behälter in `KANBAN_LIST` zurück:

```sql
EXECUTE FUNCTION 'BAPI_KANBAN_GETLIST_ALL'
   EXPORTS
      MAXROWS = '0'
   TABLES
      MATERIAL_RANGE = (('SIGN','OPTION', 'MATNR_LOW'),
            ('I', 'EQ', 'R-1330')),
      PLANT_RANGE    = (('SIGN','OPTION', 'PLANT_LOW'),
            ('I', 'EQ', '3200')),
      KANBAN_LIST INTO @retval
```

Hier fragen wir SAP nach allen Behältern zum Material `R-1330` im Werk `3200`. Jeder Eintrag in `KANBAN_LIST` steht für einen Kanban-Behälter, dieser eine Aufruf liefert uns also dieselben Metadaten, die wir vorhin in `PKMC` gesehen haben - fertig zur Anzeige in unserer Peakboard-Anwendung.

In Peakboard verpacken wir dieses XQL in eine Datenquelle, die die Kanban-Metadaten direkt aus SAP liest. Der Screenshot unten zeigt die Konfiguration der Datenquelle; das Ergebnis wird in einer Styled List angezeigt, in der jede Zeile einen Kanban-Behälter und seinen Status darstellt.
![Peakboard-SAP-Datenquelle mit BAPI_KANBAN_GETLIST_ALL, gefiltert nach Material und Werk, für eine Styled List der Kanbans](/assets/2026-09-07/peakboard-kanban-metadata-datasource.png)

## Das Kanban-Ereignis auslösen

Das Lesen der Metadaten ist nur die halbe Geschichte. Der eigentliche Nutzen entsteht, wenn wir eine Statusänderung an SAP zurückschreiben; in unserem Fall die Meldung, dass ein Behälter gerade leer geworden ist. Dafür nutzen wir den Funktionsbaustein `BAPI_KANBAN_CHANGESTATUS` und übergeben den Behälter, den wir ändern wollen (`KANBANIDNUMBER`), sowie den Zielstatus (`NEXTSTATUS`). Da es sich um eine schreibende Operation handelt, folgt darauf ein `BAPI_TRANSACTION_COMMIT`, damit die Änderung in SAP auch tatsächlich gespeichert wird:

```sql
EXECUTE FUNCTION 'BAPI_KANBAN_CHANGESTATUS'
   EXPORTS
      KANBANIDNUMBER = '0000000096',
      NEXTSTATUS = '5'
   IMPORTS
      RETURN INTO @RETURN
   TABLES
      STATUSCHANGERESULT INTO @RETVAL;

EXECUTE FUNCTION 'BAPI_TRANSACTION_COMMIT'
   EXPORTS
      WAIT = 'X'
```

Auf zwei Rückgabeobjekte müssen wir achten. Die Tabelle `STATUSCHANGERESULT` enthält alle Behälter, die geändert wurden - in der Regel genau einen, da wir einen einzelnen Behälter ändern. Die Struktur `RETURN` transportiert eventuelle Fehlermeldungen aus SAP. Um Tabelle und Struktur an einer Stelle zu behandeln, legen wir eine Listenvariable namens `RETURN` an und lesen beide Objekte dort hinein. So können wir das Ergebnis der Statusänderung prüfen und bei einem Fehler entsprechend reagieren, statt das Ereignis blind auszulösen.

Der Screenshot unten zeigt diesen Aufruf eingebaut in die Peakboard-Anwendung. Wählt ein Werker einen Behälter in der Styled List aus, schreiben wir dessen Kanban-ID in eine Variable, und diese Variable versorgt den Parameter `KANBANIDNUMBER` des Aufrufs. Sobald die Statusänderung committet ist, laden wir die Datenquelle dynamisch neu, sodass die Styled List sofort den neuen Status des Behälters zeigt; damit schließt sich der Kreis zwischen Fertigung und SAP in Echtzeit.
![Peakboard-SAP-Datenquelle, die per XQL BAPI_KANBAN_CHANGESTATUS mit der Variable KanbanID und BAPI_TRANSACTION_COMMIT aufruft](/assets/2026-09-07/peakboard-fire-kanban-event-changestatus.png)

Zum Schluss müssen wir sicherstellen, dass die Nachbestellung tatsächlich durchgegangen ist. Der Screenshot unten zeigt die Logik, die das Ergebnis des Aufrufs auswertet. Nach der Statusänderung prüfen wir die Struktur `RETURN` auf eine Fehlermeldung: Gibt es keine, wurde das Ereignis erfolgreich ausgelöst und der Behälter ist auf dem Weg zur Wiederbefüllung. Nur wenn SAP einen Fehler meldet, verzweigen wir in die Fehlerbehandlung und informieren den Werker, dass etwas schiefgegangen ist; so wird nie stillschweigend angenommen, dass die Nachbestellung geklappt hat.
![Peakboard-Logik, die nach dem Auslösen eines Kanban-Nachbestellereignisses die SAP-Struktur RETURN auf Fehler prüft](/assets/2026-09-07/peakboard-kanban-reorder-error-handling.png)

## Zusammenfassung

Damit ist der Kreislauf komplett: Wir holen die Kanban-Metadaten aus SAP, zeigen die Behälter und ihren Status in Peakboard an und melden das Leer-Ereignis direkt an SAP zurück, sobald ein Behälter aufgebraucht ist. In diesem Artikel haben wir das Ereignis durch Antippen eines Behälters in der Liste ausgelöst, idealerweise fällt dieser manuelle Schritt aber ganz weg; ein per Modbus angeschlossener Sensor oder ein Barcodescanner am Regal erkennt den leeren Behälter und löst die Nachbestellung automatisch aus, ganz ohne Zutun eines Werkers.
![Peakboard-Kanban-App für Material R-1330 in Werk 3200 mit fünf Kanban-IDs im Status Full oder Waiting und Buttons Reorder Box](/assets/2026-09-07/peakboard-sap-kanban-sample-application.png)

Die komplette Beispielanwendung steht oben in diesem Artikel zum Download bereit und kann als Ausgangspunkt für eigene Regelkreise dienen.
