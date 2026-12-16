---
title: "wheel.me-Roboter mit Peakboard steuern"
description: "Wir schicken wheel.me-Roboter aus einer Peakboard-Anwendung mit der Funktion NavigateToPositionName an Positionen und bauen einen Leitstand für die Flotte."
date: 2024-07-29 00:00:00 +0200
en_url: /hardware/robots/wheel-me-navigation/
tags: hardware
image: /assets/2024-07-29/title.png
read_more_links:
  - name: Wenn Boards ins Rollen kommen - Teil I - Peakboard und wheel.me-Roboter verbinden
    url: /de/hardware/roboter/wheel-me/
  - name: Website von wheel.me (Englisch)
    url: https://www.wheel.me/
  - name: Peakboard-Extension für wheel.me (Englisch)
    url: https://templates.peakboard.com/extensions/Wheel-Me/en
downloads:
  - name: WheelMePlayground.pbmx
    url: /assets/2024-07-29/WheelMePlayground.pbmx
redirect_from:
  - /de/Wenn-Boards-ins-Rollen-kommen-Teil-II-wheelme-Roboter-mit-Peakboard-navigieren.html
permalink: /de/hardware/roboter/wheel-me-navigation/
---
wheel.me-Roboter fahren zu einer Position, sobald die Funktion `NavigateToPositionName` der wheel.me-Erweiterung mit der Roboter-ID und dem Namen der Zielposition aufgerufen wird. Im zweiten Teil unserer [Roboter](/de/hardware/roboter/)-Reihe rufen wir diese Funktion über Peakboard-Bausteine auf und bauen einen Leitstand für eine wheel.me-Flotte in der Produktion.

Im [ersten Teil](/de/hardware/roboter/wheel-me/) unserer Serie über Peakboard-Anwendungen mit wheel.me haben wir gelernt, wie wir uns mit der wheel.me-API verbinden und Informationen über Stockwerke, Positionen und Roboter abrufen.

In diesem Artikel lernen wir, wie wir die Roboter bewegen und einen Leitstand für die wheel.me-Flotte in einer Produktionsumgebung bauen.
Zur Erinnerung: Wir bleiben beim Stockwerk und den Positionen der Simulationsumgebung, wie sie diese Karte aus dem wheel.me-Portal zeigt:

![Simulierte wheel.me-Etagenkarte für die Peakboard-Navigation, Roboter am Startpunkt WH1 und eine Runde über WP01 bis WP04](/assets/2024-07-29/010.png)

## Den Roboter bewegen

Ein Fahrbefehl an den Roboter wird über eine Funktion gesendet, die die wheel.me-Extension bereitstellt. Genauer gesagt ist die Funktion Teil der Roboter-Datenquelle. Um die Funktion mit Building Blocks auszulösen, verwenden wir den Block **Run Function** und wählen die Roboter-Liste aus. Daraufhin werden alle verfügbaren Funktionen angezeigt.

Um den Roboter zu einer bestimmten Position fahren zu lassen, stehen zwei Funktionen zur Verfügung, je nachdem, ob wir den Namen oder die ID der Position verwenden wollen. In unserem Fall geben wir den Namen an und nehmen daher `NavigateToPositionName`.

![Peakboard-Baustein Run function ruft NavigateToPositionName auf MyRobots mit der ersten Roboter-ID, MyFloorID und WH1 auf](/assets/2024-07-29/020.png)


So funktioniert das Skript:
1. Die ID des Roboters wird aus der ersten Zeile der Roboter-Datenquelle genommen.
2. Die ID des Stockwerks kommt aus einer Variablen, damit das Ganze etwas dynamischer wird.
3. Die Zielposition ist einfach der Name. In unserem Beispiel ist WH1 der Startpunkt, also schicken wir den Roboter damit zurück zum Startpunkt.

Für alle Skript-Fans hier dieselbe Funktion in LUA:

{% highlight lua %}
data.MyRobots.NavigateToPositionName(data.MyRobots.first.ID, data.MyFloorID, 'WH1')
{% endhighlight %}

## Eine Anwendung bauen

In diesem Teil sehen wir uns eine einfache Anwendung an. Angenommen, die Mission des Roboters beginnt immer an der Position WH1, und er soll vier weitere Punkte, WP01 bis WP04, im Kreis anfahren.

Wie der folgende Screenshot zeigt, kann der Benutzer einzelne Positionen aktivieren oder deaktivieren. Ist eine Position deaktiviert, überspringt der Roboter sie und fährt zur nächsten verfügbaren Position. Wenn der Werker an einem Arbeitsplatz fertig ist, klicken wir auf den Button **Next Goal**, um den Roboter zur nächsten Position zu schicken.

Ein Icon neben der Position zeigt an, wo sich der Roboter gerade befindet. Auf der rechten Seite werden die aktuellen Metadaten des Roboters angezeigt (etwa die Koordinaten, die nächste Position und der aktuelle Zustand).

![Peakboard-Designer-Leitstand mit Schaltern und Next-Goal-Buttons für WP01 bis WP04, Start Mission an WH1 und Roboterdaten](/assets/2024-07-29/030.png)

Die Roboter-Informationen auf der rechten Seite sind direkt an die Roboter-Datenquelle gebunden. Sie zeigen, wie sich der Roboter bewegt und an welcher Position er sich gerade befindet.

![Peakboard-Roboterinfo mit Modus Autonomous, Status Navigating und Standort WP03, Text gebunden an MyRobots OperatingMode](/assets/2024-07-29/040.png)

Sehen wir uns an, was hinter dem Button **Start Mission** passiert. In den Building Blocks sehen wir, dass das Skript so arbeitet:
1. Wir prüfen, ob einer der Toggle-Buttons für die Arbeitsplätze aktiv ist.
2. Wir setzen `NextPosition` entsprechend.
3. Wir senden über die wheel.me-API einen Befehl, damit der Roboter zu `NextPosition` fährt.
4. Wir setzen eine separate Variable auf `NextPosition`.

![Peakboard-Skript Start Mission wählt NextPosition anhand aktiver Schalter und ruft NavigateToPositionName auf MyRobots auf](/assets/2024-07-29/050.png)

Die anderen Arbeitsplätze funktionieren ähnlich, prüfen aber nur die jeweils verbleibenden Toggle-Buttons und Arbeitsplätze.

![Peakboard-Skript Next Goal prüft nur Toggle3 und Toggle4, fällt auf WH1 zurück und schickt den Roboter zu NextPosition](/assets/2024-07-29/060.png)

Der folgende Screenshot zeigt das Icon. An jeder Position gibt es ein Icon, und wir setzen es auf `visible = true`, wenn die Position des Icons mit der Position des Roboters übereinstimmt.

![Peakboard-Regel AtWP01 unter Conditional formatting zeigt das Icon, wenn MyRobots CurrentPositionName gleich WP01 ist](/assets/2024-07-29/070.png)

## Ergebnis

Im folgenden Video sehen wir, wie die App funktioniert. Links ist die Peakboard-App, rechts das wheel.me-Webportal.
1. Die Mission wird per Klick auf den Button gestartet.
2. Der Befehl geht an die wheel.me-API, und der Roboter fährt zur neuen Position WP01.
3. Sobald der Roboter die Position WH1 verlassen hat, verschwindet das Icon, und die X/Y-Koordinaten ändern sich laufend.
3. Kurz bevor der Roboter an WP01 ankommt, taucht das Icon auch an der Stelle WP01 in der App auf.

![Peakboard-Leitstand-App neben dem wheel.me-Portal, der Roboter fährt von WH1 zu WP01 mit live aktualisierten X/Y-Werten](/assets/2024-07-29/result.gif)
