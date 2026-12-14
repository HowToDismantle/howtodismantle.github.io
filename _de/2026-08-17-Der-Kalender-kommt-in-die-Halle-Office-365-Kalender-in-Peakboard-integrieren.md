---
title: "Office-365-Kalender in Peakboard einbinden"
description: "Schichtübergaben, Wartungsfenster und Audits stehen in Outlook. Mit der Kalender-Datenquelle von Peakboard bringen wir Office-365-Termine an die Linie."
date: 2026-08-17 00:00:00 +0200
en_url: /microsoft-365/calendars/office-365-calendar/
tags: msgraph office365
image: /assets/2026-08-17/title.png
image_header: /assets/2026-08-17/title.png
bg_alternative: true
read_more_links:
  - name: Die Matrix der Zeit - Office-365-Kalender mit dem Kalender-Control von Peakboard darstellen
    url: /de/microsoft-365/kalender/kalender-control/
  - name: MS Graph API - O365-Gruppenkalender zerlegt
    url: /de/microsoft-365/kalender/gruppenkalender/
  - name: MS Graph API - Zugriff auf die Raumkalender des Unternehmens
    url: /de/microsoft-365/kalender/raumkalender/
  - name: MS Graph API - Grundlagen und erste Schritte
    url: /de/microsoft-365/graph-api/grundlagen/
  - name: Kanban auf dem nächsten Level - Microsoft Planner als Power-Up für Peakboard
    url: /de/microsoft-365/graph-api/microsoft-planner/
  - name: Artikel rund um Office 365
    url: /de/microsoft-365/
redirect_from:
  - /de/Der-Kalender-kommt-in-die-Halle-Office-365-Kalender-in-Peakboard-integrieren.html
permalink: /de/microsoft-365/kalender/office-365-kalender/
---
Die Office-365-Kalender-Datenquelle in Peakboard liest die Termine eines persönlichen, geteilten oder Gruppenkalenders aus Outlook ganz ohne selbst geschriebene Graph-Aufrufe, sodass Schichtübergaben, Wartungsfenster und Audits auf einem Bildschirm an der Linie erscheinen. In diesem Artikel binden wir einen Gruppenkalender an und sehen uns die Spalten an, die die Datenquelle liefert. Unser nächster Artikel bringt sie ins [Kalender-Control](/de/microsoft-365/kalender/kalender-control/).

Ein Kalender wirkt wie das bürotypischste aller Bürowerkzeuge - etwas für Besprechungsräume und HR-Onboarding-Termine, nicht für die Linie. In der Praxis läuft aber auch der Shopfloor nach Terminplänen: Schichtübergabe um sechs, geplante Wartungsfenster am Dienstagmorgen, Lieferantenaudits, die Wochen im Voraus gebucht sind, ein Schulungsraum, um den sich drei Gruppen reißen, ein rollierender Reinigungsplan über alle Maschinen. Nichts davon steht im MES; das meiste steht im Outlook-Kalender von irgendjemandem. Holen wir diese Einträge auf einen Peakboard-Bildschirm neben der Linie, sieht der Werker, was demnächst passiert und wann, ohne per Alt-Tab in Outlook zu wechseln. Ein Hinweis, bevor wir einsteigen: Wir haben [eine Version dieser Geschichte schon vor Jahren geschrieben](/de/microsoft-365/kalender/raumkalender/), als der einzige Weg zum Kalender ein selbstgebauter MS-Graph-Aufruf war, und diesen Artikel würden wir heute nicht mehr als Weg empfehlen. Peakboard bringt inzwischen eine richtige, native Office-365-Kalender-Datenquelle mit, und genau die verwenden wir hier. Falls Peakboard noch nicht mit Office 365 verbunden ist, ist [Erste Schritte mit den neuen Office-365-Datenquellen](/de/microsoft-365/office-365-datenquellen/) die Voraussetzung - der Artikel führt durch die einmalige App-Registrierung und das Consent-Prozedere, danach taucht die Datenquelle, die wir in diesem Artikel verwenden, einfach in der Liste auf.

## Persönliche Kalender und Gruppenkalender

Office-365-Kalender gibt es in zwei Varianten, und Peakboard kann beide lesen. Die erste ist der persönliche Kalender, der an einem Benutzerkonto hängt - der, den wir sehen, wenn wir Outlook öffnen und uns eine Reihe von Meetings entgegenstarrt. Die zweite ist ein gemeinsamer Kalender, der zu einer Microsoft-365-Gruppe gehört, die wiederum hinter jeder SharePoint-Teamwebsite und jedem Team in Teams steht. Für einen Bildschirm an der Linie interessiert uns in der Regel nicht der Terminkalender einer einzelnen Person; wir wollen den gemeinsamen Terminplan, der die Linie selbst abbildet. In unserem Beispiel ist das der Gruppenkalender einer Microsoft-365-Gruppe namens **Factory Floor**, in dem Schichtübergaben, Wartungsfenster und Schulungen nebeneinander gebucht sind.

