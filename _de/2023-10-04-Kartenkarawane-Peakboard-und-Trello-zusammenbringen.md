---
title: "Trello mit Peakboard verbinden"
description: "Trello-Boards auf einem Peakboard-Bildschirm: Wir holen API-Schlüssel und Token, lesen Trello-Listen mit Label-Farben und legen aus Peakboard neue Karten an."
date: 2023-10-04 12:00:00 +0200
en_url: /data-integration/rest-api/trello/
tags: api
image: /assets/2023-10-04/title.png
read_more_links:
  - name: Die Grundlagen von Trello (Englisch)
    url: https://trello.com/guide/trello-101
  - name: Trello-Extension für Peakboard (Englisch)
    url: https://templates.peakboard.com/extensions/Trello/en
downloads:
  - name: trello.pbmx
    url: /assets/2023-10-04/trello.pbmx
redirect_from:
  - /de/Kartenkarawane-Peakboard-und-Trello-zusammenbringen.html
permalink: /de/datenintegration/rest-api/trello/
---
Peakboard liest und ändert Trello-Boards über die REST-API von Trello, angemeldet mit API-Schlüssel und Token, sodass Listen und Karten auf einem Bildschirm in der Fertigung angezeigt und bearbeitet werden können. In diesem Artikel laden wir Trello-Listen in Styled Lists mit Kartentiteln und Label-Farben und ergänzen Buttons, um das Board zu aktualisieren und neue Karten anzulegen. Weitere APIs liegen in unserem Ordner [REST API](/de/datenintegration/rest-api/).

