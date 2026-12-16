---
title: "Audit-App mit Peakboard bauen, Teil 1"
description: "Teil 1 zur Audit-App mit Peakboard: Wir erklären, wie ein digitaler Rundgang abläuft, und entwerfen Tabellen für Audit-Definitionen und Audit-Ergebnisse."
date: 2025-06-13 03:00:00 +0200
en_url: /basics/audit-app/part-1/
tags: bestpractice usecase
image: /assets/2025-06-13/title.png
image_landscape: /assets/2025-06-13/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Digitale Kontrollrundgänge Teil II - Eine Audit-App bauen
    url: /de/grundlagen/audit-app/teil-2/
downloads:
  - name: MyAudit.pbmx
    url: /assets/2025-06-13/MyAudit.pbmx
redirect_from:
  - /de/Digitale-Kontrollrundgaenge-Teil-I-Eine-Audit-App-bauen.html
permalink: /de/grundlagen/audit-app/teil-1/
---
Eine Audit-App ersetzt Papier-Checklisten bei Kontrollrundgängen: Vorlagen legen die Schritte eines Audits fest, und jeder Durchlauf speichert seine Ergebnisse Schritt für Schritt. In diesem ersten Teil unserer Serie erklären wir an einer CNC-Maschine, wie ein solches Audit funktioniert, und entwerfen die Tabellen für Audit-Definitionen und Audit-Daten. In [Teil 2](/de/grundlagen/audit-app/teil-2/) bauen wir die App selbst.

Dieser Artikel ist der erste Teil unserer zweiteiligen Serie darüber, wie wir mit Peakboard eine Audit-App bauen. In diesem Artikel erklären wir die Architektur einer Audit-App, insbesondere wie die Tabellen für die Audit-Definitionen und die Audit-Daten funktionieren.

Im [zweiten Teil](/de/grundlagen/audit-app/teil-2/) der Serie geht es darum, wie die Audit-App gebaut und betrieben wird.

Die Beispiele in diesen Artikeln sind bewusst einfach gehalten und erfüllen nicht unbedingt alle Anforderungen eines echten Audits oder Kontrollrundgangs. Der grundlegende Ablauf ist aber derselbe, und die Audit-App lässt sich leicht an die eigenen Anforderungen anpassen.

## Wie sieht ein Audit aus?

So sieht ein Audit, also ein "digitaler Kontrollrundgang", aus:

1. Der Benutzer öffnet auf seinem Tablet eine Audit-App.
1. Die App zeigt dem Benutzer eine Liste der möglichen Audits.
1. Der Benutzer wählt das Audit aus, das er durchführen möchte.
1. Die App führt den Benutzer Schritt für Schritt durch das Audit. Für jeden Schritt gilt:
    1. Der Benutzer folgt den Anweisungen für diesen Schritt.
    1. Wenn der Schritt Informationen vom Benutzer erfordert, gibt der Benutzer diese Informationen in die App ein.
    1. Der Benutzer markiert den Schritt als erledigt.
    1. Der Benutzer geht zum nächsten Schritt weiter.
5. Das Audit ist abgeschlossen. Die App speichert die Ergebnisse in einem Dokument und legt sie dauerhaft ab.

## Beispiel-Audit

Das folgende Beispiel zeigt ein Audit. Es leitet den Benutzer durch eine Sicherheitsprüfung an einer CNC-Maschine. In den Schritten 4 und 5 muss der Benutzer Informationen in die App eingeben.

1. Den Benutzer begrüßen und den Zweck des Audits erklären.
![Begrüßungsschritt des CNC-Sicherheitsaudits ISO 45001 in der Peakboard-Audit-App mit Einleitung, Foto und Mark as done](/assets/2025-06-13/AuditStep1.png)

2. Den Benutzer auffordern, beide Not-Aus-Schalter zu prüfen.
![Peakboard-Audit-App, Schritt Emergeny stop fragt nach beiden Not-Aus-Schaltern, die im Foto der CNC-Maschine eingekreist sind](/assets/2025-06-13/AuditStep2.png)

