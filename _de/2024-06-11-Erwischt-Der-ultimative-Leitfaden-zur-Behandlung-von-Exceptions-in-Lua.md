---
title: "Lua try catch mit pcall und Fehlerbehandlung in Peakboard - Erwischt!"
seo_title: "Lua try catch mit pcall und Fehlerbehandlung in Peakboard"
description: "Lua kennt kein try catch, aber pcall und die Peakboard-Funktion trycatch fangen Fehler in Skripten und Building Blocks ab. Mit Codebeispielen und Download."
date: 2024-06-11 12:00:00 +0200
en_url: /development/lua/try-catch/
tags: lua
image: /assets/2024-06-11/title.png
read_more_links:
  - name: Artikel rund um Lua
    url: https://how-to-dismantle-a-peakboard-box.com/de/entwicklung/lua/
  - name: Erstens kommt es anders - SAP-Exceptions in Lua-Skripten behandeln
    url: /de/sap/fehlerbehandlung-lua/
  - name: Lua-Dokumentation - Fehlerbehandlung und Exceptions (Englisch)
    url: https://www.lua.org/pil/8.4.html
downloads:
  - name: ExceptionHandling.pbmx
    url: /assets/2024-06-11/ExceptionHandling.pbmx
redirect_from:
  - /de/Erwischt-Der-ultimative-Leitfaden-zur-Behandlung-von-Exceptions-in-Lua.html
faq:
  - q: Gibt es try catch in Lua?
    a: "Nein. Lua kennt keine try-catch-Anweisung. Fehler werden mit der Funktion pcall abgefangen, die Code im geschützten Modus ausführt und bei einem Fehler false und die Fehlermeldung zurückgibt. In Peakboard folgen die Funktion trycatch und der Baustein try/catch demselben Muster."
  - q: Wie fängt man Fehler in Lua ab?
    a: "Der Code, der fehlschlagen kann, kommt in eine Funktion, die mit pcall oder xpcall aufgerufen wird, und der erste Rückgabewert zeigt, ob sie ohne Fehler lief. In Peakboard-Skripten liefert trycatch ein Erfolgskennzeichen und ein Ergebnisobjekt, dessen Attribute message und type den Fehler beschreiben."
  - q: Was ist pcall in Lua?
    a: "pcall steht für protected call, also geschützter Aufruf. Die Funktion ruft eine andere Funktion auf und fängt jeden Fehler ab, der darin auftritt, sodass das Skript weiterläuft. Bei Erfolg gibt sie true und die Ergebnisse der Funktion zurück, bei einem Fehler false und das Fehlerobjekt."
permalink: /de/entwicklung/lua/try-catch/
---
Lua hat keine eingebaute try-catch-Anweisung: Standard-Lua fängt Fehler mit `pcall` ab, und Peakboard ergänzt eine eigene Funktion `trycatch`, die den überwachten Code ausführt und ein Erfolgskennzeichen sowie ein Ergebnisobjekt mit Fehlermeldung und Fehlertyp zurückgibt. In diesem Artikel nutzen wir Lua try catch in Peakboard-Skripten und in Building Blocks, mit Beispielen für einen Lua-Fehler und eine fehlgeschlagene SQL-Server-Verbindung.

Oft kommt es anders, als wir erwarten, und Dinge gehen unvorhergesehen kaputt - das gilt für den Alltag genauso wie für Software. Mit Problemen aus dem echten Leben befassen wir uns in diesem Artikel nicht, wohl aber mit Exceptions im Code.

Wenn Code abbricht, sagen wir, dass eine Exception auftritt. Rechnet das Programm damit, kann es die Exception "abfangen" und entsprechend reagieren. Es kann dem Benutzer zum Beispiel eine Fehlermeldung anzeigen oder die Aktion wiederholen, die die Exception ausgelöst hat.

Vor ein paar Monaten haben wir uns die [Exception-Behandlung im SAP-Kontext](/de/sap/fehlerbehandlung-lua/) angesehen. In diesem Artikel geht es um die Exception-Behandlung in Lua.

## Exceptions in Lua-Code

