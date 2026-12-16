---
title: "Audit-App mit Peakboard bauen, Teil 2"
description: "Teil 2 zur Audit-App mit Peakboard: Wir bauen die Screens, um ein Audit aus einer Vorlage zu starten, ein vorhandenes zu laden und Schritte abzuhaken."
date: 2025-06-21 03:00:00 +0200
en_url: /basics/audit-app/part-2/
tags: bestpractice usecase
image: /assets/2025-06-21/title.png
image_landscape: /assets/2025-06-21/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Digitale Kontrollrundgänge Teil I - Eine Audit-App bauen
    url: /de/grundlagen/audit-app/teil-1/
downloads:
  - name: MyAudit.pbmx
    url: /assets/2025-06-13/MyAudit.pbmx
redirect_from:
  - /de/Digitale-Kontrollrundgaenge-Teil-II-Eine-Audit-App-bauen.html
permalink: /de/grundlagen/audit-app/teil-2/
---
Mit den Tabellen aus [Teil 1](/de/grundlagen/audit-app/teil-1/) braucht die Audit-App noch Screens, um ein neues Audit aus einer Vorlage zu starten, ein vorhandenes zu laden und seine Schritte abzuarbeiten. In diesem zweiten Teil bauen wir den Hauptscreen, bereiten Datenquellen und Variablen vor und ergänzen die Screens und Buttons, mit denen jeder Audit-Schritt als erledigt markiert wird. Wie sich das Ergebnis auf dem Touchscreen unterschreiben lässt, zeigt unser Artikel zur [Zeichenfläche](/de/ui-design/zeichenflaeche/).

In [unserem letzten Artikel](/de/grundlagen/audit-app/teil-1/) haben wir erklärt, was eine Audit-App ist und wie die zugrunde liegenden Tabellen funktionieren. Die Audit-Definitionen liegen in den Tabellen `AuditTemplateHeader` und `AuditTemplateItem`, die Daten der Audit-Durchläufe in den Tabellen `AuditHeader` und `AuditItem`. Außerdem haben wir die Beispieldaten besprochen, die für einen Kontrollrundgang an einer CNC-Maschine nötig sind.

In diesem zweiten Teil unserer kleinen Serie zur Audit-App zeigen wir, wie wir die Audit-App in Peakboard bauen, und zwar auf Basis der Architektur aus dem letzten Artikel.

## Startbildschirm

Der Startbildschirm unserer App ist einfach gehalten. Er hat zwei Buttons:
* Einen, um ein neues Audit aus einer Vorlage anzulegen.
* Einen, um ein bestehendes Audit zu laden.

![Peakboard Designer mit MyAudit.pbmx, der Hauptscreen Peakboard Audit hat die Buttons Load and continue und Generate new audit](/assets/2025-06-21/010.png)

## Datenquellen und Variablen vorbereiten

![Peakboard-Dialog Edit data für die Hub-Liste AuditTemplateHeader, im Explorer sind Datenquellen und Variablen markiert](/assets/2025-06-21/020.png)

Diese Datenquellen brauchen wir:

- `ActiveAuditHeader` und `ActiveAuditItem`
    * Diese Datenquellen zeigen auf die Tabellen `AuditHeader` bzw. `AuditItem`. Für beide verwenden wir den Filter `TS == {ActiveTS}`. So liefern die Datenquellen nur die Informationen zum aktiven Audit.
- `AllAuditHeader`
    * Diese Datenquelle enthält alle möglichen Audits. Wir brauchen sie für den Übersichtsbildschirm, damit der Benutzer das Audit auswählen kann, das er durchführen möchte. Wir verwenden den Filter `State == {AuditFilter}`. Damit kann die Oberfläche zwischen offenen und abgeschlossenen Audits umschalten.
- `AuditTemplateHeader` und `AuditTemplateItem`
    * Diese Datenquellen enthalten alle Audit-Definitionen und entsprechen den gleichnamigen Tabellen in unserem Peakboard Hub (oder in der jeweils verwendeten Speicherlösung).

Diese Variablen brauchen wir:

| Variable        | Beschreibung |
| --------------- | ----------- |
| `ActiveStep`      | Die `StepNo` (Schrittnummer) des Schritts, der dem Benutzer gerade angezeigt wird. |
| `ActiveStepState` | Der `State` des aktuellen Schritts (den brauchen wir für die Oberfläche). |
| `ActiveTS`       | Der `TS` (Startzeitstempel) des gerade aktiven Audits. |
| `AuditFilter`     | Der Filter, mit dem die Liste der bisherigen Audits gefiltert wird. Er ist entweder `A` oder `D`. |

Weitere Details stecken in der [PBMX zum Herunterladen](/assets/2025-06-13/MyAudit.pbmx).

## Bildschirm für neue Audits

Der Bildschirm für neue Audits zeigt alle möglichen Audits an (aus der Tabelle `AuditTemplateHeader`). Mit *Create new audit* startet der Benutzer ein neues Audit.

![Peakboard-Screen NewAudit mit Titel Generate new audit from template listet CNCSA1, WMC01 und WMC02 mit Create-Buttons](/assets/2025-06-21/030.png)

Das ist das Building-Blocks-Skript für die Buttons *Create new audit*:

![Peakboard Building Blocks für Create new audit: ActiveTS setzen, Zeile in ActiveAuditHeader anlegen, Template-Items kopieren](/assets/2025-06-21/040.png)

Wir verwenden `TS` (Zeitstempel) als Datenbankschlüssel, um die Beziehung zwischen Kopfdaten und Positionen herzustellen.

