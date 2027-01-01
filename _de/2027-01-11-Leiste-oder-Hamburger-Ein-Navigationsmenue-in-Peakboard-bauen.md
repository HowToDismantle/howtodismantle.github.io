---
title: "Leiste oder Hamburger - Ein Navigationsmenü in Peakboard bauen"
seo_title: "Navigationsmenü in Peakboard: Leiste und Hamburger"
description: "Das neue Navigationsmenü in Peakboard als Leiste oder Hamburger: ein Eintrag pro Screen, Badges aus Variablen, Aktionseinträge und ein Beispiel zum Download."
date: 2023-03-01 00:00:00 +0000
en_url: /ui-design/navigation-menu/
tags: ui
image: /assets/2027-01-11/title.jpg
image_header: /assets/2027-01-11/title.jpg
bg_alternative: true
read_more_links:
  - name: Artikel rund um UI
    url: /de/ui-design/
  - name: Sicherheitsunterweisungen mit dem Hierarchie-Control durchsuchen
    url: /de/peakboard-hub/hub-dateien/hierarchie-control/
downloads:
  - name: NavigationMenuExpander.pbmx (Leiste links)
    url: /assets/2027-01-11/NavigationMenuExpander.pbmx
  - name: NavigationMenuHamburger.pbmx (Hamburger-Button)
    url: /assets/2027-01-11/NavigationMenuHamburger.pbmx
permalink: /de/ui-design/navigationsmenue/
faq:
  - q: Was ist der Unterschied zwischen den Menütypen Expander und Hamburger?
    a: "Der Expander ist eine schmale Leiste, die immer sichtbar ist und pro Eintrag ein Icon zeigt. Ein Tipp öffnet sie auf volle Breite mit den Beschriftungen. Der Hamburger zeigt nur einen Button, und das ganze Menü fährt erst beim Tippen auf den Button herein. Der Expander passt zu Boards mit vielen Screenwechseln, der Hamburger zu Boards, bei denen jeder Pixel zählt."
  - q: Müssen wir für jeden Screen einen Menüeintrag anlegen?
    a: "Nein. Das Navigationsmenü legt für jeden Screen des Projekts selbst einen Eintrag an, und jeder dieser Einträge hat im Tapped-Skript schon einen Baustein zum Screenwechsel. Wir ergänzen nur Icons, Beschriftungen und Badges und können eigene Einträge für Aktionen hinzufügen, die den Screen nicht wechseln."
  - q: Wie funktionieren Badges im Navigationsmenü?
    a: "Jeder Menüeintrag hat eine Badge-Quelle, die wir an eine Variable oder einen Datenwert binden. Das Badge zeigt die Zahl und blendet sich aus, wenn der Wert 0 oder leer ist. Beim Typ Hamburger zeigt der Menü-Button die Summe aller Badges, so sehen die Werker, dass etwas wartet, ohne das Menü zu öffnen."
  - q: Können wir das Navigationsmenü per Skript öffnen oder schließen?
    a: "Ja. Wenn Used in scripting aktiviert ist, hat das Menü die Eigenschaft IsOpen. Ein Skript wie screens['Overview'].NavigationMenu.IsOpen = true öffnet es, false schließt es wieder."
  - q: Unterstützt das Navigationsmenü Untermenüs oder eine horizontale Menüleiste?
    a: "Nein. Das Navigationsmenü ist eine senkrechte Liste am linken oder rechten Rand des Screens, ohne verschachtelte Untermenüs. Der dritte Menütyp, das Kontextmenü, öffnet eine kleine Liste an einem Button und bekommt einen eigenen Artikel."
---
Peakboard hat ein neues Navigationsmenü, das aus einem Projekt mit mehreren Screens eine App mit einem richtigen Menü macht, entweder als schmale Leiste am Rand des Screens oder als Hamburger-Button. In diesem Artikel bauen wir beide Varianten mit demselben Produktions-Dashboard, schauen uns den Dialog Edit menu items an, ergänzen Badges aus Variablen und einen Eintrag, der ein Skript ausführt, statt den Screen zu wechseln. Beide Beispielprojekte gibt es am Ende zum Download.

**Kurz gefasst**