![Der Gruppenkalender Factory Floor in Outlook mit sichtbaren Schichtübergaben, Wartungsfenstern und Schulungen](/assets/2026-08-17/office-365-factory-floor-group-calendar.png)

Um diesen Kalender im Designer anzubinden, fügen wir eine Office-365-Kalender-Datenquelle hinzu und wählen den Gruppenkalender aus der Dropdown-Liste aus.

![Office-365-Kalender-Datenquelle im Peakboard Designer mit ausgewähltem Gruppenkalender Factory Floor und konfiguriertem dynamischem Zeitraum](/assets/2026-08-17/peakboard-designer-office-365-calendar-data-source-configuration.png)

Das Detail, bei dem es sich lohnt innezuhalten, ist der Zeitraum. Die Datenquelle muss wissen, wie weit zurück und wie weit voraus sie Einträge abrufen soll; mit einem fest eingetragenen Datum verliert sie still und leise an Relevanz, sobald wir das Projekt aus der Hand geben. Die Lösung besteht darin, die Grenzen als dynamische Lua-Ausdrücke anzugeben, die bei jeder Aktualisierung der Datenquelle neu ausgewertet werden. Für unseren Kalender setzen wir das Feld **from** auf vorgestern und das Feld **to** auf zwei Monate in der Zukunft, sodass sowohl vergangene als auch kommende Termine im Blick bleiben:

```lua
-- from
return date.tostring(date.addday(data.DateTime.getluadate(), -2), 'yyyy-MM-dd HH:mm:ss')

-- to
return date.tostring(date.addday(data.DateTime.getluadate(), 60), 'yyyy-MM-dd HH:mm:ss')
```

Das andere Feld, das wir vor dem Speichern prüfen sollten, ist die Zeitzone. Office 365 speichert Termine intern in UTC, und die Datenquelle braucht die lokale Zone, um sie wieder zur richtigen Uhrzeit anzuzeigen. Deshalb setzen wir sie auf die Zeitzone des Standorts und nicht auf den Standardwert, den der Designer vorschlägt.

## Das Ergebnis

Sobald die Datenquelle konfiguriert ist, zeigt der Vorschaubereich des Designers genau das, was wir zur Laufzeit bekommen werden - eine Zeile pro Termin, nach Datum sortiert, mit fünf Spalten, die jeden Eintrag beschreiben.

![Vorschaubereich der Office-365-Kalender-Datenquelle mit den Spalten Subject, Start, End, Body und Location für die Einträge des Gruppenkalenders Factory Floor](/assets/2026-08-17/peakboard-designer-office-365-calendar-data-source-preview.png)

Die Spalten entsprechen dem, was wir von jeder Kalender-App kennen:

- **Subject** ist der Titel des Eintrags - "Soft Strip-Out Briefing", "Weekly Site Coordination", "Fire Safety & Emergency Drill" und so weiter. Das naheliegende Feld, um es an eine Liste oder eine Überschrift auf dem Bildschirm zu binden.
- **Start** und **End** sind die Zeitstempel des Termins im Format `yyyy.MM.dd HH:mm:ss`. Die Datenquelle hat sie bereits in die zuvor gewählte Zeitzone umgerechnet, sodass wir sie ohne weitere Konvertierung direkt formatieren und filtern können.
- **Body** ist die ausführliche Beschreibung des Eintrags. Hier steht `Not available in preview`, weil Peakboard den Text erst zur Laufzeit abruft - eine vernünftige Voreinstellung, da Bodys mehrere Megabyte HTML umfassen können, aber gut zu wissen, wenn wir uns wundern, warum die Spalte im Designer leer aussieht.
- **Location** ist der Raum, die Halle oder der Bereich, für den der Termin gebucht ist. Auf einem großen Gelände mit vielen Arbeitsbereichen ist das die Spalte, die die Liste erst wirklich nützlich macht: Neben dem Subject gebunden, sieht der Werker auf einen Blick, ob der nächste Eintrag in Production Hall A oder draußen am Umspannwerk stattfindet.

Ab hier ist es die übliche Peakboard-Gestaltungsübung - die Spalten an eine gestaltete Liste binden, nach Tag gruppieren, eine Ampel über den jeweils nächsten Eintrag steuern oder die Liste mit einer Uhr kombinieren, sodass der Bildschirm immer zeigt, was gerade passiert und was als Nächstes kommt. Oder, da ein Kalender meist dann am besten aussieht, wenn er auch wie ein Kalender aussieht, übergeben wir dieselbe Datenquelle an das eigens dafür gebaute Kalender-Control von Peakboard - genau darum geht es im Folgeartikel [Die Matrix der Zeit - Office-365-Kalender mit dem Kalender-Control von Peakboard darstellen](/de/microsoft-365/kalender/kalender-control/). Der Terminplan, der früher in Outlook lebte, ist jetzt Teil der Linie.
