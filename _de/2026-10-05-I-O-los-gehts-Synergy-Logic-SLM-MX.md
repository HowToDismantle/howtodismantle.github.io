---
title: "Synergy Logic SLM-MX mit Peakboard verbinden"
description: "Das Synergy Logic SLM-MX ist ein modularer Modbus-TCP-Buskoppler, keine SPS. Wir lesen seine Module in Peakboard und ermitteln die Adressbelegung."
date: 2026-10-05 02:00:00 +0200
en_url: /hardware/io-modules/synergy-logic-slm-mx/
tags: hardware modbus
image: /assets/2026-10-05/title.png
bg_alternative: true
read_more_links:
  - name: I/O, los geht's - Per Anhalter durch die I/O-Geräte
    url: /de/hardware/io-module/io-module-ueberblick/
  - name: Modbus-Wahnsinn - Einen Modbus-RTU-Sensor von Grund auf ansprechen
    url: /de/modbus/modbus-rtu/
  - name: Synergy Logic
    url: https://www.synergy-logic.com/
  - name: SLM-MX Gerätedokumentation (Englisch)
    url: https://docs.synergy-logic.com/SLM-MX/device/index.html
  - name: SLM-MX Configurator (Englisch)
    url: https://docs.synergy-logic.com/SLM-MX/configurator/index.html
  - name: Modbus-Adressen anzeigen und exportieren (Englisch)
    url: https://docs.synergy-logic.com/SLM-MX/configurator/modbus-addresses.html
  - name: Übersicht der SLM-I/O-Module (Englisch)
    url: https://docs.synergy-logic.com/modules/index.html
downloads:
  - name: SynergyLogicSlmMxTestBoard.pbmx
    url: /assets/2026-10-05/SynergyLogicSlmMxTestBoard.pbmx
redirect_from:
  - /de/I-O-los-gehts-Synergy-Logic-SLM-MX.html
permalink: /de/hardware/io-module/synergy-logic-slm-mx/
---
Das Synergy Logic SLM-MX ist ein Buskoppler und keine SPS: ein [Modbus](/de/modbus/)-TCP-Server mit einer Schiene aus steckbaren I/O-Modulen, dessen Adressbelegung davon abhängt, welche Module gesteckt sind. In diesem Artikel ermitteln wir die Adressbelegung für unseren Aufbau und lesen und schalten die Module direkt aus Peakboard, ohne Steuerung dazwischen.

In [Per Anhalter durch die I/O-Geräte](/de/hardware/io-module/io-module-ueberblick/) haben wir fünf I/O-Blöcke nebeneinandergestellt und nach Konnektivität und Preis verglichen. Alle fünf hatten etwas gemeinsam, das wir nie erwähnt haben, weil es nichts zu erwähnen gab: Die Anzahl der I/Os stand auf der Verpackung. Ein WISE-4012 hat vier Eingänge und zwei Ausgänge. Ein [ADAM-6051](/de/hardware/io-module/adam-6051/) hat zwölf und zwei. Wir kaufen die Form, die wir brauchen, und das Datenblatt sagt uns, welches Register was enthält.

Die SLM-Familie von Synergy Logic funktioniert so nicht. In diesem Artikel geht es darum, was sich ändert, wenn die Adresstabelle davon abhängt, was wir eingesteckt haben.

## Was es ist und was nicht

Es sieht aus wie eine SPS, also klären wir das zuerst: **Es ist keine.** Keine CPU, auf der Logik läuft, kein Kontaktplan zum Herunterladen, keine Runtime zum Deployen. Der SLM-MX ist ein Buskoppler - ein Modbus-TCP-Server mit einer Reihe von Modulen dahinter. Peakboard spricht direkt mit ihm, ohne Steuerung dazwischen. Es gibt nichts zu programmieren außer dem Dashboard.

Das Rack, das wir bekommen haben:

