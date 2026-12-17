---
title: "Eingaben in Peakboard mit Regex prüfen"
description: "Regex-Prüfungen verhindern falsche Eingaben in Peakboard-Textfeldern. Wir erklären reguläre Ausdrücke, wie sie entstehen und wie eine App Eingaben prüft."
date: 2025-10-02 05:00:00 +0300
en_url: /ui-design/regex-validation/
tags: ui bestpractice
image: /assets/2025-10-02/title.png
image_header: /assets/2025-10-02/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um UI
    url: /de/ui-design/
downloads:
  - name: TextInputCheck.pbmx
    url: /assets/2025-10-02/TextInputCheck.pbmx
redirect_from:
  - /de/Peakboard-UI-Hacks-Kein-Treffer-kein-Eintrag-Regex-Validierung-entzaubert.html
permalink: /de/ui-design/regex-validierung/
---
Reguläre Ausdrücke (Regex) prüfen, ob ein Text einem Muster entspricht, sodass eine Peakboard-Anwendung eine Eingabe wie eine falsch formatierte Auftragsnummer ablehnt, bevor sie abgeschickt wird. In diesem Artikel erklären wir, wie Regex funktioniert, zeigen Werkzeuge, die das Schreiben von Mustern erleichtern, und prüfen eine Textfeld-Eingabe in Peakboard. Wie darauf Suchformulare aufbauen, zeigt unser [Artikel zu Suchformularen](/de/ui-design/suchformulare/).

Viele Peakboard-Anwendungen haben Textboxen, über die der Benutzer Text eingeben kann. Texteingaben anzunehmen ist allerdings nicht damit erledigt, ein Textbox-Control auf den Screen zu ziehen und Feierabend zu machen. Wir müssen damit rechnen, dass Benutzer gelegentlich fehlerhafte Eingaben machen - also Text, der nicht dem Format entspricht, das die Anwendung erwartet.

Deshalb ist es wichtig, die Benutzereingabe zu validieren. Ein einfacher Weg dafür sind [*reguläre Ausdrücke*](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions), auch *Regex* genannt. Regex bietet eine einfache, effiziente und standardisierte Möglichkeit zu prüfen, ob ein Text einem bestimmten Muster entspricht. In diesem Artikel erklären wir, wie Regex funktioniert und wie wir es in Peakboard einsetzen, um Benutzereingaben zu validieren.

## Was ist Regex?

Ein regulärer Ausdruck (Regex) ist eine Zeichenkette, die ein Textmuster beschreibt. Nehmen wir zum Beispiel diesen Regex:
```
^.{0,6}$
```
Er beschreibt eine Zeichenkette mit einer Länge von 0 bis 6 Zeichen. Die Zeichenkette `Hello` passt also auf diesen Regex, die Zeichenkette `Hello world` dagegen nicht.

Sehen wir uns nun an, wie die Syntax von Regexes funktioniert.

## Einen Regex erstellen

Jeder Regex beginnt mit dem Zeichen `^` und endet mit dem Zeichen `$`. Das Zeichen `^` kennzeichnet den Anfang der Zeichenkette, das Zeichen `$` ihr Ende. Der Regex `^abc$` passt also nur auf die Zeichenkette *abc*.

Mit eckigen Klammern `[]` lassen sich verschiedene Zeichen zulassen:

| Komponente | Beschreibung |
| --- | --- |
| `[0-9]` | Passt auf eine einzelne Ziffer von 0 bis 9. |
| `[a-z]` | Passt auf einen einzelnen Kleinbuchstaben. |
| `[A-Za-z0-9]` | Passt auf einen einzelnen Buchstaben oder eine einzelne Ziffer. |
| `\d` | Passt auf eine beliebige einzelne Ziffer. |
| `[^...]` | Passt auf ein einzelnes Zeichen, das NICHT in der angegebenen Menge enthalten ist. (`...` wird durch die auszuschließenden Zeichen ersetzt.) |

Mit geschweiften Klammern `{}` legen wir fest, dass das vorherige Zeichen oder die vorherige Gruppe eine bestimmte Anzahl von Malen wiederholt werden muss (z. B. `a{1-2}` oder `[a-z]{1-2}`):

| Komponente | Beschreibung |
|---|---|
| `{n}` | Genau `n`-mal. |
| `{n,}` | Mindestens `n`-mal. |
| `{n,m}` | Zwischen `n`- und `m`-mal (einschließlich). |

