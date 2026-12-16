---
title: "Werte aus Peakboard in Beckhoff TwinCAT zurückschreiben"
description: "Werte aus Peakboard in eine Beckhoff-TwinCAT-SPS zurückschreiben: Ein kleiner Rechner schickt zwei Zahlen an die SPS, die sie addiert und das Ergebnis liefert."
date: 2024-06-27 00:00:00 +0200
en_url: /hardware/twincat/write-back/
tags: hardware twincat
image: /assets/2024-06-27/title.png
read_more_links:
  - name: Beckhoff im Sinn - Teil 1 - TwinCAT-Steuerungen anbinden
    url: /de/hardware/twincat/anbindung/
  - name: Beckhoff Information System (die Hilfeseite)
    url: https://infosys.beckhoff.com/
downloads:
  - name: BeckhoffTwincatCalculcator.pbmx
    url: /assets/2024-06-27/BeckhoffTwincatCalculcator.pbmx
redirect_from:
  - /de/Beckhoff-im-Sinn-Teil-2-Werte-in-TwinCAT-Steuerungen-zurueckschreiben.html
permalink: /de/hardware/twincat/zurueckschreiben/
---
Werte in eine Beckhoff-TwinCAT-SPS zurückzuschreiben braucht in Peakboard nur einen Baustein, sobald die ADS-Verbindung aus Teil 1 steht. Im zweiten Teil unserer [TwinCAT](/de/hardware/twincat/)-Reihe bauen wir einen Rechner: Peakboard schreibt zwei Zahlen in SPS-Variablen, die SPS addiert sie, und Peakboard liest das Ergebnis zurück.

Willkommen zum zweiten Teil unserer Serie über Beckhoff TwinCAT. In [Teil 1 - TwinCAT-Steuerungen anbinden](/de/hardware/twincat/anbindung/) ging es um die Grundlagen, wie TwinCAT und Peakboard verbunden werden. Im heutigen Artikel geht es darum, Werte nach TwinCAT zurückzuschreiben. Verglichen mit der recht kniffligen Router- und Verbindungsaufgabe aus dem ersten Teil ist das Zurückschreiben ziemlich einfach.

## Das TwinCAT-Programm

In diesem Artikel bauen wir einen Taschenrechner. So funktioniert er:
1. Der Benutzer gibt zwei Zahlen in die Peakboard-Anwendung ein.
2. Peakboard sendet die Zahlen an eine TwinCAT-SPS.
3. Die TwinCAT-SPS addiert die beiden Zahlen und schreibt das Ergebnis in eine dritte Variable.
4. Die Peakboard-Anwendung liest die dritte Variable, um das Ergebnis zurückzubekommen.

Der folgende Screenshot zeigt das TwinCAT-Programm: drei Integer-Variablen und genau eine Zeile echter Code, die sie addiert.

![TwinCAT-Programm MAIN von MyCalculator für Peakboard mit INT-Variablen iInput1, iInput2 und iResult, addiert in einer Zeile](/assets/2024-06-27/010.png)

## Die Peakboard-Seite

Wir wechseln in den Peakboard Designer. Wir richten die Datenquelle ein und können problemlos auf die drei Variablen zugreifen. Obwohl wir nur `iResult` brauchen, wählen wir der Übersichtlichkeit und des Loggings wegen alle drei aus.

![Peakboard-Dialog Edit Beckhoff data source mit AMS NetID 192.168.132.254.1.1, ADS-Port 852, Programm MAIN, drei INT-Variablen](/assets/2024-06-27/020.png)

Der folgende Screenshot zeigt die Arbeitsfläche. Wir haben drei Text-Controls: zwei für die Eingabe und eines für das Ergebnis. Das Ergebnisfeld ist direkt an die entsprechende Spalte der Datenquelle gebunden. Die Tabelle darunter dient nur dazu, das Verhalten der Rohdaten zu prüfen. Für unser Beispiel ist sie eigentlich nicht nötig. Die ganze Magie steckt hinter dem Button **Calculate**.

![Peakboard-Designer-Rechner mit Input 1, Input 2, Ergebnisfeld gebunden an MyTwincatSource iResult und einer Rohdatentabelle](/assets/2024-06-27/030.png)

Sehen wir uns jetzt den Prozess an, der tatsächlich schreibt. Wir verwenden dafür einen Building Block **Beckhoff Write variable**. Er erwartet drei Argumente:
* Die Verbindung.
* Den Namen der Zielvariable.
* Den eigentlichen Wert, der direkt aus dem Textfeld kommt.

![Peakboard-Bausteine Beckhoff Write variable schreiben txtInput1 und txtInput2 in iInput1 und iInput2 des Programms MAIN](/assets/2024-06-27/040.png)

Wer lieber mit LUA arbeitet, findet hier dieselbe Funktion als reine LUA-Anweisungen:

{% highlight lua %}
connections.getfromid('fgl8+PJgAZEtwwxF/W6yR7VW7aI=').writevariable('MAIN', 'iInput1', screens['Screen1'].txtInput1.text)
connections.getfromid('fgl8+PJgAZEtwwxF/W6yR7VW7aI=').writevariable('MAIN', 'iInput2', screens['Screen1'].txtInput2.text)
{% endhighlight %}

## Fazit und Ergebnis

Das folgende GIF zeigt die Anwendung zur Laufzeit. Die Benutzereingabe wird an TwinCAT gesendet, dort berechnet und beim nächsten Aktualisieren der Datenquelle angezeigt.

![Peakboard-Rechner-App sendet Input 1 und Input 2 an die TwinCAT-SPS und zeigt die berechnete Summe sowie die Rohdatentabelle](/assets/2024-06-27/result.gif)