| Teil | Funktion | Preis |
|---|---|---|
| **SLM-MX** | Buskoppler / Modbus-TCP-Server. Bildet bis zu **8** Steckplätze in einer Registertabelle ab. | $99 |
| **SLM-SIM-8** | 8 digitale Eingänge - echte Kippschalter direkt auf dem Modul. | $52 |
| **SLM-RLY-16** | 16 Relaisausgänge. | $126 |
| **SLM-AI4-AO2-mA** | 4x 0-20 mA Analogeingang, 2x 4-20 mA Analogausgang. | $191 |

![Synergy Logic SLM-MX Buskoppler neben dem Eingangssimulator SLM-SIM-8, dem Relaismodul SLM-RLY-16 und dem Analogmodul SLM-AI4-AO2-mA](/assets/2026-10-05/synergy-logic-slm-mx-rack-slm-sim-8-rly-16-ai4-ao2.jpg)

Von links nach rechts: der Koppler mit seinem Ethernet-Port und den LEDs PWR / RUN / CPU, danach die drei Module in Steckplatzreihenfolge.

Der SIM-8 verdient einen kurzen Moment. Er ist ein *Simulator*-Modul: acht echte Schalter, die wir mit dem Daumen umlegen. Damit lässt sich ein kompletter Eingangspfad - Schalter, Register, Dashboard - nachweisen, ohne dass irgendetwas verdrahtet ist. Dazu Relais, die man klicken hört, und die ganze Demo läuft auf einem Schreibtisch mit einem einzigen Netzteil. Mehr Hersteller sollten so etwas anbieten.

Zwei Dinge sollten wir vor dem Einstecken wissen. **Port 502 und standardmäßig DHCP** - die `169.254.10.10` in der Dokumentation ist nur der APIPA-Fallback für den Fall, dass kein DHCP-Server antwortet. Und **insgesamt acht TCP-Verbindungen**: Eine Designer-Sitzung, eine laufende Peakboard Box und ein Polling-Tool verbrauchen zusammen den größten Teil davon. Wenn bei der Inbetriebnahme Verbindungen abgewiesen werden, schließen wir etwas.

## Erster Kontakt: wenn ein Modbus-Fehler eine gute Nachricht ist

Wir haben einen Browser darauf gerichtet und nichts bekommen. Das ist korrekt - **es gibt keine Weboberfläche.** Ein Portscan findet 502 und sonst nichts. Jedes andere Gerät im Guide hat eine Konfigurationswebseite; dieses hat stattdessen eine Windows-Desktop-Anwendung.

Also haben wir es mit Modbus-Lesezugriffen versucht und etwas bekommen, das nach einem defekten Gerät aussah:

| Test | Ergebnis |
|---|---|
| FC1 read coils @0 x16 | **OK** - alles null |
| FC1 @1000 | Exception **`0x02`** |
| FC2 read discrete inputs @0 | Exception **`0x07`** |
| FC3 read holding registers @0 | Exception **`0x07`** |
| FC4 read input registers @0 | Exception **`0x07`** |

Ein Funktionscode funktioniert, drei verweigern alles. Die naheliegende Schlussfolgerung lautet "unsere Adressen sind falsch" - und genau der Unterschied zwischen diesen beiden Exception-Codes zeigt uns, dass das nicht stimmt:

* **`0x02` Illegal Data Address** bedeutet *"diese Adresse gibt es nicht."* Das ist ein Adressierungsproblem, also suchen wir weiter nach Offsets.
* **`0x07` Negative Acknowledge** bedeutet *"das bediene ich nicht."* Nicht die Adresse - der ganze Funktionscode, an jeder Adresse, die wir probieren.

Drei komplett verweigerte Funktionscodes sind kein Off-by-one-Fehler. Hier sagt uns ein Gerät, dass es noch keine Registertabelle hat, und das ist genau richtig. Der SLM-MX wird unkonfiguriert ausgeliefert, und die Tabellen für digitale Eingänge und Register **existieren nicht**, bis Module deklariert wurden. Nur die Coil-Tabelle ist statisch angelegt, deshalb hat als einziger FC1 geantwortet.

Das lohnt sich ganz allgemein zu merken: Bei einem Modbus-Gerät, das tot wirkt, schicken uns `0x02` und `0x07` in entgegengesetzte Ecken des Gebäudes.

