---
title: "SAP-CATS-Zeiten in Peakboard auslesen"
description: "SAP CATS auslesen in Peakboard: mit BAPI_CATIMESHEETRECORD_GETLIST oder direkt aus der Tabelle CATSDB. Wir vergleichen beide Wege für ein Terminal."
date: 2026-12-07 00:00:00 +0000
en_url: /sap/sap-cats-read/
tags: sap usecase
image: /assets/2026-12-07/title.png
image_header: /assets/2026-12-07/title.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um SAP
    url: /de/sap/
  - name: Neun Leben, vierzig Stunden - Zeiteinträge in SAP CATS buchen
    url: /de/sap/sap-cats/
  - name: Aus leer mach voll - SAP-Kanban-Ereignisse von einer Peakboard Box auslösen
    url: /de/sap/sap-kanban/
downloads:
  - name: SAPTimeSheetCATS.pbmx
    url: /assets/2026-12-07/SAPTimeSheetCATS.pbmx
redirect_from:
  - /de/Was-die-Katze-angeschleppt-hat-Zeiteintraege-aus-SAP-CATS-zuruecklesen.html
permalink: /de/sap/sap-cats-auslesen/
---

SAP CATS auslesen lässt sich von außerhalb von SAP auf zwei Wegen: mit dem BAPI `BAPI_CATIMESHEETRECORD_GETLIST`, der die Zeiteinträge eines Mitarbeiters für einen Zeitraum liefert, oder mit einem direkten Zugriff auf die darunterliegende Tabelle `CATSDB`. In diesem Artikel vergleichen wir beide Wege und zeigen die Einträge neben dem [CATS-Buchungsterminal](/de/sap/sap-cats/) in Peakboard an.

Im [letzten Artikel](/de/sap/sap-cats/) haben wir ein Shopfloor-Terminal gebaut, das Stunden in die SAP Cross-Application Time Sheet (CATS) bucht. Drei Felder, ein Button, und die Zeit steht in CATS, mit der richtigen Kostenstelle und Leistungsart dahinter.

Das ist die halbe Zeiterfassung. Die andere Hälfte ist die Frage, die jeder Werker stellt, sobald der Button gedrückt ist: *und was steht jetzt auf meinem Zeitblatt?* Ein Buchungsterminal, das Eingaben nur schluckt, ist ein Briefkasten. Die Leute vertrauen ihm viel mehr, wenn es zeigt, was angekommen ist - und sie bemerken ihre eigenen Fehler lange bevor der Vorgesetzte es tut. Das ist der eigentliche Gewinn.

Diesmal lesen wir also. Wir erweitern dieselbe Anwendung um eine zweite Karte, die anzeigt, was CATS gerade für den Mitarbeiter gespeichert hat, und wir sehen uns die zwei Wege an, diese Liste aus SAP zu holen: den BAPI, der zum Zeitblatt gehört, und ein schlichtes `SELECT` auf die Tabelle darunter.

## Was SAP anzeigt

Bevor wir irgendetwas per RFC lesen, lohnt sich ein Blick darauf, was wir eigentlich nachbilden wollen. Die Transaktion `CAT3` zeigt ein Zeitblatt im selben Raster wie `CAT2`: eine Zeile pro Empfängerobjekt, eine Spalte pro Wochentag, darüber die Sollstunden des Tages und darunter die Ist-Summe.
![SAP-Zeitblatt für Woche 45 mit sechs Zeilen Leistungsart 1410 auf Auftrag 60003785, die Peakboard aus CATS zurückliest](/assets/2026-12-07/cat3-time-sheet-week.png)

Zwei Dinge ziehen sich durch alles, was folgt. Erstens denkt CATS immer in **Zeiträumen**, nie in einzelnen Sätzen - wir fragen nach einem Mitarbeiter und einem Datumsbereich und bekommen, was dazwischen liegt. Zweitens hat jeder Satz einen **Bearbeitungsstatus**, und dieser Status erzählt die ganze Geschichte des Satzes. Die Werte sind in der Domäne `CATSSTATUS` festgelegt:

| Status | Bedeutung |
|---|---|
| `10` | In Bearbeitung |
| `20` | Zur Genehmigung freigegeben |
| `30` | Genehmigt |
| `40` | Genehmigung abgelehnt |
| `50` | Nach Genehmigung geändert |
| `60` | Storniert |

Ein Satz, den jemand in `CAT2` erfasst und gesichert hat, steht auf `10`. Unser Terminal bucht mit `RELEASE_DATA = 'X'`, seine Sätze werden also sofort freigegeben - ob sie dann bei `20` stehen bleiben oder direkt auf `30` gehen, hängt vom Genehmigungsverfahren im Customizing des Profils ab. In unserem Testsystem steht nichts im Weg, und alles, was das Terminal schreibt, kommt als `30` zurück, schon mit einer Controlling-Belegnummer. Dieser Unterschied ist auf dem Bildschirm sichtbar, den wir gleich bauen, und es lohnt sich, ihn zu kennen, bevor jemand fragt, warum eine Zeile anders aussieht als die anderen.

## Der BAPI

Das Gegenstück zu `BAPI_CATIMESHEETMGR_INSERT` ist **`BAPI_CATIMESHEETRECORD_GETLIST`**. Er gehört zur Funktionsgruppe `BAPICATSRECORD`, ist seit 1999 freigegeben und remotefähig - alles, was wir brauchen.
![SE37-Reiter Tables von BAPI_CATIMESHEETRECORD_GETLIST mit SEL_EMPLOYEE, CATSRECORDS_OUT und RETURN für Peakboard](/assets/2026-12-07/se37-bapi-catimesheetrecord-getlist.png)

Die Importseite ist erfreulich kurz. `FROMDATE` und `TODATE` sind Pflicht und legen den Zeitraum fest; `GET_LONGTEXT` und `TEXT_FORMAT_EXP` sind optional und nur dann wichtig, wenn wir die Langtexte zu den Sätzen haben wollen.

Der spannende Teil steckt in den Tabellenparametern:

| Tabelle | Struktur | Was sie ist |
|---|---|---|
| `SEL_EMPLOYEE` | `BAPIHRSELEMPLOYEE` | Wen wir lesen - Pflicht |
| `CATSRECORDS_OUT` | `BAPICATS2` | Die zurückgelieferten Sätze |
| `RETURN` | Nachrichtentabelle | Hinweise, falls vorhanden |

`SEL_EMPLOYEE` ist keine einfache Liste von Personalnummern, sondern eine **Select-Options-Bereichstabelle**, dasselbe Konstrukt, das wir von jedem ABAP-Selektionsbild kennen. Sie hat vier Felder - `SIGN`, `OPTION`, `LOW` und `HIGH` - eine Zeile mit `I` / `EQ` / `00001440` bedeutet also "einschließen, gleich, 1440". Die angenehme Folge: Derselbe Parameter deckt ohne Mehraufwand alle Fälle ab, einen Mitarbeiter, eine Handvoll oder alle zwischen zwei Nummern, indem wir `OPTION` einfach auf `BT` setzen und `HIGH` füllen.

Die Sätze kommen in `CATSRECORDS_OUT` zurück, typisiert auf die Struktur `BAPICATS2` - "CATS Data Export". Diese Struktur hat **92 Felder**, weil sie jedes Empfängerobjekt beschreiben muss, das CATS kennt, und jedes Attribut, das eines davon brauchen könnte. Für eine Leistungsverrechnung interessiert uns nur eine sehr kleine Ecke davon:

| Feld | Bedeutung |
|---|---|
| `COUNTER` | Der eigene Schlüssel des Satzes im Zeitblatt |
| `WORKDATE` | Der Tag, an dem gearbeitet wurde, als `YYYYMMDD` |
| `EMPLOYEENUMBER` | Personalnummer |
| `SEND_CCTR` / `ACTTYPE` | Sendende Kostenstelle und Leistungsart |
| `REC_ORDER` | Empfänger - hier der Fertigungsauftrag |
| `CATSHOURS` / `UNIT` | Stunden und ihre Einheit |
| `STATUS` | Bearbeitungsstatus aus der Tabelle oben |
| `CATS_DOC_NO` | Belegnummer, sobald der Satz übertragen wurde |

