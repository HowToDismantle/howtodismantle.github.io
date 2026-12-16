---
title: "GETT BlackLine Smart Panel PC mit Peakboard nutzen"
description: "Der GETT BlackLine Smart Panel PC führt Peakboard BYOD aus und hat sechs Funktionstasten und einen RFID-Leser. Wir wechseln damit die Screens."
date: 2024-11-02 12:00:00 +0200
en_url: /hardware/gett-blackline-panel-pc/
tags: hardware
image: /assets/2024-11-02/title.jpg
read_more_links:
  - name: Peakboard Hardware Guide
    url: /de/hardwareguide.html
  - name: Website von GETT (Englisch)
    url: https://gett-group.com/panel-pc
downloads:
  - name: GettBlackLineShowcase.pbmx
    url: /assets/2024-11-02/GettBlackLineShowcase.pbmx
redirect_from:
  - /de/Pimp-my-GETT-Den-GETT-BlackLine-Smart-Panel-PC-in-Peakboard-integrieren.html
permalink: /de/hardware/gett-blackline-panel-pc/
---
Der GETT BlackLine Smart Panel PC ist ein robuster Panel-PC für die Lebensmittelproduktion und raue Umgebungen, auf dem die Peakboard-BYOD-Runtime läuft und der sechs Funktionstasten und einen RFID-Leser mitbringt. Weil die Tasten F1 bis F6 senden, fängt eine Peakboard-Anwendung sie mit dem globalen Ereignis Key pressed ab, und in diesem Artikel wechseln wir damit zwischen Screens.

Seit der offiziellen Veröffentlichung von Peakboard BYOD im Jahr 2023 installieren immer mehr Peakboard-Anwender die BYOD-Runtime auf ihren eigenen Geräten. Besonders beliebt ist das in Umgebungen mit besonderen Anforderungen an die Bildschirme, zum Beispiel in der Lebensmittelproduktion oder bei extremer Hitze oder starkem Schmutz.

Zu den Bildschirmen, die in solchen Umgebungen häufig zu sehen sind, gehören die BlackLine Panel PCs des deutschen Herstellers [GETT](https://gett-group.com/panel-pc). Sie sind mit einem RFID-Leser und 6 Spezialtasten ausgestattet.

In diesem Artikel zeigen wir, wie Peakboard-Anwendungen mit diesen Tasten interagieren können. Wer stolzer Besitzer eines BlackLine PC ist, kann [den Showcase](/assets/2024-11-02/GettBlackLineShowcase.pbmx) herunterladen und selbst ausprobieren.

![Finger drückt eine grün leuchtende Funktionstaste am GETT BlackLine Smart Panel PC neben dem Not-Halt, genutzt mit Peakboard](/assets/2024-11-02/010.jpeg)

## Das Tastendruck-Event abfangen

GETT hat die Tasten so gebaut, dass sie einen normalen Tastendruck auf einer Tastatur simulieren. Dadurch lässt sich das Ereignis in der Peakboard-Anwendung ganz einfach über das globale Event "Key pressed" abfangen.

![Kontextmenü Global events im Peakboard Designer mit markiertem Key pressed neben Swipe-, Klick- und Fehlerereignissen](/assets/2024-11-02/020.png)

Im Event "Key pressed" prüfen wir, ob die gedrückte Taste eine der Funktionstasten (`F1` bis `F6`) ist, und zeigen dann den passenden Bildschirm an. Das ist alles!

![Peakboard-Bausteine im Ereignis Key pressed ordnen die Funktionstasten F1 bis F6 den Bildschirmen B, I, J, O, P und Q zu](/assets/2024-11-02/030.png)

## Die Tasten zum Leuchten bringen

Der GETT BlackLine kann mehr als nur einen einfachen Tastendruck. Die Tasten haben außerdem eine LED-Beleuchtung.

Damit Peakboard die Tastenbeleuchtung nutzen kann, brauchen wir die Extension "Gett HMI Keys". Sie wird wie jede andere Extension im Bereich **Extensions** der Datenquellen installiert.

![Peakboard-Dialog Add data source im Bereich Extensions mit ausgewählter Erweiterung Gett HMI Keys neben Databricks](/assets/2024-11-02/040.png)

Um die Beleuchtung zu steuern, brauchen wir genau eine Instanz dieser Datenquelle im Projekt. Wir fügen die Datenquelle also hinzu und aktualisieren die Daten.

Man kann sie als Schein-Datenquelle ohne echte Daten betrachten. Wir brauchen sie nur aus einem einzigen Grund: Sie gibt uns Zugriff auf die eingebauten Funktionen in den Building Blocks.

![Peakboard-Datenquelle GETT_Extension vom Typ GettKeyConfigExtensionList mit aktualisierter Vorschau, die Dummy True zeigt](/assets/2024-11-02/050.png)

Angenommen, die Tasten sollen weiß leuchten, und die Taste des gerade aktiven Bildschirms soll orange werden. Der folgende Screenshot zeigt, wie wir das umsetzen.

Wir verwenden die Funktion `SetMultipleKeyColor`. Die fünf inaktiven Tasten setzen wir auf Weiß (Farbcode `#FFFFFF`), die aktive auf Orange (Farbcode `#FFA500`).

Für die Umrechnung zwischen Hex-Codes und RGB-Werten gibt es übrigens [diese Website](https://www.rapidtables.com/convert/color/hex-to-rgb.html).

![Peakboard-Baustein ruft SetMultipleKeysColor auf GETT_Extension auf, Taste 3 auf FFA500 und die übrigen Tasten auf FFFFFF](/assets/2024-11-02/060.png)

In unserem Skript ändern wir die Farben nicht exakt im selben Moment, in dem wir den Bildschirm wechseln. Stattdessen starten wir im Aktivierungsevent eines Bildschirms einen Timer von 300 ms. Sobald dieser Timer abgelaufen ist, ändern wir die Farben.

Der Grund dafür: Es dauert immer ein paar Sekundenbruchteile, bis der Bildschirm geladen ist. Durch die zusätzliche Verzögerung erscheint der Bildschirm genau in dem Moment, in dem die Tasten ihre Farbe wechseln.

![Peakboard-Baustein Start timer mit TimerB, im Aktivierungsereignis des Bildschirms für die verzögerte GETT-Tastenfarbe](/assets/2024-11-02/070.png)

## Noch eine Sache

Die Tastenfarben wie oben beschrieben zu setzen, ist mit Abstand der häufigste Anwendungsfall der GETT-Extension. Sie kann aber noch einiges mehr:

- Den Blinkmodus aktivieren/deaktivieren (die Taste blinkt).
- Den Schaltmodus aktivieren/deaktivieren (mit der Taste wird zwischen Zuständen umgeschaltet).
- Einen langen Tastendruck erzwingen, damit die Taste auslöst.

Ob eine solche Funktion sinnvoll ist, hängt in der Regel vom Anwendungsfall ab. Die meisten Kunden nutzen individuell gestaltete Tasten und nicht nur `F1` bis `F6` wie in unserem Beispiel.

![Peakboard-Baustein für GETT_Extension mit Funktionsauswahl SetKeyColor sowie Optionen für Blink-, Switch- und Delay-Modus](/assets/2024-11-02/080.png)

## Ergebnis

Das folgende kurze Video zeigt das Skript von oben in Aktion auf einem GETT BlackLine PC.

{% include youtube.html id="y2L8xzesbls" %}
