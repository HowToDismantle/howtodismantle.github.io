---
title: "Safety Cross automatisch mit SAP-Daten in Peakboard füllen"
description: "Ein Safety Cross zeigt Unfälle pro Tag des Monats in Grün, Orange oder Rot. Wir füllen es in Peakboard automatisch aus SAP-HR-Abwesenheiten der Tabelle PA2001."
date: 2024-09-23 12:00:00 +0200
en_url: /sap/safety-cross/
tags: sap
image: /assets/2024-09-23/title.png
read_more_links:
  - name: SAP im Turbomodus - 10 epische Anwendungsfälle und wie wir sie umsetzen
    url: /de/sap/anwendungsfaelle/
  - name: Den perfekten RFC-Funktionsbaustein für Peakboard bauen
    url: /de/sap/rfc-funktionsbaustein/
  - name: SAP-Fertigung zerlegt - Die nächsten Aufträge eines Arbeitsplatzes mit der Transaktion COOIS in Peakboard abrufen
    url: /de/sap/coois/
downloads:
  - name: SAPSafetyCross.pbmx
    url: /assets/2024-09-23/SAPSafetyCross.pbmx
redirect_from:
  - /de/Lean-Management-auf-dem-naechsten-Level-Automatisiertes-Sicherheitskreuz-mit-SAP-und-Peakboard.html
permalink: /de/sap/safety-cross/
---

Ein Safety Cross (Sicherheitskreuz) ist eine Lean-Tafel mit 31 Feldern, eins für jeden Tag des Monats, die grün, orange oder rot gefärbt werden, je nachdem, ob an diesem Tag ein Unfall passiert ist. In diesem Artikel füllen wir es in Peakboard automatisch aus SAP-HR-Daten und lesen dafür die Abwesenheiten mit dem Subtyp `0270` aus der Tabelle `PA2001` für den laufenden Monat.

