---
title: "SAP-CATS-Zeiten aus Peakboard erfassen"
description: "SAP CATS sammelt Arbeitszeiten für HR, CO und PS. Wir buchen Zeiten von einem Peakboard-Terminal mit BAPI_CATIMESHEETMGR_INSERT und schreiben sie in SAP fest."
date: 2026-11-09 00:00:00 +0000
en_url: /sap/sap-cats/
tags: sap usecase
image: /assets/2026-11-09/title.png
image_header: /assets/2026-11-09/title.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um SAP
    url: /de/sap/
  - name: Aus leer mach voll - SAP-Kanban-Ereignisse von einer Peakboard Box auslösen
    url: /de/sap/sap-kanban/
  - name: Schnurstracks ins SAP DMS - Dokumente aus Peakboard hochladen
    url: /de/sap/sap-dms-upload/
downloads:
  - name: SAPTimeEntryCATS.pbmx
    url: /assets/2026-11-09/SAPTimeEntryCATS.pbmx
redirect_from:
  - /de/Neun-Leben-vierzig-Stunden-Zeiteintraege-in-SAP-CATS-buchen.html
faq:
  - q: Was ist SAP CATS?
    a: "SAP CATS (Cross-Application Time Sheet) ist das Arbeitszeitblatt von SAP ERP und SAP S/4HANA. Mitarbeiter erfassen ihre Arbeitszeiten einmal, meist in der Transaktion CAT2, und CATS gibt sie an die Komponenten weiter, die sie brauchen: HR für Zeitwirtschaft und Abrechnung, CO für die Leistungsverrechnung, PS für Projektrückmeldungen sowie PM und CS für Instandhaltungs- und Serviceaufträge."
  - q: Welcher BAPI schreibt Zeiten in SAP CATS?
    a: "BAPI_CATIMESHEETMGR_INSERT schreibt neue Zeiteinträge in CATS. Er ist freigegeben und RFC-fähig, führt dieselben Prüfungen wie CAT2 aus und erwartet das Datenerfassungsprofil sowie eine Tabelle mit Sätzen in der Struktur BAPICATS1. Endgültig gebucht wird mit einem Aufruf von BAPI_TRANSACTION_COMMIT."
  - q: Wie erfasst man Zeiten in SAP CATS von außen?
    a: "Eine externe Anwendung ruft BAPI_CATIMESHEETMGR_INSERT per RFC mit dem Datenerfassungsprofil und einem Satz pro Mitarbeiter, Tag und Empfängerobjekt auf, prüft die Tabelle RETURN auf Fehler und ruft danach BAPI_TRANSACTION_COMMIT auf. In Peakboard stehen beide Aufrufe in einer XQL-Anweisung der SAP-Datenquelle."
permalink: /de/sap/sap-cats/
---

SAP CATS (Cross-Application Time Sheet, Arbeitszeitblatt) ist der zentrale Einstieg für Arbeitszeiten in SAP und verteilt sie an HR, CO, PS, PM und CS; von außerhalb von SAP schreibt der BAPI `BAPI_CATIMESHEETMGR_INSERT` neue Zeiteinträge. In diesem Artikel rufen wir ihn von einem Peakboard-Terminal in der Fertigung auf und schließen die Buchung mit `BAPI_TRANSACTION_COMMIT` ab.

Jede Stunde, die jemand auf dem Shopfloor arbeitet, muss irgendwo in SAP landen. Sie muss auf dem Auftrag, dem Projekt oder der Kostenstelle ankommen, die sie verursacht hat, sonst stimmt die Kalkulation nicht, und niemand kann sagen, was die Fertigung eines Teils wirklich kostet. In SAP ist der Ort, an dem all das zusammenläuft, CATS, das Cross-Application Time Sheet.

CATS ist ein zentraler Einstiegspunkt für Arbeitszeiten, die anschließend auf die Komponenten verteilt werden, die sie brauchen: HR für Entgeltabrechnung und Zeitwirtschaft, CO für die Leistungsverrechnung, PS für Projektrückmeldungen, PM und CS für Serviceaufträge. Der Mitarbeiter erfasst seine Stunden einmal, und CATS kümmert sich um den Rest.

Der Standardweg, diese Stunden zu erfassen, ist die Transaktion `CAT2`, und das funktioniert gut für alle, die an einem Schreibtisch sitzen. Auf dem Shopfloor funktioniert es nicht. Niemand geht nach jedem Auftrag zu einem Büro-PC, meldet sich in SAP an und navigiert durch ein Zeitblatt-Raster. Genau diese Lücke füllt eine Peakboard-Anwendung: ein Terminal am Arbeitsplatz, drei Felder, ein Button, und die Stunden sind in SAP, bevor der Werker das Teil aus der Hand gelegt hat.