Anders als sein schreibendes Gegenstück ändert dieser BAPI nichts, an ein `BAPI_TRANSACTION_COMMIT` müssen wir diesmal also nicht denken.

### Der Aufruf, fest verdrahtet

Wie im letzten Artikel lohnt es sich, den Aufruf zuerst vollständig auszuschreiben, bevor wir irgendetwas konfigurierbar machen:

```sql
EXECUTE FUNCTION 'BAPI_CATIMESHEETRECORD_GETLIST'
   EXPORTS
      FROMDATE = '20261101',
      TODATE = '20261130'
   TABLES
      SEL_EMPLOYEE = (('SIGN','OPTION','LOW'),('I','EQ','00001440')),
      CATSRECORDS_OUT INTO @RETVAL
```

Das Tabellenliteral folgt der Regel, die wir schon kennen: Die erste Zeile enthält die Spaltennamen, jede weitere Zeile ist ein Satz. Wir füllen nur `SIGN`, `OPTION` und `LOW` und lassen `HIGH` ganz weg, weil XQL nur die Spalten sendet, die im Kopf genannt sind.

Neu ist `CATSRECORDS_OUT INTO @RETVAL`. Beim letzten Mal haben wir `INTO @RETVAL` auf die Tabelle `RETURN` gerichtet, weil uns nur die Meldungen interessiert haben. Hier richten wir es stattdessen auf die Nutzdaten, und die Sätze des Zeitblatts werden zu den Zeilen der Datenquelle. `RETURN` taucht gar nicht auf - XQL fragt sie einfach nicht an.

### Der Aufruf, generisch gemacht

Eine feste Personalnummer und ein fester Monat nützen auf einem Terminal nichts, also werden alle drei Werte zu Platzhaltern:

```sql
EXECUTE FUNCTION 'BAPI_CATIMESHEETRECORD_GETLIST'
   EXPORTS
      FROMDATE = '#[FromDate]#',
      TODATE = '#[ToDate]#'
   TABLES
      SEL_EMPLOYEE = (('SIGN','OPTION','LOW'),('I','EQ','#[PernrKey]#')),
      CATSRECORDS_OUT INTO @RETVAL
```

Das ist dieselbe `#[...]#`-Ersetzung wie beim letzten Mal, nur diesmal auf einzelne Werte statt auf ein ganzes Tabellenliteral angewendet - Peakboard ersetzt den Platzhalter unmittelbar bevor die Anweisung an SAP geht durch den Inhalt der Variablen als reinen Text, und es ist ihm egal, ob dieser Text ein Wort oder fünfzig Zeilen lang ist. `PernrKey` enthält die Personalnummer, bereits auf acht Stellen aufgefüllt, `FromDate` und `ToDate` enthalten den Zeitraum im SAP-Format `YYYYMMDD`.

Der Reload-Status dieser Datenquelle ist **Manual**. Es passiert nichts Schlimmes, wenn sie per Timer läuft - es ist ein Lesezugriff - aber ein Terminal, das SAP alle neunzig Sekunden nach einer Liste fragt, die sich nur ändert, wenn jemand einen Button drückt, erzeugt unnötigen Verkehr. Wir laden genau dann neu, wenn es einen Grund dafür gibt.
![Peakboard-SAP-Datenquelle MySAPTimeList ruft BAPI_CATIMESHEETRECORD_GETLIST mit FromDate und ToDate auf, mit Vorschau](/assets/2026-12-07/peakboard-cats-datasource-bapi.png)

Die Vorschau in diesem Screenshot zeigt die zweite Hälfte des Deals mit `BAPICATS2`: Wir bekommen alle 92 Spalten, ob wir wollen oder nicht. Einen BAPI nach einer Teilmenge seiner Ausgabestruktur zu fragen, geht nicht. Das ist kein Problem - die Datenquelle behält sie, das Tabellen-Control auf dem Bildschirm zeigt die fünf, die wir binden - aber es führt direkt zur Alternative.