- Das Navigationsmenü hat zwei klassische Menütypen: den **Expander**, eine Leiste, die immer sichtbar ist, und den **Hamburger**, einen einzelnen Button, der das Menü öffnet.
- Jeder Screen des Projekts bekommt von selbst einen Menüeintrag, und jeder Eintrag hat im Tapped-Skript schon einen Baustein zum **Screenwechsel**.
- **Badges** kommen aus einer Variable oder einem Datenwert und blenden sich bei 0 aus. Der Hamburger-Button zeigt die Summe aller Badges.
- Ein Eintrag kann statt eines Screenwechsels auch ein **eigenes Skript** ausführen, zum Beispiel um einen Schichtleiter zu rufen.
- Das Menü hebt immer den Eintrag des aktuellen Screens hervor, und ein Skript kann es mit `IsOpen` öffnen oder schließen.

Bisher hatten Projekte mit mehreren Screens meist auf jedem Screen eine Reihe Buttons, jeder mit einem Skript für den Screenwechsel. Das funktioniert, aber jeder neue Screen bedeutet, alle anderen Screens anzufassen, und schnell ist einer vergessen. Das Navigationsmenü nimmt uns diese Arbeit ab: Wir platzieren ein Control, und es kennt die Screens des Projekts.

Der dritte Menütyp des Controls, das **Kontextmenü**, das eine kleine Liste an einem Button öffnet, ist nicht Teil dieses Artikels. Es bekommt einen eigenen Artikel.

## Das Beispiel: ein Linien-Dashboard mit vier Screens

Unser Beispiel ist ein Dashboard für eine Produktionslinie mit vier Screens: eine **Übersicht** mit KPIs und dem aktuellen Auftrag, eine Liste der **Fertigungsaufträge**, offene **Qualitätsmeldungen** und fällige **Wartungsaufgaben**. Drei Variablen enthalten die Zahl der offenen Aufträge, der Qualitätsmeldungen und der fälligen Wartungen, eine vierte Variable den Text in der Statusleiste unten auf jedem Screen.

Wir bauen das Dashboard zweimal, einmal mit jedem Menütyp. Der Inhalt der Screens ist gleich, nur das Menü und der Kopfbereich unterscheiden sich. Die Beschriftungen im Beispiel sind auf Englisch.

## Menütyp Expander: die Leiste

Der Expander ist eine schmale Leiste am Rand des Screens. Geschlossen zeigt sie den Menü-Button und ein Icon pro Menüeintrag. Die Badges sitzen auf den Icons, und der Eintrag des aktuellen Screens ist hervorgehoben.

![Peakboard Runtime mit der geschlossenen Leiste des Navigationsmenüs mit Icons und roten Badges links neben einem Dashboard](/assets/2027-01-11/runtime-rail-closed.png)

Ein Tipp auf den Menü-Button öffnet die Leiste auf ihre volle Breite, und die Beschriftungen erscheinen neben den Icons. Das Menü öffnet sich als Overlay über dem Screen, der Inhalt des Screens verschiebt sich also nicht. Ein Tipp auf einen Eintrag oder neben das Menü schließt es wieder.

![Peakboard Runtime mit der geöffneten Leiste des Navigationsmenüs mit Overview, Production orders, Quality und Call supervisor](/assets/2027-01-11/runtime-rail-open.png)

Im Designer liegt das Menü in der Toolbox unter **Others** als **Navigationsmenü**. Wir platzieren es auf dem ersten Screen und legen die Größe fest: Beim Expander ist die Breite die Breite der geschlossenen Leiste (104 Pixel in unserem Beispiel), die Höhe ist die Höhe der Leiste. Unsere Leiste beginnt unter einem schmalen Kopfbereich und ist deshalb 1008 Pixel hoch.

![Peakboard Designer mit dem ausgewählten Navigationsmenü und den Eigenschaften Menu type, Position, Expanded width und Styles](/assets/2027-01-11/designer-menu-properties.png)

Die wichtigsten Eigenschaften im Bereich **Navigation menu** sind:

- **Menu type**: Expander oder Hamburger.
- **Position**: Left oder Right. Das ist die Seite, zu der sich das Menü öffnet.
- **Expanded width**: die Breite des geöffneten Menüs. Wir nehmen 320 Pixel, das reicht für "Production orders" plus Badge.