In diesem Artikel bauen wir dieses Terminal. Wir sehen uns an, wie ein Zeiteintrag in `CAT2` funktioniert, welcher BAPI dieselbe Aufgabe per RFC erledigt und wie wir alles im Peakboard Designer verdrahten.

## Wie ein Zeiteintrag in SAP funktioniert

Alles in CATS beginnt mit einem **Datenerfassungsprofil**. Das Profil ist ein Stück Customizing, das festlegt, wie ein Zeitblatt aussieht: welche Spalten der Benutzer sieht, welche Felder Pflicht sind, ob die Stunden sofort freigegeben werden und welche Empfängerobjekte überhaupt erlaubt sind. Ein Profil für ein Projektmitglied sieht völlig anders aus als eines für einen Instandhaltungstechniker, und genau darum geht es.

Wenn wir `CAT2` starten, fragt SAP nach genau zwei Dingen: dem Profil und der Personalnummer des Mitarbeiters, dessen Zeiten wir erfassen wollen.
![SAP-Einstiegsbild CAT2 mit Datenerfassungsprofil CO, Stichtag und Personalnummer 1440 als Basis für die Peakboard-App](/assets/2026-11-09/cat2-data-entry-profile.png)

Wir verwenden das Standardprofil `CO` - "CO: Cost allocation cost centers". Es deckt den klassischen Fall ab: Ein Mitarbeiter bucht Stunden von seiner eigenen Kostenstelle auf ein Empfängerobjekt, und die Kosten wandern mit.

Das Erfassungsbild selbst ist ein Raster. Eine Zeile pro Empfängerobjekt, eine Spalte pro Wochentag. In unserem Beispiel ist der Empfänger der Fertigungsauftrag `60003785`, und die Stunden kommen in die Spalte des Tages, an dem gearbeitet wurde.
![SAP CAT2 Erfassungssicht für Woche 45 mit Leistungsart 1410 auf Auftrag 60003785, dem Ziel der Peakboard-Buchungen](/assets/2026-11-09/cat2-time-sheet.png)

Zwei Stammdaten müssen vorhanden sein, bevor irgendetwas davon funktioniert, und beide schlagen beim ersten Mal zu.

Der Mitarbeiter braucht den Infotyp **0315** (*Time Recording Information*). Dort sind die sendende Kostenstelle und die Leistungsart des Mitarbeiters hinterlegt, und CATS übernimmt sie als Vorschlagswerte für jede Zeile. Ohne Infotyp 0315 lehnt das System den Eintrag mit einer Meldung über ein fehlendes Werk im HR-Stammsatz ab.

Die Kombination aus sendender Kostenstelle und Leistungsart braucht außerdem einen Tarif in dem Geschäftsjahr, in das wir buchen - Transaktion `KP26`. Ein Mitarbeiter, der 2017 geplant wurde, im aktuellen Jahr aber nicht, wird mit dem Hinweis abgewiesen, dass ein Stammsatz nur in 2017 existiert. Keine der beiden Meldungen zeigt besonders deutlich auf die eigentliche Ursache, deshalb lohnt es sich, beides zu prüfen, bevor wir der Schnittstelle die Schuld geben.

## Der BAPI

SAP stellt das Zeitblatt über `BAPI_CATIMESHEETMGR_INSERT` bereit. Er ist freigegeben, RFC-fähig und tut genau das, was `CAT2` beim Sichern tut - inklusive aller Prüfungen.
![SE37-Reiter Import von BAPI_CATIMESHEETMGR_INSERT mit PROFILE, TESTRUN und RELEASE_DATA, den Peakboard später aufruft](/assets/2026-11-09/se37-bapi-catimesheetmgr-insert.png)

Drei Importparameter sind wichtig:

| Parameter | Bedeutung |
|---|---|
| `PROFILE` | Das Datenerfassungsprofil, dasselbe, das wir in `CAT2` eingeben würden |
| `TESTRUN` | `'X'` führt alle Prüfungen aus, schreibt aber nichts - nützlich während der Entwicklung |
| `RELEASE_DATA` | `'X'` gibt die Sätze sofort frei, statt sie im Status *gesichert* zu belassen |