[Trello](https://trello.com) ist ein kollaboratives Online-Tool zum Erstellen von Listen. In diesem Artikel sehen wir uns an, wie wir ein Peakboard-Dashboard bauen, das Trello-Listen anzeigen und verändern kann.

Das ist der Ablauf in diesem Artikel:

1. **Einen API Key und ein Token von Trello besorgen.** Unsere Peakboard Box braucht beides, um sich bei Trello zu authentifizieren.
2. **Datenquellen für die Trello-Listen anlegen.** Über diese Datenquellen lesen und schreiben wir die Trello-Listen.
3. **Styled Lists für die Trello-Listen anlegen.** Damit visualisieren und bearbeiten wir die Trello-Listen.
   1. **Den Kartentitel hinzufügen.** So sehen wir den Namen einer Trello-Karte.
   2. **Eine Anzeige für die Label-Farbe hinzufügen.** So sehen wir die Label-Farbe einer Trello-Karte.
   3. **Einen *Move*-Button hinzufügen.** Mit diesem Button verschieben wir eine Trello-Karte von einer Liste in eine andere.
   4. **Einen *Delete*-Button hinzufügen.** Mit diesem Button löschen wir eine Trello-Karte aus einer Liste.
5. **Einen *Refresh All*-Button hinzufügen.** Mit diesem Button aktualisieren wir alle Trello-Listen manuell.
6. **Einen *Create New*-Button hinzufügen.** Mit diesem Button fügen wir einer Liste eine neue Trello-Karte hinzu.

Dieser Artikel setzt voraus, dass die [Grundlagen von Trello](https://trello.com/guide/trello-101) bereits bekannt sind.

Für die Integration von Trello in Peakboard wird die [Trello-Extension](https://templates.peakboard.com/extensions/Trello/en) benötigt.


## Einen API Key und ein Token von Trello besorgen

Wir brauchen einen API Key und ein Token von Trello. Damit kann sich unsere Peakboard Box bei Trello authentifizieren.

Im ersten Schritt legen wir in Trello ein neues Power-Up an. Das geht im [Power-Ups-Adminportal](https://trello.com/power-ups/admin).

![Trello-Adminseite Power-Ups and Integrations mit markiertem Button New, um ein Power-Up für den Peakboard-Zugriff anzulegen](/assets/2023-10-04/010.png)

Sobald unser Power-Up angelegt ist, können wir dafür einen API Key generieren.

![Trello-Einstellungen von MyPowerUp mit markiertem Menüpunkt API key und dem Button Generate a new API key für Peakboard](/assets/2023-10-04/020.png)

Wir notieren uns den API Key. Danach generieren wir ein Token für unser Power-Up und notieren es ebenfalls.

![Trello-Seite API key mit verdecktem API-Key-Feld und markiertem Link Token zum Erzeugen eines Benutzer-Tokens für Peakboard](/assets/2023-10-04/030.png)

Weitere Informationen zu diesen Schritten finden sich in der [Dokumentation von Trello](https://developer.atlassian.com/cloud/trello/guides/rest-api/api-introduction/#managing-your-api-key).


## Datenquellen anlegen

So sieht unser Beispiel-Board in Trello aus:

![Trello-Board Go-to-Market Drillingmachine 2000 mit den Listen To Do, Work in Progress und Done als Peakboard-Datenquelle](/assets/2023-10-04/040.png)

Wir legen für jede Liste in unserem Board eine Datenquelle an, insgesamt also drei Datenquellen.

### Eine Datenquelle anlegen

Wir legen die Datenquelle für unsere Liste *To Do* an. Für die beiden anderen Listen läuft es genauso.

Zuerst legen wir eine neue Datenquelle vom Typ *Trello Cards* an.

![Peakboard-Designer-Menü Add data source, über Extensions und Trello geöffnet bis zur Datenquelle Trello Cards](/assets/2023-10-04/060.png)

Dann füllen wir die Eigenschaften der Datenquelle aus:

* `AppKey` ist unser API Key von vorhin.
* `UserToken` ist unser Token von vorhin.
* `BoardName` ist der Name unseres Trello-Boards.
* `ListName` ist der Name unserer Trello-Liste.

![Peakboard-Datenquelle Trello Cards MyTrelloToDo mit AppKey, UserToken, BoardName und ListName To Do samt Kartenvorschau](/assets/2023-10-04/050.png)

Anschließend wiederholen wir das Ganze, um die Datenquellen für die beiden anderen Listen anzulegen.


## Das fertige Dashboard

Das Dashboard, das wir bauen, ist etwas verschachtelt. Deshalb werfen wir schon jetzt einen Blick auf das fertige Ergebnis, um zu sehen, wie alles zusammenspielt.

![Fertiges Peakboard-Trello-Dashboard mit Listen To Do, WiP und Done, Verschiebe- und Delete-Buttons und Bildschirm Create New](/assets/2023-10-04/070.png)

{% comment %}
Maybe actually just put the GIF here.
{% endcomment %}

Für einen genaueren Blick steht auch [das Dashboard](/assets/2023-10-04/trello.pbmx) zum Download bereit. Die Vorschau funktioniert allerdings nicht, weil API Key und Token entfernt wurden.

Wir gehen nicht jeden Schritt beim Bau dieses Dashboards im Detail durch, sondern konzentrieren uns auf die Trello-spezifischen Teile.

## Styled Lists anlegen

Zuerst legen wir drei Styled Lists an, eine für jede unserer Datenquellen.

Das Template unserer Styled List besteht aus drei Teilen:
1. **Dem Text, der den Namen der Trello-Karte anzeigt.**
2. **Der Ellipse, die die Label-Farbe der Trello-Karte anzeigt.**
3. **Einem Move-Button (bei den ersten beiden Listen) oder einem Delete-Button (bei der dritten Liste).**

Sehen wir uns diese Teile der Reihe nach an.


### Den Kartennamen hinzufügen

Für den Kartennamen verwenden wir ein Text-Control. Als Text setzen wir die Spalte *Name* unserer Datenquelle.

![Peakboard-Designer-Dialog Edit template bindet das Textelement der Karte an die Spalte Name der Datenquelle MyTrelloToDo](/assets/2023-10-04/073.png)

### Die Anzeige für die Label-Farbe hinzufügen

Für die Anzeige der Label-Farbe verwenden wir ein Ellipse-Control. Damit es seine Aufgabe erfüllt, versehen wir die Ellipse mit einer bedingten Formatierung.

![Peakboard-Designer-Dialog Edit template mit ausgewählter grüner Ellipse als Label-Anzeige und Button für die Formatierung](/assets/2023-10-04/075.png)

{% comment %}
Change to checking color directly in future if possible.
{% endcomment %}

Wir fügen eine Regel hinzu, die das Label einer Karte prüft und die Anzeige auf die Farbe dieses Labels umstellt.

Wir wissen zum Beispiel, dass unser Label "Offline" in Trello grün ist. Also fügen wir eine Regel für die bedingte Formatierung hinzu, die besagt: "Wenn das Label 'Offline' ist, dann wird die Anzeige grün."

![Peakboard-Regel Offline in der bedingten Formatierung färbt die Ellipse grün, wenn die Spalte Labels Offline enthält](/assets/2023-10-04/080.png)


### Move- und Delete-Buttons hinzufügen

Für die Move- und Delete-Buttons verwenden wir jeweils ein Button-Control. Ihre Funktion bekommen die Buttons über ein Tapped-Event.

![Peakboard-Designer-Dialog Edit template mit ausgewähltem Verschiebe-Button und markiertem Symbol für das Tapped-Event-Skript](/assets/2023-10-04/090.png)

Hier das Skript für den Move-Button:

{% highlight lua %}

local mycard = data.MyTrelloToDo[screens['Screen1'].MyToDoListView.getindex(this)].CardId

data.MyTrelloToDo.movecard(
   mycard, -- String - The ID of the card
   'Work in Progress' -- String - The name of the list that the card should be moved to
)

data.MyTrelloToDo.reload()
data.MyTrelloWiP.reload()

{% endhighlight %}

Das Skript speichert zuerst die ID der zu verschiebenden Karte in `mycard`. Dann ruft es die Funktion `movecard` auf, um diese Karte in die nächste Liste zu verschieben. Zum Schluss lädt es beide betroffenen Listen neu.

Hier das Skript für den Delete-Button:

{% highlight lua %}

local mycard = data.MyTrelloDone[screens['Screen1'].MyDoneListView.getindex(this)].CardId

data.MyTrelloDone.delete(
   mycard -- String - The ID of the card that should be deleted.
)

data.MyTrelloDone.reload()

{% endhighlight %}

Das Skript speichert zuerst die ID der zu löschenden Karte. Dann ruft es die Funktion `delete` auf, um die Karte zu löschen. Zum Schluss lädt es die betroffene Liste neu.


## Den *Refresh All*-Button hinzufügen

Für unseren *Refresh All*-Button verwenden wir ein Button-Control. Wir fügen ein einfaches Tapped-Event hinzu, das alle drei Datenquellen neu lädt.

{% comment %}
![Peakboard Designer mit ausgewähltem Button Refresh All unter den Trello-Listen und markiertem Symbol für das Tapped-Event](/assets/2023-10-04/110.png)
{% endcomment %}

![Peakboard-Building-Blocks-Skript des Buttons Refresh All mit reload list für MyTrelloDone, MyTrelloToDo und MyTrelloWiP](/assets/2023-10-04/100.png)


## Den *Create New*-Button hinzufügen

Unser *Create New*-Button wechselt auf einen zweiten Bildschirm, auf dem die neue Karte angelegt wird. Deshalb legen wir zuerst einen neuen, leeren Bildschirm namens `CreateNew` an.

Dann fügen wir ein Button-Control mit einem Tapped-Event hinzu, das einfach auf den Bildschirm `CreateNew` wechselt.

![Peakboard-Designer-Kontextmenü Screens mit markiertem Add screen sowie der Button Create New mit Symbol für das Tapped-Event](/assets/2023-10-04/120.png)

![Peakboard-Building-Block show screen mit dem Titel CreateNew im Tapped-Event des Buttons Create New für den Wechsel](/assets/2023-10-04/130.png)


## Den Bildschirm *Create new* bauen

Jetzt bauen wir `CreateNew`. Wir fügen zwei Textbox-Controls hinzu: eines für den Betreff der neuen Karte und eines für ihre Beschreibung.

Bei beiden Textboxen aktivieren wir die Option *Used in scripting* und vergeben einen Control-Namen. Diese Control-Namen verwenden wir in unserem Skript.

![Peakboard-Designer-Bildschirm CreateNew mit Textfeldern Subject und Description, Used in scripting und Name txtSubject](/assets/2023-10-04/140.png)


Hier das Skript für den Button *Create Card*. Es ruft zuerst die Funktion `addcard` auf. Diese übernimmt Name und Beschreibung aus unseren Textboxen und verwendet unsere erste Trello-Liste als Zielliste. Danach wechselt das Skript den Bildschirm und lädt die betroffene Liste neu.

![Peakboard-Building-Blocks-Skript führt addcard mit txtSubject, txtBody und Zielliste To Do aus und zeigt danach Screen1 an](/assets/2023-10-04/150.png)

Unser Cancel-Button hat ein einfaches Tapped-Event, das die Peakboard Box einfach zurück auf den Hauptbildschirm wechseln lässt.

![Peakboard-Building-Block show screen mit dem Titel Screen1 für den Cancel-Button, der zum Hauptbildschirm zurückkehrt](/assets/2023-10-04/160.png)


## Fazit

Das war's! Wir haben jetzt ein Dashboard, das Trello-Listen anzeigt, Karten zwischen Trello-Listen verschiebt, Karten aus einer Trello-Liste löscht und sogar neue Karten zu einer Trello-Liste hinzufügt.

Hier noch einmal das [fertige Dashboard](/assets/2023-10-04/trello.pbmx), aus dem API Key und Token entfernt wurden. Ein Blick hinein und ein eigener Test lohnen sich!

{% comment %}
## The finished product

Here's a video that demonstrates all the features of this dashboard:

![Demo des Peakboard-Trello-Dashboards: Karten zwischen To Do, WiP und Done verschieben, löschen und neue Trello-Karte anlegen](/assets/2023-10-04/foo.gif)
{% endcomment %}