3. Den Benutzer auffordern, die Schutztür zu testen und sicherzustellen, dass sie einwandfrei funktioniert.
![Peakboard-Audit-App, Schritt Safety door fragt, ob die Schutztür intakt ist und verriegelt, die Tür ist im Foto markiert](/assets/2025-06-13/AuditStep3.png)

4. Den Benutzer auffordern, den Fräskopf per Sichtprüfung zu kontrollieren und seine Beobachtungen in der App festzuhalten.
![Peakboard-Audit-App, Schritt Milling head mit Textfeld No unnormal things found neben einem Foto der Frässpindel](/assets/2025-06-13/AuditStep4.png)

5. Den Benutzer auffordern, den Schmiermittelbehälter zu prüfen und die verbleibende Schmiermittelmenge in der App zu erfassen.
![Peakboard-Audit-App, Schritt Lubricant canister mit Optionen über 50 %, unter 50 % und Almost empty, letztere gewählt](/assets/2025-06-13/AuditStep5.png)

## Audits definieren

Audits werden über zwei Tabellen definiert: `AuditTemplateHeader` und `AuditTemplateItem`. Diese Tabellen legen Struktur und Inhalt jedes Audits fest.

In unserem Beispiel speichern wir diese Tabellen im Peakboard Hub. Es lässt sich aber jede Speicherlösung verwenden, die Peakboard unterstützt.

### Die Tabelle `AuditTemplateHeader`
Die Tabelle `AuditTemplateHeader` ist eine Liste aller Audits. Sie enthält eine Zeile pro Audit. Jede Zeile hat zwei Spalten:


| Spalte | Beschreibung |
| - | - |
| `Name` | Der Name des Audits.
| `Description` | Eine kurze Beschreibung des Audits.

![Peakboard-Hub-Liste AuditTemplateHeader mit den Spalten Name und Description und vier Audits wie WMC01, DEKO-944 und CNCSA1](/assets/2025-06-13/010.png)


### Die Tabelle `AuditTemplateItem`

Die Tabelle `AuditTemplateItem` definiert die Schritte aller Audits. Jede Zeile steht für einen einzelnen Schritt eines Audits. Im Folgenden ein Überblick über alle Spalten dieser Tabelle.

![Peakboard-Hub-Liste AuditTemplateItem, gefiltert auf CNCSA1, mit StepNo, Layout FT01, ENTRY01 oder CHOICE01 und Var-Spalten](/assets/2025-06-13/020.png)

#### Audit-Name
`AuditName` gibt an, zu welchem Audit der Schritt gehört. Die Tabelle `AuditTemplateItem` enthält die Schritte *aller* Audits. Über diese Spalte weiß Peakboard, welche Schritte zu welchem Audit gehören.

Die Spalte `AuditName` muss mit der Spalte `Name` des zugehörigen Audits in der Tabelle `AuditTemplateHeader` übereinstimmen. `CNCSA1` taucht deshalb auch in unserer Beispieltabelle `AuditTemplateHeader` auf.

#### Schrittnummer
`StepNo` gibt die Nummer des Schritts an. Der erste Schritt hat also die `StepNo` 0, der zweite die `StepNo` 1 und so weiter. Über diese Spalte weiß Peakboard, in welcher Reihenfolge die Schritte eines Audits kommen.

#### Layout
`Layout` legt das visuelle Layout des Schritts fest. Unser CNC-Sicherheitsaudit von oben verwendet drei verschiedene Layouts:

| Layout | Beschreibung |
| - | - |
`FT01` | Text und ein Bild. Der Benutzer kann diesen Schritt nur als erledigt markieren. Weitere Eingaben sind nicht möglich.
`ENTRY01` | Text und ein Bild *plus* ein Textfeld. In das Textfeld kann der Benutzer beliebigen Text eingeben.
`CHOICE01` | Text und ein Bild *plus* ein Auswahlformular mit drei Optionen. Darin wählt der Benutzer eine von drei vorgegebenen Optionen aus.

#### Variablen
Die Spalten `Var01` bis `Var05` sind variable Spalten, die die Daten des jeweiligen Schritts enthalten. So funktionieren sie:

Für jedes Layout gilt:
* `Var01` ist der Titel des Schritts.
* `Var02` ist der Anweisungstext des Schritts.