Die Stunden selbst reisen in der Tabelle `CATSRECORDS_IN`, die die Struktur `BAPICATS1` verwendet. Diese Struktur hat sehr viele Felder, weil sie jedes Empfängerobjekt bedienen muss, das CATS kennt, aber eine Zeile für die Leistungsverrechnung braucht nur eine Handvoll davon:

| Feld | Unser Wert | Bedeutung |
|---|---|---|
| `EMPLOYEENUMBER` | `00001440` | Personalnummer, auf acht Stellen aufgefüllt |
| `WORKDATE` | `20261106` | Der Tag, an dem gearbeitet wurde, als `YYYYMMDD` |
| `SEND_CCTR` | `0000008110` | Sendende Kostenstelle, aus Infotyp 0315 |
| `ACTTYPE` | `1410` | Leistungsart, aus Infotyp 0315 |
| `REC_ORDER` | `000060003785` | Empfänger - hier ein Fertigungsauftrag, auf zwölf Stellen aufgefüllt |
| `CATSHOURS` | `2` | Anzahl der Stunden |
| `UNIT` | `H` | Einheit der Stunden |

Das Ergebnis kommt in der Tabelle `RETURN` zurück, in der üblichen BAPI-Meldungsstruktur. Eine leere Tabelle bedeutet, dass der Satz ohne einen einzigen Hinweis durchgegangen ist. Stimmt etwas nicht, enthält die Tabelle die Meldung, und der Meldungstyp sagt, wie schlimm es ist: `E` heißt, es wurde nichts gebucht, `W` heißt, der Satz ist drin, aber SAP möchte uns etwas mitteilen.

Ein letzter Punkt, und das ist die klassische BAPI-Falle: Der Baustein macht keinen Commit. Ohne ein anschließendes `BAPI_TRANSACTION_COMMIT` erreicht der Satz nie die Datenbank - genau wie die Statusänderung in unserem [Kanban-Artikel](/de/sap/sap-kanban/).

## Die Peakboard-Anwendung bauen

Die Beispielanwendung steht oben in diesem Artikel zum Download bereit. Die SAP-Verbindung darin ist anonymisiert, deshalb müssen vor dem Ausprobieren das eigene System und der eigene Benutzer eingetragen werden.

Der Aufbau ist bewusst klein. Eine SAP-Datenquelle namens `MySAPTimeEntry` und fünf Variablen: `Pernr`, `OrderNo` und `Hours` sind an die drei Textfelder gebunden, `StatusMsg` ist an den Textblock unter *STATUS* gebunden, und `CatsRecord` transportiert den Zeitsatz zu SAP.
![Peakboard Designer mit dem Formular SAP TIME ENTRY, der Datenquelle MySAPTimeEntry und Variablen wie CatsRecord und Hours](/assets/2026-11-09/peakboard-cats-app-structure.png)

### Ein Satz, fest verdrahtet

Bevor wir irgendetwas konfigurierbar machen, hilft es, den Aufruf genau so aufzuschreiben, wie er an SAP gesendet wird. Beide Funktionsaufrufe kommen in ein einziges XQL-Skript - alle Anweisungen in einem Skript teilen sich dieselbe RFC-Session, der Commit gilt also für den Insert direkt darüber:

```sql
EXECUTE FUNCTION 'BAPI_CATIMESHEETMGR_INSERT'
   EXPORTS
      PROFILE = 'CO',
      TESTRUN = '',
      RELEASE_DATA = 'X'
   TABLES
      CATSRECORDS_IN = (('EMPLOYEENUMBER','WORKDATE','SEND_CCTR','ACTTYPE','REC_ORDER','CATSHOURS','UNIT'),
                        ('00001440','20261106','0000008110','1410','000060003785','2','H')),
      RETURN INTO @RETVAL;

EXECUTE FUNCTION 'BAPI_TRANSACTION_COMMIT'
   EXPORTS
      WAIT = 'X'
```

Das ist die ganze Buchung: zwei Stunden für Mitarbeiter 1440 am 6. November, von Kostenstelle 8110 mit Leistungsart 1410 auf den Fertigungsauftrag 60003785.

Die Form von `CATSRECORDS_IN` verdient einen genauen Blick, denn so schreibt XQL jeden Tabellenparameter. Die äußeren Klammern enthalten eine Liste von Zeilen. Die **erste Zeile ist der Kopf** und trägt die Spaltennamen, jede weitere Zeile ist ein Satz - hier genau einer, aber wir könnten weitere Zeilen anhängen und eine ganze Woche in einem einzigen Aufruf buchen. Die Werte sind alle Strings in einfachen Anführungszeichen, in derselben Reihenfolge wie der Kopf, und es sind die internen SAP-Darstellungen: die Personalnummer auf acht Stellen aufgefüllt, die Auftragsnummer auf zwölf, das Datum als `YYYYMMDD`.