Die LEDs sehen das genauso, wenn wir die Tabelle kennen. RUN aus und CPU rot blinkend bedeutet *wartet auf Konfiguration*. Eine Falle: **Ein Firmware-Update zeigt dasselbe Muster**, nur mit anderer Blinkfrequenz. Blinkt es schnell, schalten wir das Gerät auf keinen Fall aus und wieder ein.

## Konfiguration

Das Werkzeug ist der **SLM-MX Configurator**, eine Windows-Desktop-Anwendung, die als `.msix` ausgeliefert wird. Wenn der Installer nach Netzwerkzugriff fragt, lassen wir ihn durch.

**Wir tippen die IP-Adresse ein, statt nach dem Gerät zu suchen.** Die Erkennung nutzt UDP-Multicast, und dafür muss Multicast auf dem Switch aktiviert sein, IGMP-Snooping aus, Port-Security darf keine neue MAC-Adresse blockieren, und Firewalls müssen UDP durchlassen. Die Dokumentation von Synergy selbst sagt, dass die manuelle Eingabe die zuverlässigste Methode ist, und wenn wir die Adresse ohnehin kennen, können wir uns diese ganze Fehlerquelle sparen.

**Es gibt kein Hot-Swap.** Wir schalten das Gerät aus, bevor wir ein Modul hinzufügen oder entfernen, und senden die Konfiguration danach erneut:

1. Ausschalten, Module einsetzen und **die Steckplatzreihenfolge notieren**.
2. Einschalten. Der Configurator erkennt die Module automatisch und zeigt pro Modul eine Karte an - einen manuellen Deklarationsschritt gibt es nicht.
3. Auf **Configure** klicken und warten, bis jede Karte grün wird.
4. Die **Modbus Registers Map** exportieren. Diese Datei gut aufbewahren.

Der Configurator zeichnet eine Karte pro erkanntem Modul, in der Reihenfolge auf der Schiene, und einen **Configure**-Button, der alles auf einmal übernimmt. Hier ist unser Rack: der Koppler, dann SIM-8 in Steckplatz 1, RLY-16 in Steckplatz 2 und AI4-AO2-mA in Steckplatz 3. Auffällig sind die acht kleinen Kippschalter, die auf dem SIM-8 gezeichnet sind - die sind echt, und sie werden gleich unsere ganzen Tests für uns erledigen.

![SLM-MX Configurator mit dem erkannten Rack: SLM-MX Koppler, Eingangssimulator SLM-SIM-8, Relaismodul SLM-RLY-16 und Analogmodul SLM-AI4-AO2-mA, eine Karte pro Steckplatz](/assets/2026-10-05/synergy-logic-slm-mx-configurator-module-configuration.png)

Dieses Bild sollten wir im Kopf behalten, denn die naheliegende Schlussfolgerung, zu der es verleitet, ist die falsche - dazu gleich mehr.

Wiederholen wir die Tests, ändert sich das Bild: FC2, FC3 und FC4 antworten jetzt alle. Die aufschlussreichste Zeile ist aber diese hier:

| Test | Vorher | Nachher |
|---|---|---|
| FC3 read holding register @0 | `0x07` | `0x02` |

Die Holding Registers sind von **"bediene ich nicht"** zu **"diese Adresse gibt es nicht"** gewechselt. Für den Aufrufer sind beides immer noch Fehler, aber die Bedeutung hat sich umgekehrt. Die Tabelle existiert jetzt, sie hat nur noch kein Holding Register an Adresse 0. `0x07` war nie ein Adressierungsproblem.

## Die Adresstabelle und unser Fehler darin

**Die erste Falle gilt für Modbus ganz allgemein.** Die Dokumentation von Synergy gibt Adressen in der Modicon-Anzeigenotation an: `000001`, `100001`, `300001`, `400001`. Die `Start address` in Peakboard ist der **nullbasierte Protokoll-Offset**. Das erste Relais hat die Startadresse `0` mit Funktionscode 1. Nicht `1` und schon gar nicht `000001`. Dieselbe Falle haben wir von der seriellen Seite her in [Modbus-Wahnsinn](/de/modbus/modbus-rtu/) behandelt.

