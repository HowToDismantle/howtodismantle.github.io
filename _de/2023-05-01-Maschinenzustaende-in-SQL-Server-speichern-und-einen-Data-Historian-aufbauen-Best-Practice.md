---
title: "Maschinenzustände im SQL Server speichern und Historian aufbauen"
seo_title: "Maschinenzustände im SQL Server als Historian speichern"
description: "Maschinenzustände wie Läuft und Steht im SQL Server: Wir entwerfen die Tabellen, setzen neue Zustände per Stored Procedure und rufen sie aus Peakboard auf."
date: 2023-05-01 12:00:00 +0200
en_url: /data-integration/sql-server/machine-states/
tags: sqlserver bestpractice
image: /assets/2023-05-01/title.png
redirect_from:
  - /de/Maschinenzustaende-in-SQL-Server-speichern-und-einen-Data-Historian-aufbauen-Best-Practice.html
permalink: /de/datenintegration/sql-server/maschinenzustaende/
---
Ein Historian für Maschinenzustände speichert jeden Zustandswechsel, etwa Läuft oder Steht, als Zeile mit Zeitstempel, sodass sich Laufzeiten und Stillstände später berechnen lassen. In diesem Artikel entwerfen wir die Tabellen im SQL Server, schreiben eine Stored Procedure, die einen neuen Zustand setzt, und rufen sie aus einer Peakboard-Anwendung auf. Unser [Artikel zur Auswertung mit SQL](/de/datenintegration/sql-server/sql-historian/) wertet die Daten anschließend aus.

## Was sind Maschinenzustände und wozu ein Data Historian?

Peakboard wird häufig genutzt, um verschiedene Zustände von Objekten zu erfassen. Dazu gehören der Zustand einer Maschine (läuft, gestoppt), der Zustand einer Person (arbeitet, macht Pause) oder der Zustand einer Tür (offen, geschlossen). Im industriellen Umfeld gibt es unzählige Beispiele, in denen eine Historie der Zustandswechsel nützlich ist. Meist liegt das daran, dass sich auf Basis dieser Historie Datenanalysen durchführen lassen, die Fragen beantworten wie "Wie lange ist die Maschine insgesamt gelaufen?" oder "Wie viel Arbeitszeit hat diese Person diese Woche insgesamt geleistet?".

Dieser Artikel erklärt das grundlegende Muster, nach dem sich der Zustand einer Maschine in einer Datenbank speichern lässt. In der Praxis kann es etwas komplizierter werden, aber das Grundmuster bleibt immer dasselbe.

## Welche Tabellen werden benötigt?

Für das Grundmuster brauchen wir zwei Tabellen.

Die erste Tabelle ist `Machines`, in der wir die Maschineninformationen speichern. Sie hat eine Zeile pro Maschine und enthält zum Beispiel den Maschinennamen und den aktuellen Zustand. Die übrigen Spalten in diesem Screenshot können wir ignorieren, sie gehören zu einem anderen Beispiel.

![SQL-Server-Tabelle Machines für einen Peakboard-Data-Historian mit den Spalten MachineName, State, OKQuantity und Locked](/assets/2023-05-01/title.png)


Hier ein paar Beispieldaten. Wir beschreiben drei Maschinen, von denen eine gerade läuft.

![SQL-Server-Abfrageergebnis der Tabelle Machines für Peakboard, DRILLING01 im Zustand RUN, DRILLING02 und 03 auf STOP](/assets/2023-05-01/011.png)

Die zweite Tabelle ist `MachineStateHistory`, in der wir die Zustandswechsel speichern. Wie im Screenshot zu sehen, gibt es eine abstrakte Identity-Spalte `ID`, die als abstrakter Primärschlüssel dient. `TS` ist der Zeitstempel, zu dem ein neuer Zustand gesetzt wird, `MachineName` ist der Name der Maschine, deren Zustand sich ändert, und `State` ist der neue Zustand selbst.

![SQL-Server-Tabelle MachineStateHistory für Peakboard mit Identitätsspalte ID, datetime-Spalte TS, MachineName und State](/assets/2023-05-01/020.png)

## Wie wird ein neuer Zustand gesetzt?

