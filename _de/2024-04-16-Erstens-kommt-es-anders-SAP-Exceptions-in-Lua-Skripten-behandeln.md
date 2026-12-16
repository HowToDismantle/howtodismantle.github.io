---
title: "SAP-Fehlerbehandlung in Lua-Skripten"
description: "SAP-Fehlerbehandlung in Lua: Wir packen den XQL-Aufruf in trycatch, prüfen ex.type auf SAP und lesen den Namen der ABAP-Exception aus ex.code."
date: 2024-04-16 00:00:00 +0200
en_url: /sap/exception-handling-lua/
tags: sap lua
image: /assets/2024-04-16/title.png
read_more_links:
  - name: Artikel rund um SAP
    url: https://how-to-dismantle-a-peakboard-box.com/de/sap/
  - name: Feuer und Flamme für SAP - Lua-Skripte perfekt mit SAP verbinden
    url: /de/sap/lua-scripting/
  - name: BAPI_PRODORD_GET_DETAIL zerlegt - Details zu Fertigungsaufträgen aus SAP lesen
    url: /de/sap/bapi-prodord-get-detail/
downloads:
  - name: SAPExeptionHandling.pbmx
    url: /assets/2024-04-16/SAPExeptionHandling.pbmx
redirect_from:
  - /de/Erstens-kommt-es-anders-SAP-Exceptions-in-Lua-Skripten-behandeln.html
permalink: /de/sap/fehlerbehandlung-lua/
---

SAP-Fehlerbehandlung in Lua-Skripten heißt, die klassischen ABAP-Exceptions abzufangen, die RFC-Funktionsbausteine und BAPIs auslösen und die die Transaktion `SE37` im Reiter Ausnahmen auflistet. In diesem Artikel packen wir den XQL-Aufruf in `trycatch`, prüfen, ob `ex.type` den Wert `SAP` hat, und lesen den Namen der Exception aus `ex.code` in Peakboard.

Wer diesen Blog liest, weiß: Es gibt hier [jede Menge Artikel über SAP](/de/sap/). Der letzte war [Feuer und Flamme für SAP - Lua-Skripte perfekt mit SAP verbinden](/de/sap/lua-scripting/). In diesem Artikel fehlte allerdings noch etwas, das wir jetzt nachholen.

Hier sehen wir uns an, wie wir ABAP-Exceptions behandeln, wenn wir aus Peakboard heraus RFC-Funktionsbausteine oder BAPIs in SAP aufrufen.

## RFC-Exceptions

SAP ABAP hat eine sehr eigene (manche würden sagen: altmodische) Art, Exceptions in Funktionsbausteinen zu behandeln. Werfen wir einen Blick in die Transaktion `SE37`, finden wir dort den Reiter **Exceptions**.

Der folgende Screenshot zeigt einen einfachen Standard-RFC-Funktionsbaustein namens `SD_RFC_CUSTOMER_GET`. Er liefert eine Liste von Kunden, passend zum Suchmuster für Kundenname und Kundennummer (`NAME1` und `KUNNR`). Wie im Screenshot zu sehen ist, wirft der Funktionsbaustein zwei Exceptions (ja, wir sprechen hier tatsächlich von *werfen*).

* `NOTHING_SPECIFIED` wird geworfen, wenn der Aufrufer keine brauchbaren Importparameter übergibt.
* `NO_RECORD_FOUND` wird geworfen, wenn das Suchmuster zu keinen Datenzeilen in der Ergebnismenge führt.

![SAP-SE37-Reiter Ausnahmen von SD_RFC_CUSTOMER_GET mit NOTHING_SPECIFIED und NO_RECORD_FOUND, abgefangen in Peakboard-Lua](/assets/2024-04-16/010.png)

## Exceptions in Lua behandeln

Der Aufruf der Funktion `SD_RFC_CUSTOMER_GET` ist unkompliziert. Unsere Peakboard-Anwendung hat eine schlichte Oberfläche, die den Benutzer nach seiner Eingabe fragt. Der eigentliche SAP-Aufruf erfolgt, sobald der Button gedrückt wird. Für den Aufruf verwenden wir Lua.

![Peakboard-Designer-Bildschirm mit Kundensuchfeld mit dem Muster Th* und der Schaltfläche Look up customers samt Eigenschaften](/assets/2024-04-16/020.png)

Hier der grundlegende Lua-Code für den Aufruf. Das XQL hat einen dynamischen Anteil, der über einen Platzhalter befüllt wird. Das XQL liefert eine Tabelle zurück, die sich leicht weiterverarbeiten lässt.

{% highlight lua %}
local con = connections.getfromid('As4kF5peAjw+3MIuEQf3Fc1kEeY=')

local xql = [[
EXECUTE FUNCTION 'SD_RFC_CUSTOMER_GET'
  EXPORTS
    NAME1   = '@MySearchPattern'
   TABLES
      CUSTOMER_T INTO @RetVal
  ]]
  
xql = string.gsub(xql, '@MySearchPattern', screens['Screen1'].txtCustomerFilter.text)

local returntable = con.execute(xql)  

peakboard.log(returntable.count .. ' rows found')
{% endhighlight %}

Der Trick besteht darin, dass die Funktion `execute` in einen Try-Catch-Block gehört:

{% highlight lua %}
local res, ex = trycatch(function()
	returntable = con.execute(xql)  
end)
{% endhighlight %}

Der Try-Catch-Block gibt zwei Variablen zurück:

- `res`: ein Boolean, der angibt, ob der Aufruf fehlerfrei durchlief (true) oder ein Fehler aufgetreten ist (false).
- `ex`: ein Exception-Objekt, mit dem wir die Details des aufgetretenen Problems genauer untersuchen können.

Ist ein Fehler aufgetreten (`res` ist false), lässt sich der Fehler über `ex.type` untersuchen. Enthält `ex.type` den Wert `SAP`, ist eine ABAP-Exception aufgetreten. In diesem Fall liefert `ex.code` den eigentlichen Exception-String, den wir vorhin in `SE37` gesehen haben. So können wir gezielt darauf reagieren, welche Exception geworfen wurde.

Bei allen anderen Fehlern (zum Beispiel wenn die Verbindung zu SAP nicht aufgebaut werden kann oder das XQL einen Syntaxfehler enthält) schreiben wir mit `ex.message` eine allgemeine Fehlermeldung ins Log.

{% highlight lua %}
if res then
  peakboard.log(returntable.count .. ' rows found')
else
  if ex.type == 'SAP' and ex.code == 'NO_RECORD_FOUND' then
 	  peakboard.log('No data rows found')
  else
    peakboard.log('Unexpected error of type: ' .. ex.type
	  .. ', message: ' .. ex.message)
  end   
end
{% endhighlight %}

## Fazit

Wann immer wir XQL in einem echten Projekt einsetzen, ist es eine gute Gewohnheit, die Fehlerobjekte so zu prüfen und zu verarbeiten, wie in diesem Artikel gezeigt. Selbst wenn ein RFC-Funktionsbaustein eigentlich keine ABAP-Exceptions werfen sollte, können sie durch unvorhersehbare Umstände trotzdem auftreten.
