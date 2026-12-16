---
title: "Eigene Dialoge in Peakboard bauen"
description: "Eigene Dialoge in Peakboard sind modale Fenster, die Anwender erst beantworten müssen. Wir fügen die Controls und die Bausteine zum Öffnen und Schließen hinzu."
date: 2025-08-24 05:00:00 +0300
en_url: /ui-design/custom-dialogs/
tags: ui bestpractice
image: /assets/2025-08-24/title.png
image_header: /assets/2025-08-24/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um UI
    url: /de/ui-design/
downloads:
  - name: CustomDialogs.pbmx
    url: /assets/2025-08-24/CustomDialogs.pbmx
redirect_from:
  - /de/Peakboard-UI-Hacks-Eigene-Dialoge-auf-dem-naechsten-Level.html
permalink: /de/ui-design/eigene-dialoge/
---
Ein eigener Dialog in Peakboard ist ein modales Fenster: Er öffnet sich über dem aktuellen Screen und muss beantwortet werden, etwa durch das Bestätigen einer Warnung, bevor der Anwender weiterarbeiten kann. In diesem Artikel bauen wir einen solchen Dialog, fügen seine Controls und die Bausteine zum Öffnen und Schließen hinzu und gehen Best Practices durch. Weitere Artikel liegen in unserem Ordner [UI-Design](/de/ui-design/).

Jede Peakboard-Anwendung besteht aus einem oder mehreren Screens. Diese Screens entsprechen den Fenstern einer klassischen Desktop-Anwendung. Manchmal brauchen wir aber ein [modales Fenster](https://en.wikipedia.org/wiki/Modal_window), mit dem der Benutzer zuerst interagieren muss, bevor er irgendetwas anderes tun kann.

Ein Beispiel wäre ein modales Fenster, das den Benutzer zwingt, eine Warnung zu lesen und zu bestätigen, dass er sie gelesen hat - bevor es weitergeht.

Im Peakboard Designer bauen wir ein modales Fenster in Form eines *eigenen Dialogs*. In diesem Artikel stellen wir die Best Practices rund um eigene Dialoge vor.

## Überblick

Die Grundidee: Wir setzen einen eigenen Dialog aus mehreren Controls zusammen. Diese Controls machen wir unsichtbar, sodass der Benutzer sie nicht sieht. Soll der Dialog erscheinen, machen wir die Controls sichtbar. Gehen wir das Schritt für Schritt an einem Beispiel durch.

Wir bauen eine einfache App, die den Benutzer nach seinem Namen fragt. So sieht die fertige App aus:
![Peakboard-App, in der der Button Call me by my name einen eigenen Namensdialog mit Textfeld und OK öffnet und dann grüßt](/assets/2025-08-24/result.gif)

So funktioniert sie:
1. Der Benutzer klickt auf den Button *Call me by my name*.
1. Ein Dialog öffnet sich und fordert den Benutzer auf, seinen Namen einzugeben.
1. Der Benutzer gibt seinen Namen in den Dialog ein und klickt auf *OK*.
1. Der Dialog verschwindet.
1. Der Name des Benutzers wird angezeigt.

Und jetzt bauen wir die App.

## Die Controls hinzufügen

Zuerst fügen wir der App die folgenden Controls hinzu:
1. Einen Button, der den modalen Dialog öffnet. Wir beschriften ihn mit *Call me by my name*.
1. Controls für den Dialog:
  * Ein Rechteck als Hintergrund des Dialogs.
  * Eine Textbox, die den Benutzer mit *Please type in your name* auffordert.
  * Ein Texteingabefeld, in das der Benutzer seinen Namen eingibt.
  * Einen Button mit der Beschriftung *OK*, mit dem der Benutzer seinen Namen absendet.

![Peakboard-Designer-Canvas mit Button Call me by my name und einem Dialog aus Beschriftung, Textfeld und OK-Button](/assets/2025-08-24/010.png)

Als Nächstes fassen wir die Dialog-Controls zu einer Gruppe zusammen:
1. Wir ziehen im Control-Baum auf der linken Seite ein Control per Drag-and-drop auf ein anderes. Dadurch entsteht automatisch eine neue Control-Gruppe.
1. Wir ziehen die übrigen Controls in die Gruppe.
1. Wir benennen die Gruppe in `MyDialogGroup` um.

Jetzt lässt sich der gesamte Dialog ganz einfach ein- und ausblenden.

![Peakboard-Designer-Explorer mit der Steuerelementgruppe MyDialogGroup aus Button OK, txtUserName, Text und Rechteck](/assets/2025-08-24/020.png)

Anschließend klicken wir mit der rechten Maustaste auf die Control-Gruppe und wählen *Hide*.

![Peakboard-Designer-Explorer mit allen Steuerelementen von MyDialogGroup per Augensymbol ausgeblendet, nur Call me bleibt](/assets/2025-08-24/030.png)

Damit ist der Dialog standardmäßig unsichtbar. Sichtbar machen wir ihn mit Building Blocks.

## Die Building Blocks hinzufügen

Wir legen zwei Building-Blocks-Skripte an - eines für jeden Button.

### Der Button *Call me by my name*

Der Button *Call me by my name* öffnet den modalen Dialog. Wir verwenden also einen Building Block, der `MyDialogGroup` beim Klick auf den Button sichtbar macht:

![Peakboard-Skripteditor für das Tapped-Ereignis des Buttons Call me by my name mit dem Baustein Run Show of MyDialogGroup](/assets/2025-08-24/040.png)

### Der Button *OK*

Der Button *OK* erledigt zwei Dinge:
1. Er zeigt den Namen des Benutzers als Benachrichtigung an.
1. Er blendet den modalen Dialog wieder aus.

So sehen die Building Blocks dafür aus:
![Peakboard-Skripteditor für den OK-Button mit Hi-Benachrichtigung samt Text von txtUserName und Run Hide of MyDialogGroup](/assets/2025-08-24/050.png)

## Ergebnis

Werfen wir noch einmal einen Blick auf das Endergebnis. Mit den Techniken aus diesem Artikel lassen sich in Peakboard ganz einfach alle möglichen Eingabe- und Hinweisdialoge bauen!

![Peakboard-App, in der der Button Call me by my name einen eigenen Namensdialog mit Textfeld und OK öffnet und dann grüßt](/assets/2025-08-24/result.gif)