## Der andere Weg: direkt aus CATSDB

Jeder CATS-Satz liegt in der Tabelle **`CATSDB`**, und XQL kann sie direkt lesen:

```sql
SELECT WORKDATE, RAUFNR, LSTAR, CATSHOURS, STATUS
   FROM CATSDB
   WHERE PERNR = '#[PernrKey]#'
      AND WORKDATE >= '#[FromDate]#'
      AND WORKDATE <= '#[ToDate]#'
```

Fünf Spalten angefragt, fünf Spalten zurück, und die Feldnamen sind die ABAP-Namen statt der englischen Aliase des BAPI: `RAUFNR` statt `REC_ORDER`, `LSTAR` statt `ACTTYPE`, `PERNR` statt `EMPLOYEENUMBER`.
![Peakboard-SAP-Datenquelle MySAPTimeListSQL mit einem SELECT auf die Tabelle CATSDB für WORKDATE, RAUFNR und CATSHOURS](/assets/2026-12-07/peakboard-cats-datasource-select.png)

Welchen Weg nehmen wir also? Die Beispielanwendung enthält beide, als `MySAPTimeList` und `MySAPTimeListSQL`, und sie versorgen dasselbe Tabellen-Control - wir tauschen die Bindung, und der Bildschirm sieht identisch aus. Gleichwertig sind sie trotzdem nicht, und der BAPI ist die bessere Voreinstellung:

- Der BAPI ist eine **freigegebene Schnittstelle**. Seine Struktur ist Teil des Vertrags zwischen SAP und seinen Kunden und übersteht Upgrades; `CATSDB` ist eine Datenbanktabelle, und nichts hindert ein künftiges Release oder eine Kundenerweiterung daran, ein Feld zu verschieben.
- Der BAPI wendet die **CATS-Logik** an - Berechtigungsprüfungen, die Behandlung der Zeiträume, das Zusammensetzen der Langtexte. Ein `SELECT` sieht nur die rohen Zeilen und sonst nichts.
- Eine Select-Options-Tabelle liefert uns **Bereiche gratis**. Eine ganze Abteilung mit dem BAPI zu lesen heißt, Zeilen zu `SEL_EMPLOYEE` hinzuzufügen; dasselbe in SQL heißt, die `WHERE`-Bedingung selbst zusammenzubauen.

Was uns das `SELECT` dafür gibt, ist Präzision und etwas Geschwindigkeit: genau die Spalten, nach denen wir fragen, und ein Filter auf jedes Feld der Tabelle, nicht nur auf die, die der BAPI als Parameter anbietet. Das zählt, wenn wir etwas wollen, das der BAPI nicht ausdrücken kann - zum Beispiel alles oberhalb von Status `30` für ein ganzes Werk. Dann greifen wir dazu; für den Normalfall bleiben wir beim BAPI.

## Einbau in die Anwendung

Der Bildschirm wächst um eine Karte: einen Titel, ein Tabellen-Control, das an `MySAPTimeList` gebunden ist, und eine kleine Zeile darunter, die den angezeigten Zeitraum nennt.
![Peakboard Designer mit erweitertem CATS-Bildschirm, neuer Tabelle BOOKED IN CATS und Datenquellen MySAPTimeList und ListSQL](/assets/2026-12-07/peakboard-cats-app-structure.png)

Die Tabelle zeigt fünf Spalten - Datum, Empfängerauftrag, Leistungsart, Stunden und Status. Hier wird bewusst nichts verschönert: `20261106` ist genau das, was der BAPI zurückgegeben hat, und die Auftragsnummer kommt auf ihre internen zwölf Stellen aufgefüllt zurück. Auf einem echten Terminal würden wir das im Event `DataRowLoaded` oder in einem Dataflow aufräumen, aber für einen Artikel ist es ehrlicher zu zeigen, was SAP tatsächlich liefert.

Drei Variablen versorgen den Aufruf, und sie werden im **Aktivierungsskript** des Bildschirms gesetzt, das einmal läuft, wenn der Bildschirm erscheint:

```lua
-- The list mirrors the week that CAT2 shows: Monday to Sunday
local t = os.time()
local wday = tonumber(os.date('%w', t))
local monday = t - ((wday + 6) % 7) * 86400

data.FromDate = os.date('%Y%m%d', monday)
data.ToDate   = os.date('%Y%m%d', monday + 6 * 86400)
data.PernrKey = string.addleadingcharacters(data.Pernr, '0', 8)
data.PeriodText = 'PERIOD ' .. data.FromDate .. ' - ' .. data.ToDate

-- Manual reload state: the list only talks to SAP when we ask it to
data.MySAPTimeList.reload()
```

Nur die Wochentagsrechnung verdient einen zweiten Blick. `os.date('%w')` liefert `0` für Sonntag bis `6` für Samstag, also ist `(wday + 6) % 7` die Zahl der Tage zurück bis Montag: null an einem Montag, sechs an einem Sonntag. Ziehen wir so viele Tage ab, sind wir am ersten Tag der Woche, die CATS in `CAT2` zeigen würde, addieren wir sechs, sind wir am letzten.
![Peakboard-Skripteditor mit dem Aktivierungsskript von Screen1, das FromDate, ToDate und PernrKey setzt und die Liste lädt](/assets/2026-12-07/peakboard-cats-activation-script.png)

Die zweite Hälfte der Verdrahtung sind zwei Zeilen am Ende des **POST TIME**-Skripts aus dem letzten Artikel:

```lua
-- Refresh the list card so the new record shows up right away
data.PernrKey = string.addleadingcharacters(data.Pernr, '0', 8)
data.MySAPTimeList.reload()
```

Die erste Zeile ist nicht überflüssig: Der Werker hat seit dem Erscheinen des Bildschirms vielleicht eine andere Personalnummer eingetippt, und die Liste soll dem folgen, der gerade gebucht hat. Die zweite schließt den Kreis.

## Ausprobieren

Wir starten die Vorschau, buchen ein paar Stunden wie beim letzten Mal, und einen Moment später erscheint der neue Satz in der Listenkarte - aus SAP zurückgelesen, nicht lokal simuliert.
![Peakboard-CATS-App mit dem Erfassungsformular links und der Tabelle BOOKED IN CATS mit den Sätzen der Woche rechts](/assets/2026-12-07/peakboard-cats-app-after-post.png)

Der Screenshot lohnt einen genauen Blick. Alle Sätze, die unser Terminal geschrieben hat, stehen auf Status `30` - genehmigt, und in `CATSDB` tragen sie bereits eine Controlling-Belegnummer. Die eine Zeile mit `10` ist der Satz, der von Hand in `CAT2` erfasst und ohne Freigabe gesichert wurde - derselbe Mitarbeiter, derselbe Tag, derselbe Auftrag, und eine völlig andere Stelle im Prozess. Genau so etwas erkennt ein Werker auf einem Bildschirm in zwei Sekunden und in einem Zeitblatt-Raster, auf das er keinen Zugriff hat, nie.

Und die Warnung in der Statuszeile ist immer noch da: `W: Number of hours recorded 22,00 exceeds target hours 5,00`. Unser Testmitarbeiter hatte einen langen Tag.

## Zusammenfassung

Das Terminal beherrscht jetzt beide Richtungen über dieselbe Verbindung: Es schreibt Stunden über einen BAPI in CATS und liest sie über einen anderen wieder zurück, mit der Tabelle darunter als Ausweichweg, wenn die Ausgabe des BAPI mehr ist, als wir mitschleppen wollen.

Der sinnvolle nächste Schritt ist weniger Code als Kontext. Sobald die Personalnummer von einem Ausweis statt von einer Tastatur kommt - wie am Ende des [Buchungsartikels](/de/sap/sap-cats/) skizziert - ist die Listenkarte keine Bestätigung mehr, sondern eher ein persönliches Dashboard: Ausweis scannen, Woche sehen, Auftrag buchen, sehen, wie er ankommt. Niemand muss mehr einen PC suchen, um herauszufinden, ob die Stunden von gestern angekommen sind.