Der Bereich **Appearance** steuert das Aussehen: den Hintergrund des Menüs und des ausgewählten Eintrags, eine Schrift für normale Einträge und eine für den ausgewählten Eintrag, die Höhe der Einträge, den Eckenradius, die Icongröße sowie Farbe und Schrift der Badges. In unserem Beispiel ist der Menühintergrund etwas heller als der Screen, und der ausgewählte Eintrag bekommt ein dunkles Blau, damit der aktuelle Screen sofort auffällt.

## Menütyp Hamburger: der Button

Der Hamburger zeigt geschlossen nur einen einzigen Button. Er ist die bessere Wahl, wenn der Screen seine ganze Breite für Inhalte braucht, zum Beispiel für eine große Tabelle oder ein Maschinenbild. In unserem Beispiel sitzt der Button im Kopfbereich vor dem Screentitel.

Der Button hat ein schönes Detail: Er zeigt die **Summe aller Badges**. Unser Beispiel hat 4 offene Aufträge, 2 Qualitätsmeldungen und 1 fällige Wartung, also zeigt der Button eine 7. Der Werker sieht, dass etwas wartet, ohne das Menü zu öffnen.

![Peakboard Runtime mit einem Hamburger-Button im Kopfbereich, der die Badge-Summe 7 über einem Produktions-Dashboard zeigt](/assets/2027-01-11/runtime-hamburger-closed.png)

Ein Tipp auf den Button öffnet das Menü als Schublade. Der Button wird zum Schließen-Button, und die Menüeinträge fahren mit Beschriftungen und Badges herein.

![Peakboard Runtime mit dem geöffneten Hamburger-Menü, oben der Schließen-Button und darunter fünf Menüeinträge mit Badges](/assets/2027-01-11/runtime-hamburger-open.png)

Beim Platzieren des Hamburgers ist eines wichtig: Die Schublade öffnet sich auf die **Höhe des Controls**. Das Control ist also so breit wie der Button (72 Pixel in unserem Beispiel), aber fast so hoch wie der Screen. Geschlossen ist nur der Button zu sehen.

## Der Dialog Edit menu items

Ein Doppelklick auf das Menü oder der Button **Edit menu items** in den Eigenschaften öffnet den Dialog für die Menüeinträge. Links stehen das **Menu icon** des Menü-Buttons und die Liste der **Menu items**. Die Einträge lassen sich per Drag-and-drop umsortieren, und mit dem Plus-Button kommen neue dazu. Rechts richten wir den ausgewählten Eintrag ein.

![Peakboard Dialog Edit menu items mit dem Eintrag Production orders, Navigationsziel Orders, zwei Icons und der Badge-Quelle](/assets/2027-01-11/edit-menu-items-dialog.png)

Für jeden Eintrag legen wir fest:

- **Item label**: der Text im geöffneten Menü. Er lässt sich an eine Variable binden, zum Beispiel für ein mehrsprachiges Projekt.
- **Navigate to / Action**: der Screen, den dieser Eintrag öffnet, oder ein eigenes Skript.
- **Icon** und **Selected icon**: das Icon im normalen und im ausgewählten Zustand. Unsere ausgewählten Icons zeigen dasselbe Symbol in einer helleren Farbe.
- **Badge source**: eine Variable oder ein Datenwert, der die Zahl für das Badge liefert.
- **Conditional formatting**: wie bei anderen Controls, um das Aussehen eines Eintrags abhängig von Daten zu ändern.

### Ein Eintrag pro Screen, ganz ohne Arbeit

Wenn wir das Menü platzieren, hat es schon für jeden Screen des Projekts einen Eintrag, und jeder neue Screen bekommt seinen eigenen. Die Beschriftung ist der Screenname, und das **Tapped**-Skript des Eintrags enthält einen Baustein, der genau diesen Screen öffnet. Wählen wir in der Liste **Navigate to / Action** einen anderen Screen, zieht der Baustein im Skript mit.

![Peakboard Baustein-Editor mit dem Tapped-Skript eines Menüeintrags, das den Baustein show screen with title Overview enthält](/assets/2027-01-11/tapped-change-screen-block.png)