In den meisten modernen Programmiersprachen gibt es einen eigenen Block, der Exceptions abfangen und behandeln kann (wie try-catch in C#). In Lua ist das etwas anders. Hier müssen wir den Code in eine `pcall`-Funktion kapseln. Die technischen Details sind in der [Lua-Dokumentation zur Fehlerbehandlung](https://www.lua.org/pil/8.4.html) gut erklärt. Es sieht komplizierter aus, als es ist. Hier ein Beispiel für die Fehlerbehandlung in LUA:

{% highlight lua %}
local success, result = trycatch(function()

--- Here is the actual code to be monitored

end)

if success then
  -- Everything work as expected
else
   -- The execution failed 
   peakboard.log(result.message)
   peakboard.log(result.type)
end
{% endhighlight %}

Der eigentliche Code wird überwacht, und die Funktion gibt zwei Variablen zurück:
* `success`, ein Boolean, der angibt, ob eine Exception aufgetreten ist oder nicht.
* `result`, ein Objekt mit Informationen zur Exception, falls es eine gab. Es hat folgende Attribute:
  * `message`, die Fehlermeldung.
  * `type`, der Exception-Typ. Abgesehen von dem Typ, der im SAP-Kontext auftritt, gibt es zwei mögliche Typen:
    * `LUA` bedeutet, dass die Exception im Lua-Code aufgetreten ist, zum Beispiel beim Versuch, auf ein nicht vorhandenes Element einer Liste zuzugreifen.
    * `SYS:XXX` wird gesetzt, wenn die Exception `XXX` irgendwo in der Laufzeitumgebung auftritt. Versuchen wir zum Beispiel, uns mit einem Datenserver zu verbinden, der nicht antwortet, lautet der Wert `SYS:SqlException`. Anhand von `XXX` können wir sogar zwischen verschiedenen Arten oder Quellen von Laufzeit-Exceptions unterscheiden.

Hier ein Praxisbeispiel, bei dem wir versuchen, uns mit einem nicht vorhandenen SQL Server zu verbinden:

{% highlight lua %}
local success, result = trycatch(function()
      local con = connections.getfromid("bwV8uGLHlHv9ZgAc5FtzmqRrspU=")
      con.open()
      con.executenonquery('INSERT INTO [Machines] ([MachineName]) VALUES (\'MyMachine\')')
      con.close()
end)

if success then
   screens['Screen1'].txtOutput.text = 'Everything is good!'
else
   screens['Screen1'].txtOutput.text = 'Type: ' .. result.type .. '\nMessage: ' .. result.message
end
{% endhighlight %}

Und so sieht das Ergebnis in der fertigen Peakboard-Anwendung aus:

![Peakboard-App zeigt eine abgefangene SYS:SqlException mit der Meldung, dass der SQL Server nicht gefunden wurde](/assets/2024-06-11/010.png)

Sehen wir uns noch ein Beispiel an, das keine `SYS`-, sondern eine `LUA`-Exception erzeugt, indem es auf ein nicht vorhandenes Datenelement zugreift.

{% highlight lua %}
local success, result = trycatch(function()
      local Dummy = ''
      Dummy = data.MyEmptyList[5].Column_1
end)

if success then
   screens['Screen1'].txtOutput.text = 'Everything is good!'
else
   screens['Screen1'].txtOutput.text = 'Type: ' .. result.type .. '\nMessage: ' .. result.message
end
{% endhighlight %}

Und das Ergebnis:

![Peakboard-App zeigt einen abgefangenen Lua-Fehler vom Typ LUA: cannot access field of PeakboardListElementUserData](/assets/2024-06-11/020.png)

## Lua-Exceptions und pcall in Standard-Lua

In Lua ist eine Exception einfach ein ausgelöster Fehler, entweder durch die Laufzeitumgebung, etwa wenn ein Skript auf einen `nil`-Wert zugreift, oder absichtlich mit der Funktion `error`. Standard-Lua fängt Fehler mit `pcall` (protected call) ab: Die Funktion führt eine andere Funktion aus und gibt bei einem Fehler `false` und die Fehlermeldung zurück, statt das Skript abzubrechen.

{% highlight lua %}
local ok, err = pcall(function()
  error("Machine not found")
end)

if not ok then
  print("Caught error: " .. err)
end
{% endhighlight %}

`error` kann einen String oder jeden anderen Wert auslösen, etwa eine Tabelle mit einem Fehlercode, und `pcall` gibt diesen Wert unverändert zurück. Mit `xpcall` läuft ein Message-Handler, bevor der Fehler zurückgegeben wird, zum Beispiel `debug.traceback`, um festzuhalten, wo der Fehler auftrat. In Peakboard-Skripten deckt die oben gezeigte Funktion `trycatch` denselben Zweck ab und zeigt zusätzlich, ob der Fehler aus dem Lua-Code oder aus der Laufzeitumgebung stammt.

## Try/catch in Building Blocks

Der folgende Screenshot zeigt dasselbe Beispiel wie oben, diesmal aber mit Building Blocks gebaut. Der eigentliche Code steckt im try/catch-Rahmen (markiert mit **1**). Es gibt zwei Zweige: einen für den Erfolg und einen für den Fehlerfall. Außerdem gibt es drei generierte Variablen, die im Fehlerfall verwendet werden können (markiert mit **2**). **Error message** und **type** entsprechen dem Lua-Beispiel oben. **Code** wird nur im SAP-Kontext verwendet.

![Peakboard-Bausteine mit Try-catch-Rahmen für ein SQL-INSERT in Machines, bei Fehlern mit errmsg, errtype und errcode](/assets/2024-06-11/030.png)

## Fazit

Exceptions abzufangen ist in vielen Situationen sinnvoll, weil sich so Anwendungen bauen lassen, die auf unerwartete Ereignisse reagieren können. Mit den eingebauten Funktionen von Peakboard, sowohl in Building Blocks als auch in reinem Lua, lässt sich Code ganz einfach in try/catch-Blöcke packen, und auftretende Fehler lassen sich sauber behandeln.

## Weitere Artikel zu Lua

Wie Lua-Skripte Werte aus JSON lesen, zeigt unser Artikel zu [JPath in Peakboard-Skripten](/de/entwicklung/lua/jpath/), und Fehler aus SAP-Aufrufen behandelt die [Fehlerbehandlung bei SAP in Lua](/de/sap/fehlerbehandlung-lua/). Alle Lua-Artikel liegen in unserem Ordner [Lua](/de/entwicklung/lua/).