**Die zweite Falle betrifft speziell modulare I/O.** Wir haben die Bereiche abgefragt, die der Koppler bedient:

| Bereich | FC | Gültiger Bereich | Pro Steckplatz |
|---|---|---|---|
| Coils | 1 | `0-127` | 16 |
| Discrete inputs | 2 | `0-127` | 16 |
| Input registers | 4 | `0-63` | 8 |
| Modulstatus-Bits | 2 | `1000-1127` | 16 |

8 Steckplätze x 16 = 128. 8 x 8 = 64. Sauber, offensichtlich, und es legt genau eine Schlussfolgerung nahe: Jeder Steckplatz besitzt einen festen Block, ein Modul in Steckplatz *N* beginnt also bei *(N-1) x 16*.

**Diese Schlussfolgerung ist falsch**, und wir haben zwei Tage lang danach gearbeitet, bevor wir es gemerkt haben.

Ein Blick zurück auf den Screenshot des Configurators: SIM-8 in Steckplatz 1, RLY-16 in Steckplatz 2, AI4-AO2 in Steckplatz 3. Nach der Steckplatzformel müssten die Relais auf den Coils 16-31 liegen. Sie liegen auf den Coils **0-15**. Die tatsächliche Regel:

> **Adressen werden ab 0 lückenlos über die tatsächlich vorhandenen Kanäle vergeben, in Steckplatzreihenfolge. Ein leerer oder nicht passender Steckplatz verbraucht nichts.**

Die Bereiche `0-127` und `0-63` sind eine *Reserve* für acht Steckplätze. Sie sind keine Adresstabelle. Nur die ersten N Adressen sind durch echte Hardware hinterlegt.

Warum die falsche Formel überlebt hat, ist lehrreicher als die Formel selbst: **Der SIM-8 war das einzige Eingangsmodul, und er steckte in Steckplatz 1.** Beide Modelle sagen dafür die digitalen Eingänge `0-7` voraus. Jede Prüfung, die wir gemacht haben, war zufällig ein Fall, in dem beide Modelle übereinstimmen, und so hat jede Prüfung sie "bestätigt". Der erste Test, der die beiden unterscheiden konnte, war, auf eine Coil zu schreiben und hinzuhören.

Coils 0-15 einschalten, dann 16-23, dann 0-15 wieder freigeben, ergab **Klicken, Stille, Klicken**. Nach der Steckplatzformel ergibt derselbe Test genau das Umgekehrte - Stille, Klicken, Stille. Das ist der Unterschied zwischen einem Test, der eine Annahme bestätigt, und einem, der sie widerlegen kann.

Und der Export des Configurators hatte es die ganze Zeit gesagt:

```
SLM-SIM-8        slotIndex=1   discrete in    posStart=0    channels=8
SLM-RLY-16       slotIndex=2   coils          posStart=0    channels=16
SLM-AI4-AO2-mA   slotIndex=3   input regs     posStart=0    channels=4
SLM-AI4-AO2-mA   slotIndex=3   holding regs   posStart=0    channels=2
```

`posStart=0` bei jedem Eintrag, bei den Steckplatzindizes 1, 2 und 3. Jeder Bereich wird unabhängig ab null nummeriert, und der Steckplatzindex spielt dabei überhaupt keine Rolle. Wir exportieren die Tabelle, lesen die `posStart`-Werte und glauben ihnen mehr als jeder Formel, die wir uns eingeredet haben - diese hier eingeschlossen.

Unser Rack ergibt also:

| Modul | Bereich | Funktionscode | Adressen |
|---|---|---|---|
| SLM-SIM-8, 8 Eingänge | Discrete inputs | 2 | `0-7` |
| SLM-RLY-16, 16 Ausgänge | Coils | 1 lesen / 5 schreiben | `0-15` |
| SLM-AI4-AO2, 4 Eingänge | Input registers | 4 | `0-3` |
| SLM-AI4-AO2, 2 Ausgänge | Holding registers | 3 lesen / 6 schreiben | `0-1` |