Wenn das Layout `FT01` oder `ENTRY01` ist:
* `Var03` ist die URL eines Bildes, das im Schritt angezeigt wird.

Wenn das Layout `CHOICE01` ist:
* `Var03`, `Var04` und `Var05` sind die drei Auswahloptionen.

Es ist wichtig zu verstehen, wie Layout und Variablen zusammenspielen, denn sie sind der Kern unserer Datenstruktur.

Die drei genannten Layouts sind die, die unser Beispiel verwendet. In der Praxis kommen vielleicht andere oder zusätzliche Layouts zum Einsatz. Bei Bedarf sind auch 10 oder 15 Variablen möglich. Das hängt ganz vom konkreten Anwendungsfall ab.

## Speicherung der Audit-Daten
Wenn ein Audit durchgeführt wird, landen die Daten dieses Audit-Durchlaufs in zwei Tabellen: `AuditHeader` und `AuditItem`. Diese Tabellen speichern die Daten aller Audit-Durchläufe.

### Die Tabelle `AuditHeader`

Die Tabelle `AuditHeader` ist eine Liste aller Audit-Durchläufe. Sie enthält eine Zeile pro Audit-Durchlauf.

![Peakboard-Hub-Liste AuditHeader mit den Spalten TS, Name und State und Auditläufen von WMC02, WMC01 und DEKO-944 mit A](/assets/2025-06-13/030.png)

Ein Überblick über die Spalten:

| Spalte | Beschreibung |
| - | - |
| `TS` | Ein Zeitstempel, wann das Audit gestartet wurde. Diese Spalte ist der Primärschlüssel der Tabelle.
| `Name` | Der Name des Audits. Er entspricht dem Namen in den Tabellen der Audit-Definition (z. B. CNCSA1 für unser CNC-Sicherheitsaudit).
| `State` | Der Bearbeitungsstatus des Audits. Er ist entweder `A` für aktiv oder `D` für erledigt (done). Die Spalte wird automatisch auf `D` gesetzt, sobald alle einzelnen Schritte des Audits den `State` `D` haben (in der Tabelle `AuditItem`).

### Die Tabelle `AuditItem`

Die Tabelle `AuditItem` ist eine Liste aller Schritte aller Audit-Durchläufe. Sie enthält eine Zeile pro Schritt und Audit-Durchlauf.

![Peakboard-Hub-Liste AuditItem mit fünf erledigten Schritten eines Auditlaufs samt TSDone, Input- und Var-Spalten und Layout](/assets/2025-06-13/040.png)

Ein Überblick über die Spalten:

| Spalte | Beschreibung |
| - | - |
| `TS` | Der Zeitstempel des Audit-Durchlaufs, zu dem dieser Schritt gehört. Das ist ein Fremdschlüssel, der auf die Tabelle `AuditHeader` verweist.
| `StepNo` | Die Schrittnummer dieses Schritts. Sie entspricht der Spalte `StepNo` in der Definition des Schritts in der Tabelle `AuditTemplateItem`.
| `State` | Der Bearbeitungsstatus dieses Schritts. Er ist entweder `A` für aktiv oder `D` für erledigt (done).
| `TSDone` | Der Zeitstempel, wann dieser Schritt abgeschlossen wurde (also wann `State` auf `D` gesetzt wurde).
| `Input01` bis `Input05` | Spalten, in denen die vom Benutzer eingegebenen Daten gespeichert werden.
| `Var01` bis `Var05` | Spalten, die den Spalten `Var01` bis `Var05` in der Definition des Schritts in der Tabelle `AuditTemplateItem` entsprechen.
| `Layout` | Das Layout dieses Schritts. Es entspricht der Spalte `Layout` in der Definition des Schritts in der Tabelle `AuditTemplateItem`.

## Fazit

Um eine Audit-Anwendung zu bauen, müssen wir die Architektur der zugrunde liegenden Datenstruktur verstehen: sowohl die Tabellen der Audit-Definition als auch die der Audit-Daten. Genau darum ging es in diesem Artikel. Im [zweiten Teil](/de/grundlagen/audit-app/teil-2/) dieser zweiteiligen Serie erklären wir, wie die eigentliche Anwendung gebaut und das Audit durchgeführt wird.