`RETURN INTO @RETVAL` zeigt in die andere Richtung. Es nimmt die Meldungstabelle, die von SAP zurückkommt, und macht daraus die Zeilen der Datenquelle. So bekommen wir später die Antwort von SAP auf den Bildschirm.

Diese Anweisung lässt sich unverändert in die Datenquelle einfügen, und ein Refresh in der Vorschau genügt, damit die Stunden in SAP landen. Das ist eine gute Stelle, um anzuhalten und alles zu prüfen - Profil, Infotyp 0315, den Tarif - bevor auch nur eine Zeile Skript existiert. Dabei dürfen wir nur nicht vergessen, dass jeder Refresh einen weiteren Satz bucht.

### Derselbe Aufruf, generisch gemacht

Ein fest verdrahteter Satz ist auf einem echten Terminal natürlich nutzlos, denn dort entscheidet der Werker, was gebucht wird. Also ersetzen wir das ganze Tabellenliteral durch einen Platzhalter:

```sql
EXECUTE FUNCTION 'BAPI_CATIMESHEETMGR_INSERT'
   EXPORTS
      PROFILE = 'CO',
      TESTRUN = '',
      RELEASE_DATA = 'X'
   TABLES
      CATSRECORDS_IN = #[CatsRecord]#,
      RETURN INTO @RETVAL;

EXECUTE FUNCTION 'BAPI_TRANSACTION_COMMIT'
   EXPORTS
      WAIT = 'X'
```

`#[CatsRecord]#` ist eine Peakboard-Variable, und Peakboard setzt ihren Inhalt als reinen Text in die Anweisung ein, unmittelbar bevor der Aufruf an SAP geht. Mit anderen Worten: Welcher String in diesem Moment in `CatsRecord` steht, nimmt den Platz des Platzhalters ein - wenn die Variable also

```
(('EMPLOYEENUMBER','WORKDATE','SEND_CCTR','ACTTYPE','REC_ORDER','CATSHOURS','UNIT'),('00001440','20261106','0000008110','1410','000060003785','2','H'))
```

enthält, bekommt SAP Zeichen für Zeichen dieselbe Anweisung, die wir oben von Hand geschrieben haben. Dazwischen passiert nichts Raffiniertes; der einzige Unterschied ist, wer diesen Text schreibt.

Den Reload-Status setzen wir auf **Manual**. Jeder Reload bucht Stunden in SAP, deshalb darf diese Datenquelle nie per Timer laufen. Aus demselben Grund hat `CatsRecord` den Standardwert `(('EMPLOYEENUMBER'),(''))`: eine Tabelle mit einer einzigen leeren Zeile. Lädt die Datenquelle doch einmal versehentlich neu, findet der BAPI keine Personalnummer und antwortet mit einem Fehler, statt etwas zu buchen. Die Vorschau im Screenshot zeigt genau diesen Fall.
![Peakboard-SAP-Datenquelle MySAPTimeEntry mit Reload-Status Manual und XQL-Aufruf von BAPI_CATIMESHEETMGR_INSERT samt Commit](/assets/2026-11-09/peakboard-cats-datasource.png)

### Den Satz im Skript zusammenbauen

Diesen Text zu schreiben ist die Aufgabe des `Tapped`-Skripts des Buttons **POST TIME**, das anschließend auch die Antwort von SAP auswertet:

```lua
-- Sender cost center and activity type of the employee (IT0315 defaults)
local sendCctr = '0000008110'
local actType  = '1410'

-- Pad the keys to their internal SAP format
local pernr = string.addleadingcharacters(data.Pernr, '0', 8)
local aufnr = string.addleadingcharacters(data.OrderNo, '0', 12)

-- Post for today, but step back to the last working day:
-- CATS rejects hours on a day off. CATS expects YYYYMMDD.
local t = os.time()
local wday = tonumber(os.date('%w', t))
if wday == 0 then
   t = t - 2 * 86400
elseif wday == 6 then
   t = t - 86400
end
local workdate = os.date('%Y%m%d', t)

data.StatusMsg = 'Posting ...'

-- Table literal for the XQL placeholder #[CatsRecord]#
data.CatsRecord = "(('EMPLOYEENUMBER','WORKDATE','SEND_CCTR','ACTTYPE','REC_ORDER','CATSHOURS','UNIT'),"
   .. "('" .. pernr .. "','" .. workdate .. "','" .. sendCctr .. "','" .. actType
   .. "','" .. aufnr .. "','" .. data.Hours .. "','H'))"

data.MySAPTimeEntry.reloadandawait()

-- RETURN stays empty when the posting was accepted
if data.MySAPTimeEntry.count > 0 then
   data.StatusMsg = data.MySAPTimeEntry[0].TYPE .. ': ' .. data.MySAPTimeEntry[0].MESSAGE
else
   data.StatusMsg = data.Hours .. ' h posted on ' .. workdate
end

-- Reset so an accidental reload posts nothing
data.CatsRecord = "(('EMPLOYEENUMBER'),(''))"
```