**Die Folgerung daraus ist der Teil, den wir uns merken sollten:** Weil die Adressen lückenlos vergeben werden, nummeriert *jede* Änderung am Rack alles dahinter neu. Ziehen wir den SIM-8, verschiebt sich jeder Analogeingang. Es gibt keine stabile, aus dem Steckplatz abgeleitete Adresse, auf die wir zurückgreifen könnten. Nach jedem Eingriff an der Schiene exportieren und prüfen wir also erneut.

## Der stille Fehler

Dieser Punkt verdient eine eigene Überschrift.

Wir haben auf die Coils 16-39 geschrieben - Adressen innerhalb der Reserve, hinter denen überhaupt nichts steckt. Das Gerät hat ein **ganz normales Modbus-Write-Echo** zurückgegeben. Keine Exception. Der Wert ist einfach verschwunden. Lesen wir denselben Bereich, kommen saubere, plausible Nullen zurück.

> **Eine Peakboard-Anwendung, die auf die falsche Adresse zeigt, sieht völlig gesund aus.** Schreibzugriffe werden bestätigt, Lesezugriffe liefern ordentliche Nullen, nichts wird protokolliert, und keine Schicht des Stacks meldet irgendetwas, das wir abfangen könnten.

Ein Dashboard, das aus einem leeren Steckplatz gespeist wird, zeigt für immer eine Spalte voller Nullen. Zieht jemand nächstes Jahr ein Modul, zeigt es einfach weiter plausible Daten an.

Der einzige ehrliche Beweis, dass eine Ausgangsadresse echt ist, ist **physisches Schalten**: Coil schreiben, Relais schließen hören. Bei Eingängen legen wir einen Schalter um und sehen zu, wie sich der Wert bewegt. Das machen wir bei der Inbetriebnahme einmal pro Adressblock und notieren, was nachgewiesen wurde.

Wenn wir schon dabei sind, lohnt es sich, auch die *Bitreihenfolge* nachzuweisen, und zwar mit einem asymmetrischen Muster. Wir haben die Schalter CH1 + CH2 + CH5 gesetzt und `0b00010011` zurückgelesen, was bestätigt, dass CH1 das niederwertigste Bit ist. Ein symmetrisches Muster wie CH1 + CH8 liefert auf einem MSB-first-Gerät dasselbe Byte, und wir hätten eine Anwendung ausgeliefert, in der jeder Kanal unbemerkt vertauscht ist.

## Anbindung an Peakboard

Jetzt kommt die einfache Hälfte. Peakboard spricht Modbus TCP nativ, wir brauchen also eine Verbindung und eine Datenquelle pro Block.

Die Verbindung besteht aus drei Feldern: der IP-Adresse, Port 502 und einer Unit ID. Der SLM-MX **ignoriert die Unit ID vollständig** - 0, 1, 2 und 255 verhalten sich alle gleich. Peakboard möchte einen Wert, also tragen wir `1` ein und messen dem keine Bedeutung bei.

![Peakboard-Modbus-Datenquelle, die acht digitale Eingänge vom Modul Synergy Logic SLM-SIM-8 liest](/assets/2026-10-05/peakboard-modbus-data-source-discrete-inputs-slm-sim-8.png)

Der Relaisblock ist derselbe Dialog mit dem Funktionscode `Read coils (0x01)` und 16 Datenpunkten:

![Peakboard-Modbus-Datenquelle, die sechzehn Coils vom Relaismodul Synergy Logic SLM-RLY-16 liest](/assets/2026-10-05/peakboard-modbus-data-source-coils-slm-rly-16.png)

Ein Detail in diesem Screenshot überrascht viele: Die Vorschau zeigt **eine Spalte, immer mit dem Namen `Data_From_0`, und eine Zeile pro Datenpunkt** - nicht eine Spalte pro Register. Acht digitale Eingänge kommen als acht Zeilen zurück, nullbasiert indiziert wie jede andere Liste:

```lua
local n = data.SIM_Inputs.count
for i = 0, 7 do
   if i < n then
      if data.SIM_Inputs[i].Data_From_0 > 0 then
         screens['SLM-MX']['InLed' .. i].background = brushes.fromhex('#FF007A43')
      else
         screens['SLM-MX']['InLed' .. i].background = brushes.fromhex('#FFC2D0DA')
      end
   end
end
```

Auch das Reload-Intervall sollten wir bewusst setzen. Der Standardwert ist 90 Sekunden, was für einen Lagerbestand völlig in Ordnung und für Live-I/O nutzlos ist. Wir lassen diese Datenquellen mit 1 Sekunde laufen.

## Zurückschreiben: Relais brauchen Lua

Lesezugriffe sind deklarativ. **Schreibzugriffe nicht.** Es gibt keine "Schreib"-Datenquelle - jeder Ausgang läuft über ein Skript, mit zwei Funktionen der Verbindung:

```lua
connections.getfromid('<connection-id>').writesinglecoil(0, true)      -- relay 1 on
connections.getfromid('<connection-id>').writesingleregister(0, 16383) -- analog out, raw
```

Unsere Relais-Buttons schalten um, also lesen wir die Coil, invertieren sie und schreiben sie zurück:

```lua
local i = tonumber(idx)
local cur = 0
if data.RLY_Coils.count > i then
   cur = data.RLY_Coils[i].Data_From_0
end
local want = true
if cur > 0 then
   want = false
end
connections.getfromid('<connection-id>').writesinglecoil(i, want)

-- repaint immediately, then let the next poll tell us the truth
local s = screens['SLM-MX']
if want then
   s['RlyLed' .. i].background = brushes.fromhex('#FF007A43')
else
   s['RlyLed' .. i].background = brushes.fromhex('#FFC2D0DA')
end
data.RLY_Coils.reload()
```

Die letzten Zeilen sind wichtig. `reload()` ist **nicht blockierend** - es fordert eine Aktualisierung an und kehrt sofort zurück. Ohne das optimistische Neuzeichnen hinkt die LED dem Relais um bis zu ein ganzes Polling-Intervall hinterher, und die Anwendung fühlt sich kaputt an, obwohl sie einwandfrei funktioniert. Also zeichnen wir, was wir angefordert haben, und lassen es vom nächsten Poll mit der Wahrheit überschreiben.

Damit holen wir uns auch ein wenig von dem zurück, was uns das Problem mit den stillen Schreibzugriffen genommen hat. Ist der Schreibzugriff nicht angekommen, leuchtet die LED auf und springt innerhalb einer Sekunde zurück. Das ist kein Fehler, den wir im Skript abfangen können, aber etwas, das ein Mensch sehen kann.

Ein Hinweis zur Oberfläche: Die Relais-Bedienelemente sollten **Buttons** sein, keine angetippten Rechtecke. Nur ein Button zeigt einen gedrückten Zustand an, und auf einem Touchpanel, das physische Relais schaltet, ist es unangenehm zu bedienen, wenn jede Rückmeldung fehlt.

## Zum Analogmodul

Ehrlicherweise: **Diesen Teil haben wir nicht an der Hardware überprüft.** Der AI4-AO2 braucht für seinen Analogteil eine 24-V-Feldversorgung, die wir nicht verdrahtet haben, daher meldet er aktuell `24V Missing` und liest null. Was folgt, stammt aus der Dokumentation und aus Tests, sollte also besser geprüft als einfach geglaubt werden.

Wichtig zu wissen ist, dass **die Skalierung 13 Bit beträgt, nicht 16 Bit.** Peakboard liest einen rohen uint16, aber das Modul nutzt nur `0-8191`:

* **Eingänge (0-20 mA):** `mA = raw * 20 / 8191`
* **Ausgänge (4-20 mA):** `raw = (mA - 4) * 8191 / 16`