Wir kopieren den Vorlagenkopf in den Kopf des neuen Audits. Und wir kopieren alle Vorlagenpositionen in die Positionen des neuen Audits, einschließlich aller fünf Variablen der Positionsvorlage.

## Bildschirm zum Laden bestehender Audits

Der Bildschirm zum Laden bestehender Audits zeigt eine Liste der vorhandenen Audits. Über die Buttons *Open Audits* und *Completed Audits* wählt der Benutzer aus, welche Art von Audits angezeigt wird. Diese Buttons setzen die Variable `{AuditFilter}` entweder auf `A` (aktiv) oder auf `D` (erledigt).

![Peakboard-Designer-Screen LoadAudit mit Titel Load audit und den Umschaltbuttons Open Audits und Completed Audits](/assets/2025-06-21/050.png)

Das ist das Building-Blocks-Skript:

![Peakboard Building Blocks laden ActiveAuditHeader und ActiveAuditItems neu, setzen ActiveStep auf 0, starten ActivateStep](/assets/2025-06-21/060.png)

Es lädt `ActiveAuditHeader` und `ActiveAuditItems` neu.

Außerdem setzt es `ActiveStep` auf 0. So zeigen wir dem Benutzer immer zuerst den ersten Schritt (auch wenn dieser bereits erledigt ist).

## Einen einzelnen Audit-Schritt laden

Die Funktion `ActivateStep` lädt einen einzelnen Audit-Schritt. Auf diese Weise wechselt die App zwischen den Schritten eines Audits.

Das Skript basiert auf einer If-Anweisung, die prüft, ob der Schritt gültig ist. Ist der Schritt nicht gültig (die Schrittnummer ist höher als die Anzahl der Schritte im aktiven Audit), passiert Folgendes:

![Peakboard Building Blocks für ungültigen Schritt: Meldung No more screens found, Screen Home, State D wenn alles erledigt](/assets/2025-06-21/070.png)

1. Eine Fehlermeldung ausgeben.
2. Prüfen, ob alle Schritte des aktiven Audits erledigt sind. Wenn ja, den `State` des Audits auf `D` (erledigt) setzen.

Ist der Schritt gültig, passiert Folgendes:

![Peakboard Building Blocks im else-Zweig prüfen Layout FT01, ENTRY01 oder CHOICE01 und befüllen die Controls des Screens](/assets/2025-06-21/071.png)

Das Skript ermittelt das `Layout` des Schritts. Dann setzt es alle passenden Variablen und zeigt den Bildschirm für den Schritt an. Wie das im Einzelnen abläuft, hängt davon ab, welches Layout der Schritt verwendet.

Hier ein Bildschirm mit dem Layout `FT01`. Er zeigt den Text aus `Var1` und `Var2` an und außerdem ein Bild, dessen URL aus `Var3` stammt.

![Peakboard-Screen ContentFT01 im Designer mit Platzhaltern txtVar01 als Titel, txtVar02 als Text und Bild 600 x 400](/assets/2025-06-21/080.png)

## Der Button Mark as Done

Sehen wir uns das Skript hinter dem Button *Mark as Done* an. Jeder Layout-Bildschirm hat diesen Button. Das Skript dahinter unterscheidet sich jedoch je nach Layout ein wenig, denn jedes Layout nimmt andere Eingaben vom Benutzer entgegen (keine Eingabe, Text oder eine Auswahl).

Als Beispiel nehmen wir das Layout `ENTRY01`. In diesem Layout kann der Benutzer Text eingeben:

![Peakboard-Designer-Screen ContentENTRY01 mit txtVar01, txtVar02, Bildplatzhalter und markiertem Textfeld für Eingaben](/assets/2025-06-21/090.png)

Das ist das Skript für den Button *Mark as Done* im Layout `ENTRY01`:

![Peakboard Building Blocks für Mark as done bei ENTRY01 schreiben txtEntry, State D und TSDone in die Liste ActiveAuditItems](/assets/2025-06-21/100.png)

Das Skript fügt unserer Tabelle `ActiveAuditItems` im Peakboard Hub eine Zeile hinzu (je nach Setup kann das auch eine andere Speicherlösung sein). Dabei setzt es folgende Spalten der Zeile:
* `Input01` auf den Text, den der Benutzer für diesen Schritt in das Textfeld eingegeben hat.
* `State` auf `D`, um den Schritt als erledigt zu markieren.
* `TSDone` auf die aktuelle Uhrzeit, um festzuhalten, wann der Schritt abgeschlossen wurde.

Anschließend lädt das Skript die Liste `ActiveAuditItems` neu, damit unsere Datenquelle die aktualisierten Daten sieht.

Zum Schluss ruft das Skript die Funktion `ActivateStep` auf, um die Elemente der Oberfläche entsprechend anzupassen (z. B. den Button *Mark as Done* zu deaktivieren).

## Ergebnis

Das folgende Video zeigt, wie unsere Audit-App aussieht. Zuerst wählen wir das CNC-Sicherheitsaudit aus. Dann markieren wir jeden Schritt des Audits als erledigt. Zwei der Schritte erfordern eine Eingabe des Benutzers.

Dabei ist wichtig: Wir haben nur einen kleinen Ausschnitt dessen gezeigt, was mit dieser Architektur möglich ist. Auf ihrer Grundlage lassen sich problemlos hochkomplexe Audit-Apps mit vielen verschiedenen Layouts und deutlich mehr Benutzereingaben bauen.

![Animierter Ablauf der Peakboard-Audit-App: CNC-Sicherheitsaudit starten und jeden Schritt abhaken, zwei davon mit Eingaben](/assets/2025-06-21/result.gif)
