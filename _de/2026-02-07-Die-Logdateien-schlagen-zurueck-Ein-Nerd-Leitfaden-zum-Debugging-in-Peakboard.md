---
title: "Peakboard-Anwendungen mit Logdateien debuggen"
description: "Peakboard-Anwendungen debuggen: Wir lesen die Logmeldungen in Vorschau und Runtime, überwachen Datenartefakte im Debug-Panel von 4.1 und rufen Funktionen auf."
date: 2026-02-07 00:00:00 +0000
en_url: /administration/log-files-debugging/
tags: bestpractice administration
image: /assets/2026-02-07/title.png
image_header: /assets/2026-02-07/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um Organisation & Administration
    url: /de/administration/
  - name: Artikel rund um Best Practices (Englisch)
    url: /category/bestpractice
downloads:
  - name: DebugDemo.pbmx
    url: /assets/2026-02-07/DebugDemo.pbmx
redirect_from:
  - /de/Die-Logdateien-schlagen-zurueck-Ein-Nerd-Leitfaden-zum-Debugging-in-Peakboard.html
permalink: /de/administration/logdateien-debugging/
---
Peakboard-Anwendungen werden mit den Logmeldungen debuggt, die die Runtime für fast jede Aktivität und jeden Fehler schreibt, und seit Version 4.1 mit dem Debug-Panel, das den aktuellen Zustand von Datenquellen und Variablen zeigt und Funktionen auf Wunsch aufruft. In diesem Artikel sehen wir uns beides an, in der Vorschau des Designers und auf einer Box. Weitere Artikel liegen in unserem Ordner [Administration](/de/administration/).

Mit der neuen Version 4.1 hat das Peakboard-Entwicklungsteam das Debugging von Peakboard-Anwendungen auf eine ganz neue Stufe gehoben. Bis dahin stützte sich das Debugging hauptsächlich auf Log-Meldungen. Diese erzeugt die Peakboard Runtime Engine automatisch für nahezu jede Aktivität und natürlich für jeden auftretenden Fehler. Daneben gibt es Info-Meldungen, die die Anwendung selbst erzeugen kann und die sowohl in der Vorschau als auch zur Laufzeit in den Stapel der Log-Meldungen geschrieben werden. Log-Meldungen lassen sich auch von den Boxen abrufen.

In diesem Artikel geht es um das Debug-Panel, das sich perfekt eignet, um die Datenartefakte eines Peakboard-Projekts zu beobachten, und das Testern Zugriff auf Funktionen gibt, um sie manuell aufzurufen.

## Normale Log-Meldungen

Zur Erinnerung für alle, die neu im Peakboard-Debugging sind: Alle Anwendungsmeldungen sind im Vorschaumodus über den entsprechenden Button erreichbar. Auf der rechten Seite erscheint ein Panel, in dem sich alle Anwendungsmeldungen filtern lassen, die die Peakboard-Anwendung zuletzt erzeugt hat. Ein schöner Profi-Tipp: Ganz rechts oben gibt es einen Button, mit dem sich das Panel von seiner Position am rechten Rand lösen lässt. Danach können wir das Panel frei verschieben, wenn wir es lieber an einer anderen Stelle haben möchten.

![Symbolleiste der Peakboard Runtime, ein roter Pfeil zeigt auf das Warndreieck, das das Panel mit Log-Meldungen öffnet](/assets/2026-02-07/peakboard-log-messages-panel.png)

![LOG-Panel der Peakboard Runtime mit Filtern und einem Skriptfehler, ein Pfeil zeigt auf den Button zum Abdocken](/assets/2026-02-07/peakboard-detached-log-panel.png)

## Das Debug-Panel

Wirklich neu seit Version 4.1 ist das Debug-Panel, das über den entsprechenden Button erreichbar ist.

![Symbolleiste der Peakboard Runtime im Preview, ein roter Pfeil zeigt auf das Tabellensymbol, das das neue Debug-Panel öffnet](/assets/2026-02-07/peakboard-debug-panel-button.png)

In einem hierarchischen Baum finden wir alle Datenartefakte wie Datenquellen, Dataflows unterhalb der Datenquellen, skalare Variablen und Variablenlisten. Bei Datenquellen sehen wir einige Metadaten, etwa den letzten Ladevorgang und, noch wichtiger, die Zeit, die das Laden der Daten gedauert hat, und natürlich die Daten selbst. Mit dem Refresh-Button können wir die Datenquelle erneut anstoßen. Eventuelle Fehlermeldungen erscheinen direkt unterhalb der Datentabelle.

![Peakboard-Debug-Panel mit der Datenquelle MyPositions: Ladezeiten, letzter Reload, Zeilenanzahl und Vorschau der Daten](/assets/2026-02-07/peakboard-debug-data-source-details.png)

Skalare Variablen werden gesammelt in einer eigenen Tabelle angezeigt. Bei Variablenlisten funktioniert alles genauso wie bei Datenquellen.

![Peakboard-Debug-Panel listet skalare Variablen wie MyFloorID und LastPosition mit Typ, Wert und letzter Änderung auf](/assets/2026-02-07/peakboard-debug-scalar-variables.png)

## Funktionen

Funktionen können wir manuell ausführen, indem wir auf den Play-Button klicken. Bei Funktionen mit Parametern lassen sich die Werte über die zugehörigen Textfelder eintragen. Alle Fehlermeldungen erscheinen direkt unterhalb der Funktion. Wichtig zu wissen: Refresh-Skripte, die manuell ausgelöst werden, aktualisieren die Datenquelle nicht. Sie führen nur das Refresh-Skript erneut auf den Daten aus, die bereits vorhanden sind.

![Peakboard-Debug-Panel führt die Funktion NextGoal mit Parameterfeld FromPosition aus, darunter steht ein Skriptfehler](/assets/2026-02-07/peakboard-debug-functions-execution.png)