Drei Details verdienen ein Wort. `string.addleadingcharacters()` füllt Personalnummer und Auftragsnummer auf ihre interne SAP-Länge auf - CATS speichert sie so, und ein zu kurzer Schlüssel passt schlicht nicht. Die Wochentagsprüfung gibt es, weil CATS das Datum gegen den Arbeitszeitplan des Mitarbeiters prüft und Stunden an einem freien Tag ablehnt; auf einem echten Terminal würden wir das Datum aus der Auftragsrückmeldung nehmen statt von der Uhr. Und `reloadandawait()` lädt synchron neu, sodass die Zeilen darunter garantiert die Antwort auf diesen Aufruf sehen und nicht die vom vorherigen Tippen.
![Peakboard-Skripteditor mit dem Lua-Skript Tapped von btnPostTime, das die Tabelle CatsRecord baut und SAP neu lädt](/assets/2026-11-09/peakboard-cats-script.png)

## Ausprobieren

Wir starten die Vorschau, geben eine Personalnummer, eine Auftragsnummer und die Stunden ein und tippen auf **POST TIME**. Einen Moment später zeigt die Statuszeile, was SAP zu sagen hatte.
![Peakboard-Formular SAP TIME ENTRY (CATS) nach dem Buchen von 2 Stunden auf Auftrag 60003785 mit Warnung zu Sollstunden](/assets/2026-11-09/peakboard-cats-app-result.png)

Der Screenshot zeigt eine Warnung statt Stille, und das ist kein Fehlschlag: `W: Number of hours recorded 18,00 exceeds target hours 5,00`. Unser Testmitarbeiter hatte an diesem Tag schon reichlich Stunden, die Summe lag also deutlich über dem Tagessoll des Arbeitszeitplans. Der Satz wurde trotzdem gebucht - ein `W` ist ein Hinweis, keine Ablehnung. Genau deshalb wertet das Skript den Meldungstyp aus, statt vom Besten auszugehen: Ein `E` würde bedeuten, dass überhaupt nichts in der Datenbank angekommen ist.

Um das Ergebnis auf der SAP-Seite zu prüfen, öffnen wir `CAT2` erneut mit demselben Profil und derselben Personalnummer, oder wir sehen in die Tabelle `CATSDB`, in der jeder Zeitblatt-Satz zusammen mit seinem Status liegt.

## Zusammenfassung

Drei Felder und ein Button, und die Stunden sind in SAP, auf dem richtigen Auftrag, mit der richtigen Kostenstelle und Leistungsart dahinter. Kein Büro-PC, kein Zeitblatt-Raster, kein abendliches Abtippen.

Der naheliegende nächste Schritt ist, das Tippen ganz loszuwerden. Die Personalnummer kommt vom Ausweis, den der Werker am Terminal scannt oder an einen RFID-Leser hält, die Auftragsnummer kommt vom Auftrag, den die Station gerade fertigt, und die Stunden ergeben sich aus der Zeit zwischen Start und Ende, die Peakboard für uns messen kann - dazu lohnt ein Blick in [Achtung, Lücke](/de/entwicklung/zeit-zwischen-ereignissen/). Übrig bleibt ein einziger Button mit der Aufschrift "fertig", und das Zeitblatt füllt sich von selbst.

## Weitere Artikel zu SAP CATS

Wie sich die gebuchten Stunden wieder auslesen lassen, etwa um die Woche eines Mitarbeiters am selben Terminal zu zeigen, beschreibt [SAP-CATS-Zeiten in Peakboard auslesen](/de/sap/sap-cats-auslesen/) mit `BAPI_CATIMESHEETRECORD_GETLIST`. Alle SAP-Artikel liegen in unserem Ordner [SAP](/de/sap/).