### Ein Beispiel

Versuchen wir, einen Regex für die Standard-Seriennummern von Peakboard Boxen zu erstellen. Sie sehen in der Regel etwa so aus:
```
PB1020
```
Sie beginnen mit `PB`, gefolgt von einer 4- bis 5-stelligen Zahl. Der passende Regex für die Seriennummern lautet:
```
^PB\d{4,5}$
```

So funktioniert er:

| Komponente | Erklärung |
| --- | --- |
| `^` | Markiert den Anfang der Zeichenkette. |
| `PB` | Passt auf die literalen Zeichen "PB". |
| `\d{4,5}` | Passt auf eine Folge von 4 oder 5 Ziffern. |
| `$` | Markiert das Ende der Zeichenkette. |


## Einfachere Wege zum Regex

Regexes können richtig kompliziert werden, wenn die Anforderungen steigen. Hier zum Beispiel ein Regex für ein Passwort, das mindestens einen Buchstaben, eine Ziffer und mindestens acht Zeichen enthält:
```
^(?=.*[A-Za-z])(?=.*\d).{8,}$
```

Einige Tools erleichtern das Erstellen von Regexes:
* Bei [regex101](https://regex101.com/) geben wir einen Regex und eine Zeichenkette ein und sehen sofort, ob die Zeichenkette auf den Regex passt.
* Beim [Regex Generator](https://regex-generator.olafneumann.org/?sampleText=PB1234&flags=i) geben wir eine Beispiel-Zeichenkette ein, die erkannt werden soll (etwa `PB1234` für eine Seriennummer einer Peakboard Box). Anschließend wählen wir die passenden farbigen Blöcke aus, um den Regex zusammenzubauen.

Auch ein KI-Chatbot wie ChatGPT kann einen Regex generieren. Dazu genügen ein Beispieltext, der erkannt werden soll, und eine Beschreibung des Musters in natürlicher Sprache. Den gelieferten Regex sollten wir allerdings unbedingt überprüfen.

![ChatGPT-Antwort mit dem Regex ^PB\d{4,5}$ für eine Peakboard-Box-Seriennummer wie PB1234 samt Erklärung der einzelnen Teile](/assets/2025-10-02/chatgpt.png)

## Regex in Peakboard-Anwendungen

Sehen wir uns nun an, wie wir Regex in Peakboard einsetzen.

Das [Textbox-Control](https://help.peakboard.com/controls/Input/en-textbox.html) bietet eine Option zur Datenvalidierung. Ist sie aktiviert, lässt sich ein Regex-Muster hinterlegen. Gibt der Benutzer Text ein, der nicht auf den Regex passt, ändert sich die Rahmenfarbe der Textbox.

![Eigenschaften einer Peakboard-Textbox mit aktivierter Data validation, Regex pattern ^PB\d{4,5}$ und roter Invalid text color](/assets/2025-10-02/peakboard-textbox-regex-validation.png)

Was aber, wenn jede Eingabe, die nicht auf den Regex passt, abgewiesen werden soll? Das erledigen wir mit Building Blocks. Wir fragen die Eigenschaft `IsValid` der Textbox ab. Sie gibt zurück, ob die Eingabe auf den Regex passt oder nicht. Ist die Eingabe ungültig, können wir zum Beispiel die Textbox wackeln lassen, um den Benutzer darauf aufmerksam zu machen. Ist die Eingabe gültig, verarbeiten wir sie wie gewohnt.

![Peakboard Building Blocks prüfen Is valid von txtUserInput, schütteln die Textbox bei FALSE, sonst folgt eine Meldung](/assets/2025-10-02/peakboard-building-blocks-regex-flow.png)

## Ergebnis

Das Video zeigt, wie eine Peakboard-Anwendung aussehen kann, die Benutzereingaben per Regex validiert. Die Textbox nimmt eine Seriennummer einer Peakboard Box entgegen, der Regex lautet also `^PB\d{4,5}$`. Wir senden zunächst eine ungültige Eingabe, bei der zwei Ziffern fehlen, und die Textbox wackelt. Danach senden wir eine korrekte Eingabe, und sie wird angenommen.

![Peakboard-App mit per Regex geprüftem Textfeld und Button Do Something, das bei ungültiger Seriennummer wie PB12 wackelt](/assets/2025-10-02/result.gif)