Ein [Sicherheitskreuz (Safety Cross)](https://www.google.com/search?q=what+is+a+sfety+cross&rlz=1C1GEWG_deDE994DE994&oq=what+is+a+sfety+cross&gs_lcrp=EgZjaHJvbWUyBggAEEUYOTILCAEQABgNGBMYgAQyCwgCEAAYDRgTGIAEMgsIAxAAGA0YExiABDILCAQQABgNGBMYgAQyCwgFEAAYDRgTGIAEMgsIBhAAGA0YExiABDILCAcQABgNGBMYgAQyCggIEAAYDRgTGB4yCggJEAAYExgWGB7SAQgzNDMwajBqNKgCALACAQ&sourceid=chrome&ie=UTF-8) ist eine der gängigsten Methoden, um Arbeitssicherheit in der Lean-Produktion sichtbar zu machen.

Das Kreuz besteht üblicherweise aus 31 Rechtecken, die für die 31 Tage eines Monats stehen. Jeden Tag wird das entsprechende Rechteck eingefärbt, je nachdem, was passiert ist:
* **Grün** - Kein Unfall
* **Orange** - Leichter Unfall
* **Rot** - Schwerer Unfall

Im Idealfall ist am Monatsende also das ganze Kreuz grün. Genau das wollen Führungskräfte sehen.

Normalerweise wird das Kreuz von Hand eingefärbt. Das geht natürlich besser. In diesem Artikel zeigen wir, wie sich ein digitales Sicherheitskreuz automatisch mit Daten aus dem SAP-HR-Modul füllen lässt. Dafür sind in SAP keinerlei Änderungen oder Erweiterungen nötig. Jeder kann die Demo-PBMX herunterladen, seine Zugangsdaten eintragen und sofort loslegen. Es ist eine Out-of-the-box-Lösung, die mit buchstäblich jedem SAP-System funktioniert.

## Die SAP-Seite

Die Grundidee ist, dass jeder Unfall in der Produktion einen Abwesenheitssatz in SAP HR erzeugt. Fehlt der Mitarbeiter ein oder zwei Tage, ist es ein leichter Unfall. Fehlt er drei oder mehr Tage, ist es ein schwerer Unfall.

HR-Daten sind in SAP in sogenannten "Infotypen" organisiert. Diese Infotypen haben Nummern. Der Infotyp, den wir suchen, hat die Nummer 2001. Außerdem brauchen wir einen Filter auf den Subtyp. In unserem Fall ist das der Subtyp 0270, der für Arbeitsunfälle steht.

Der folgende Screenshot zeigt eine Liste von Abwesenheitssätzen in der Transaktion PA30. Neben regulären Urlaubstagen gibt es vier Unfallsätze. (Das sind natürlich nur Beispieldaten. Wenn ein einzelner Mitarbeiter vier Unfälle in zwei Wochen hat, stimmt etwas mit dem Unternehmen nicht!)

![SAP-PA30-Abwesenheitsübersicht mit vier Einträgen vom Typ 0270 Industrial accident im Juni 2024 für Peakboard](/assets/2024-09-23/010.png)

Die Tabelle, in der die Infotypen gespeichert sind, heißt `PAXXXX`, wobei `XXXX` die Nummer des Infotyps ist. Wir verwenden also die Tabelle `PA2001` mit `SUBTY = 0270` für den Subtyp. Außerdem nutzen wir das Datumsfeld `BEDGA`, um die Daten auf den aktuellen Monat einzugrenzen. Damit haben wir die Rohdaten für unser Sicherheitskreuz.

## Die Datenquelle einrichten

Im Peakboard Designer richten wir zuerst eine Zeit-Datenquelle ein, weil wir später den aktuellen Monat bestimmen müssen.

Außerdem brauchen wir eine SAP-Datenquelle. Hier die XQL-Abfrage, mit der wir die Daten auswählen:

{% highlight sql %}
ELECT PERNR, BEGDA, ABWTG FROM PA2001 
where BEGDA >= '20240601' and BEGDA <= '20240631' 
and SUBTY = '0270';
{% endhighlight %}

Die Abfrage muss außerdem dynamisch werden. Der Monatswert in den beiden Datumswerten soll immer der aktuelle Monat sein. Deshalb ergänzen wir den XQL-Code um etwas LUA, das den aktuellen Monat ermittelt:

{% highlight lua %}
return "SELECT PERNR, BEGDA, ABWTG FROM PA2001 " ..
"where BEGDA >= '2024" .. data.MyTimer.format('MM') .. "01' ".. 
"and BEGDA <= '2024" .. data.MyTimer.format('MM') .. "31' "..
"and SUBTY = '0270';"
{% endhighlight %}

So sieht der Dialog der Datenquelle aus. Im Vorschauraster rechts sind die Rohdaten zu sehen, die zu den Daten passen, die wir oben in der Transaktion PA30 gesehen haben.

![Peakboard-SAP-Datenquelle mit Lua-Skript für SELECT PERNR, BEGDA, ABWTG FROM PA2001 und vier Unfallzeilen in der Vorschau](/assets/2024-09-23/020.png)

## Das Kreuz bauen

Auf der Arbeitsfläche unseres Projekts fügen wir eine Reihe von Textfeldern hinzu, die zusammen ein Kreuz bilden. Wir benennen die Textfelder nach dem Tag, für den sie stehen, damit wir sie später im Skript leicht ansprechen können.

![Peakboard-Designer-Bildschirm SAP Safety Cross mit 31 Tagesfeldern, Feld 3 ausgewählt mit Steuerelementname txt3 für Skripte](/assets/2024-09-23/030.png)

## Das Skript erstellen

Das Reload-Skript der SAP-Datenquelle ist der Zauber, der aus den Rohdaten eingefärbte Textfelder macht. Das Skript ist einfach und ließe sich problemlos mit Building Blocks umsetzen. Wir verwenden in diesem Artikel aber LUA, weil wir jeden Tag einzeln behandeln müssen und das mit LUA kompakter geht.

![Peakboard-Skripteditor mit dem Lua-Reload-Skript von SAPAbsenceThisMonth, das txt1 bis txt31 nach BEGDA und ABWTG einfärbt](/assets/2024-09-23/040.png)

Zuerst prüfen wir für jeden Tag, ob es der heutige Tag oder ein Tag davor ist. Wenn ja, setzen wir das Textfeld auf Grün. Wenn nicht, bleibt es in der neutralen Standardfarbe. Im folgenden Skript sind nur Tag 1 und Tag 31 zu sehen. Der Rest ist weggelassen, damit der Code übersichtlicher bleibt.

{% highlight lua %}
if data.MyTimer.format('dd') >= '01' then screens['Main'].txt1.background = brushes.green end
[.....]
if data.MyTimer.format('dd') >= '31' then screens['Main'].txt31.background = brushes.green end
{% endhighlight %}

Im nächsten Block durchlaufen wir den gesamten SAP-Datensatz. Den SAP-Datumswert wandeln wir so in den jeweiligen Tag um:

{% highlight lua %}
string.sub(current['BEGDA'], 7, 9)
{% endhighlight %}

Die Anzahl der Abwesenheitstage wandeln wir so von einem String in eine Zahl um:

{% highlight lua %}
AbsenceDays = math.tonumber(current['ABWTG'])
{% endhighlight %}

Dann prüfen wir jeden Eintrag und jeden Tag. Weist die Anzahl der Abwesenheitstage auf einen schweren oder leichten Unfall hin, setzen wir die Farbe des Textfelds entsprechend.

{% highlight lua %}
for index = 0, data.SAPAbsenceThisMonth.count - 1 do

	local current = data.SAPAbsenceThisMonth[index]
	local Day = string.sub(current['BEGDA'], 7, 9)
	local AbsenceDays = math.tonumber(current['ABWTG'])

	if Day == '01' and AbsenceDays < 3 then screens['Main'].txt1.background = brushes.orange end
	[.....]
	if Day == '31' and AbsenceDays < 3 then screens['Main'].txt31.background = brushes.orange end
	
	if Day == '01' and AbsenceDays >= 3 then screens['Main'].txt1.background = brushes.red end
	[.....]	
	if Day == '31' and AbsenceDays >= 3 then screens['Main'].txt31.background = brushes.red end
		
end
{% endhighlight %}

## Ergebnis und Fazit

Der folgende Screenshot zeigt das Endergebnis auf Basis unserer Beispieldaten von oben. Alle Farben sind gemäß der Logik für leichte und schwere Unfälle gesetzt.

Das LUA-Skript ist wirklich einfach und lässt sich leicht anpassen. Ebenso einfach wäre es, die XQL-Abfrage so zu ändern, dass sie die Daten auf bestimmte Teams eingrenzt oder andere Infotypen verwendet.

![Peakboard SAP Safety Cross zur Laufzeit, grüne Tage, orange Tage 3, 4 und 10 für leichte und roter Tag 14 für schweren Unfall](/assets/2024-09-23/050.png)