In unserem Beispiel haben wir nur einen Eintrag umbenannt: Der Screen heißt **Orders**, im Menü steht aber **Production orders**.

### Badges aus Variablen

Die Badge-Quelle des Eintrags **Production orders** ist die Variable `OpenOrders`. Sobald sich die Variable ändert, ändert sich auch das Badge. Ist der Wert 0 oder leer, verschwindet das Badge, und im Menü steht keine graue "0", die niemand braucht. In einem echten Projekt würde die Variable aus dem ERP-System oder aus einer Datenquelle mit der Auftragsliste gefüllt.

### Ein Eintrag, der ein Skript ausführt

Nicht jeder Menüeintrag muss den Screen wechseln. Unser letzter Eintrag, **Call supervisor**, nutzt **Custom script** in der Liste **Navigate to / Action**. Sein Tapped-Skript setzt den Statustext:

```lua
data.StatusText = 'Supervisor called from Line 4 - help is on the way.'
```

In einem echten Projekt ist das die Stelle, an der wir eine Nachricht an Teams schicken, einen Datensatz in eine Datenbank schreiben oder eine Signalsäule schalten. Ein solcher Aktionseintrag hat keinen Screen, er wird also nie hervorgehoben, und das Menü bleibt auf dem aktuellen Screen.

![Peakboard Dialog Edit menu items mit dem Eintrag Call supervisor, der als Aktion Custom script statt eines Screens nutzt](/assets/2027-01-11/edit-menu-items-action.png)

Hier das Ergebnis nach einem Tipp auf **Call supervisor** und danach auf **Production orders**: Der Screen Orders ist offen, sein Eintrag ist in der Leiste hervorgehoben, und die Statusleiste zeigt die Nachricht aus dem Skript.

![Peakboard Runtime mit dem Screen Orders, hervorgehobenem Eintrag Production orders und der Meldung in der Statusleiste](/assets/2027-01-11/runtime-orders-action.png)

## Das Menü per Skript öffnen

Wenn **Used in scripting** aktiviert ist, können wir das Menü aus jedem Skript öffnen und schließen. Das Menü wird über den Screen angesprochen, auf dem es liegt:

```lua
screens['Overview'].NavigationMenu.IsOpen = true
```

Das ist zum Beispiel nützlich, um das Menü nach einer Wartezeit zu öffnen, damit der Werker sieht, wo es weitergeht, oder um es von einem Button im Screen aus zu schließen.

## Tipps für ein gutes Menü

- **Das Menü auf jedem Screen an dieselbe Stelle setzen.** Am einfachsten bauen wir den ersten Screen komplett fertig und kopieren das Menü auf die anderen Screens. Der hervorgehobene Eintrag passt dann immer zum Screen.
- **Platz für die geschlossene Leiste lassen.** Der Expander liegt geöffnet über dem Screen, aber die geschlossene Leiste braucht links oder rechts ihren eigenen Platz.
- **Kurze Beschriftungen wählen.** Zwei Wörter passen gut in 320 Pixel. Für längere Beschriftungen erhöhen wir die Expanded width.
- **Badges sparsam einsetzen.** Ein Badge sollte heißen "hier gibt es etwas zu tun". Hat jeder Eintrag ständig ein Badge, schaut niemand mehr hin.
- **Aktionseinträge anders gestalten.** Unser Eintrag Call supervisor hat ein oranges Icon, so ist klar, dass er etwas auslöst, statt einen Screen zu öffnen.

## Fazit

Mit dem Navigationsmenü bekommt ein Projekt mit mehreren Screens in wenigen Minuten ein richtiges App-Menü. Das Menü kennt die Screens des Projekts, hebt den aktuellen hervor und füllt sich selbst mit Bausteinen für den Screenwechsel, wir kümmern uns also nur um Icons, Beschriftungen und Badges. Ob wir die immer sichtbare Leiste oder den platzsparenden Hamburger nehmen, hängt vom Board ab, und der Wechsel ist eine einzige Eigenschaft. Beide Beispielprojekte stehen unten zum Download, und das Kontextmenü folgt in einem eigenen Artikel.