Die Ausgänge sind nicht nur skaliert, sondern auch *versetzt*. 4 mA entsprechen dem Rohwert `0` und 20 mA dem Rohwert `8191`, das Schreiben von `0` bedeutet also nicht "aus" - es bedeutet 4 mA, ein völlig gültiges, aktives Signal. Wenn wir damit ein Ventil ansteuern, ist dieser Unterschied ziemlich wichtig.

## Ergebnis

Ein einzelner Bildschirm mit 1920x1080: links acht Anzeigen, die die Kippschalter des SIM-8 spiegeln, rechts ein 4x4-Raster aus Relais-Buttons, dazu ALL ON und ALL OFF.

![Peakboard-Dashboard mit den digitalen Eingängen des Synergy Logic SLM-SIM-8 und den Relaisausgängen des SLM-RLY-16](/assets/2026-10-05/synergy-logic-slm-mx-peakboard-board-at-rest.png)

Legen wir die Schalter am Modul um, aktualisiert sich das Dashboard innerhalb einer Sekunde:

![Kippschalter am Synergy Logic SLM-SIM-8 umlegen und die Zustände live in Peakboard erscheinen sehen](/assets/2026-10-05/synergy-logic-slm-sim-8-discrete-inputs-live-in-peakboard.gif)

Und ein Tippen auf die Buttons schreibt die Coils direkt auf das Relaismodul, was wir nicht nur sehen, sondern auch hören:

![Relaisausgänge des Synergy Logic SLM-RLY-16 von einem Peakboard-Dashboard aus über Modbus TCP umschalten](/assets/2026-10-05/synergy-logic-slm-rly-16-relay-output-toggle-demo.gif)

Beide Richtungen, und **ohne dass irgendetwas verdrahtet ist.**

Die komplette Anwendung steht oben in diesem Artikel zum Download bereit. Sie enthält fest die IP-Adresse unseres Testgeräts, als Erstes muss also die Serveradresse in der Modbus-Verbindung angepasst werden - und nach allem, was oben über still verschwindende Schreibzugriffe gesagt wurde, ist das Zweite, zu prüfen, ob die Adressen zu dem passen, was tatsächlich auf der Schiene steckt.

## Wo steht es also im Vergleich zum Guide?

Gegenüber den Blöcken mit fester Funktion tauscht die SLM-Familie Bequemlichkeit gegen Flexibilität in der Form.

**Was wir aufgeben.** Keine Weboberfläche, Konfiguration heißt also eine Windows-Anwendung auf irgendjemandes Rechner. Kein MQTT und kein OPC UA - Modbus TCP oder nichts. Kein Hot-Swap. Und eine Adresstabelle, die davon abhängt, was eingesteckt ist, und nicht davon, was im Datenblatt steht.

**Was wir bekommen.** Bis zu acht Module hinter einer IP-Adresse und einer Peakboard-Verbindung. Brauchen wir 48 Relais, oder 16 Relais und 12 Analogeingänge, oder erwarten wir, dass die Zahl der I/Os wächst, dann wählen wir ein weiteres Modul statt eines anderen Produkts. Die festen Blöcke können das überhaupt nicht.

Beim Preis ist das System konkurrenzfähig, aber nicht billig: **$99 für den Koppler** und rund **$191 für einen brauchbaren Knoten mit 16 Eingängen**, sobald ein Modul auf der Schiene steckt. Das liegt ungefähr da, wo auch die festen Blöcke im Guide liegen, nur dass hier die Zahl mit dem Rack wächst - und das Sortiment reicht bis zu Thermoelementen, AC-Eingängen, isolierten Relais und 0-10 V, ohne dass sich auf der Peakboard-Seite etwas ändert.

Sobald die Adresstabelle stimmt, gibt es nichts Raffiniertes mehr zu tun. Modbus TCP ist der schlichteste Transportweg im Guide, und Peakboard unterstützt ihn nativ. Unser Rat in einer Zeile: **Registertabelle exportieren, jeden Block durch physisches Schalten prüfen und beides aufschreiben.** Bei Hardware, die Schreibzugriffe ins Leere bestätigt, sind die Notizen aus der Inbetriebnahme die einzige Diagnose, die wir jemals haben werden.