Wenn eine Maschine in einen neuen Zustand wechselt, _könnten_ wir einfach UPDATE- und INSERT-Befehle an die Datenbank schicken, um den neuen Zustand einzutragen. Das tun wir aber nicht. Stattdessen bauen wir eine Stored Procedure (SP), die diese Aufgabe übernimmt, und rufen sie auf. Wer noch nie eine SP gebaut hat, findet dazu im Netz zahlreiche Anleitungen.

Hier der Code unserer einfachen SP. Der Aufrufer übergibt den Maschinennamen und den neuen Zustand. Die SP ändert dann den Zustand der Maschine in der Tabelle `Machines` und fügt eine Zeile in die Tabelle `MachineStateHistory` ein, die den neuen Zustandswechsel abbildet.

{% highlight sql %}
CREATE PROCEDURE [dbo].[SetNewState]
	@MachineName nvarchar(20),
	@State nvarchar(20)
AS
BEGIN
	
	Update Machines set state=@State where machinename=@MachineName
	insert into MachineStateHistory (TS, MachineName, State) 
  	values(getdate(),@MachineName, @State)

END
{% endhighlight %}

## Warum eine Stored Procedure statt direkter Updates?

SPs haben viele Vorteile gegenüber direkten Updates:

* Die Logik eines Zustandswechsels ist an genau einer Stelle implementiert und wird dort gepflegt. In einer perfekten Welt dürfte kein Aufrufer die Daten direkt ändern. Stattdessen müssten alle über die SP gehen. So hat die SP die volle Kontrolle und sorgt für Konsistenz.
* Der Zustandswechsel ist eine einzige Transaktion. Entweder finden beide Datenänderungen statt oder keine von beiden. So ist sichergestellt, dass jeder Zustandswechsel immer einen Eintrag in der Tabelle zur Nachverfolgung der Zustandswechsel hat.
* Was die Datenbankressourcen angeht, ist das der schnellste Weg, einen Zustandswechsel zu erfassen, denn der Aufruf dieser SP erfordert nur einen einzigen Aufruf. In der Praxis sind solche SPs etwas komplexer und führen bei einem einzigen Zustandswechsel manchmal Dutzende Datenbankaufrufe aus. Wenn Geschwindigkeit zählt, kann das Einsparen von Datenbankressourcen also viel ausmachen.

## Wie wird die Stored Procedure aus Peakboard aufgerufen?

Nachdem der Datenbankteil steht, sehen wir uns den Peakboard-Teil an. Ein typisches Muster ist, die Tabelle `Machines` über eine Datenquelle abzurufen. Die Daten werden für die Visualisierung ohnehin meist gebraucht.

![Peakboard-SQL-Server-Datenquelle MyMachines mit der Abfrage Select * from machines und einer Vorschau dreier Bohrmaschinen](/assets/2023-05-01/030.png)

Hier ein Beispiel, in dem wir unsere SP mit einem Start-/Stopp-Button aufrufen. Für den Aufruf von SPs gibt es einen eigenen Block. Wir wählen einfach die SP aus und geben dann den Maschinennamen und den neuen Zustand ein (der Start-Button sendet den Zustand RUN, der Stopp-Button den Zustand STOP).
Nach dem Aufruf der SP aktualisieren wir die Datenquelle, damit der neue Zustand erneut aus der Datenbank geholt wird:

![Peakboard-Skripteditor des Start-Buttons ruft die Stored Procedure SetNewState mit Drilling01 und RUN auf, danach reload list](/assets/2023-05-01/032.png)

Nachdem wir ein wenig mit Start und Stopp herumgespielt und unsere SP ein paarmal aufgerufen haben, füllt sich die Historientabelle mit Daten wie diesen:

![SQL-Server-Abfrage auf MachineStateHistory mit von Peakboard geschriebenen Zeitstempeln und RUN- und STOP-Wechseln](/assets/2023-05-01/035.png)

## Fazit

Das Beispiel zeigt, wie sich eine Tabelle zum Speichern von Zustandswechseln aufbauen und befüllen lässt. Natürlich können echte Daten etwas komplizierter sein (mehr Zustände, mehr Logik, mehr Einschränkungen), aber das Grundmuster ist meist dasselbe. Für diese Art von Datenänderungen sind SPs ein sehr mächtiges und leicht verständliches Werkzeug.
