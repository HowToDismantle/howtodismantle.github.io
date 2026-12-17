---
title: "Funktionen in eigenen Peakboard-Extensions"
description: "Teil 3 zu eigenen Peakboard-Extensions: Wir ergänzen eine eigene Datenquelle um Funktionen, mit einfachen Werten, Tabellenparametern und Objekten als Rückgabe."
date: 2026-01-14 00:00:00 +0000
en_url: /development/extensions/functions/
tags: dev
image: /assets/2026-01-14/title.png
image_header: /assets/2026-01-14/title.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um Entwicklung
    url: /de/entwicklung/
downloads:
  - name: Source code for this article
    url: https://github.com/HowToDismantle/howtodismantle.github.io/tree/main/assets/2026-01-14/MeowExtension
  - name: ExtensionCalls.pbmx
    url: /assets/2026-01-14/ExtensionCalls.pbmx
redirect_from:
  - /de/Plug-in-Baby-Der-ultimative-Leitfaden-fuer-eigene-Peakboard-Extensions-Spass-mit-Funktionen.html
permalink: /de/entwicklung/extensions/funktionen/
---
Eine eigene Peakboard-Datenquelle kann Funktionen anbieten, die Skripte und Bausteine aufrufen, etwa um Daten an das Quellsystem zurückzuschicken. In diesem dritten Teil unserer Serie bauen wir eine einfache Funktion, eine Funktion mit Tabellenparameter und eine Funktion, die ein Objekt zurückgibt. Der vorige Teil behandelt [Parameter und Nutzereingaben](/de/entwicklung/extensions/parameter/).

Dieser Artikel ist der dritte Teil unserer Serie über eigene Peakboard-Extensions:
* [Teil I - Die Grundlagen](/de/entwicklung/extensions/grundlagen/)
* [Teil II - Parameter und Benutzereingaben](/de/entwicklung/extensions/parameter/)
* [Teil III - Eigene Funktionen](/de/entwicklung/extensions/funktionen/)
* [Teil IV - Ereignisgesteuerte Datenquellen](/de/entwicklung/extensions/ereignisgesteuerte-datenquellen/)

Im [ersten Teil dieser Serie](/de/entwicklung/extensions/grundlagen/) haben wir die Grundlagen eigener Peakboard-Extensions erklärt. Wir haben eine einfache Peakboard-Extension namens `MeowExtension` gebaut, indem wir zwei Klassen in .NET angelegt haben:
* Eine, die die Metadaten der Extension festlegt.
* Eine, die die Datenquelle *Cat List* definiert.

Im [zweiten Teil dieser Serie](/de/entwicklung/extensions/parameter/) haben wir gezeigt, wie sich eine eigene Datenquelle um Konfigurationsoptionen erweitern lässt. Wir haben unserer Cat-List-Datenquelle Optionen wie *IsItARealCat* und *Age* hinzugefügt.

Im heutigen Artikel geht es darum, **Funktionen** für eine eigene Datenquelle anzulegen.

Voraussetzung sind [Teil eins](/de/entwicklung/extensions/grundlagen/) und [Teil zwei](/de/entwicklung/extensions/parameter/) dieser Serie, ohne sie ergibt dieser Artikel wenig Sinn. Der [fertige Code zu diesem Artikel](https://github.com/HowToDismantle/howtodismantle.github.io/tree/main/assets/2026-01-14/MeowExtension) liegt außerdem auf GitHub.

## Funktionen eigener Datenquellen

Eine Datenquelle kann Funktionen bereitstellen, mit denen sich mehr erledigen lässt als reine Datenabfragen.

Die eingebaute SQL-Datenquelle zum Beispiel liest Daten aus einer SQL-Datenbank. Was aber, wenn wir stattdessen Daten in eine Datenbank **einfügen** wollen? Dann verwenden wir die Funktion *Run SQL query*. Diese Funktion stellt die SQL-Datenquelle bereit, und mit ihr lässt sich ein beliebiger SQL-Befehl ausführen.

Unser Ziel für heute ist, unserer Cat-List-Datenquelle drei Funktionen hinzuzufügen:
1. `AddMyNumbers`, die die Summe zweier Zahlen zurückgibt.
1. `PrintMyTableToLog`, die eine Tabelle ins Log schreibt.
1. `GetACat`, die die Daten einer Katze namens Tom zurückgibt.

Jede dieser Funktionen zeigt ein anderes Konzept eigener Datenquellenfunktionen. Am Ende ist klar, wie sich eigene Datenquellenfunktionen mit unterschiedlichen Parameter- und Rückgabetypen anlegen und verwenden lassen.

## Eine einfache Funktion anlegen

Zuerst kümmern wir uns um die Grundlagen eigener Funktionen. Dazu fügen wir unserer Cat-List-Datenquelle eine einfache Funktion namens `AddMyNumbers` hinzu. Sie nimmt zwei Zahlen entgegen und gibt ihre Summe zurück.

Um einer Datenquelle eine Funktion hinzuzufügen, gehen wir so vor:
1. Wir **deklarieren** die Funktion im Feld `Functions` der Datenquelle. In diesem Schritt legen wir Name, Parameter und Rückgabetyp der Funktion fest.
1. Wir **definieren** die Funktion in der Funktion `ExecuteFunctionOverride`. Dieser Schritt liefert die Implementierung der Funktion.

### Die Funktion deklarieren

Zum Deklarieren der Funktion ergänzen wir unsere `CustomListDefinition` innerhalb von `GetDefinitionOverride()` um ein Feld `Functions`. Das Feld `Functions` ist eine Collection, die **alle** Funktionsdeklarationen unserer Datenquelle enthält (im Moment fügen wir allerdings nur unsere erste Funktion hinzu).

{% highlight csharp %}
protected override CustomListDefinition GetDefinitionOverride()
{
    return new CustomListDefinition
    {
        ID = "CatCustomList",
        // ...

        // List of function declarations.
        Functions = new CustomListFunctionDefinitionCollection
        {
            // The first function declaration.
            new CustomListFunctionDefinition
            {
                Name = "AddMyNumbers",
                Description = "Adds two numbers",
                InputParameters = new CustomListFunctionInputParameterDefinitionCollection
                {
                    new CustomListFunctionInputParameterDefinition
                    {
                        Name = "FirstNumber",
                        Type = CustomListFunctionParameterTypes.Number,
                        Description = "The first number to be added"
                    },
                    new CustomListFunctionInputParameterDefinition
                    {
                        Name = "SecondNumber",
                        Type = CustomListFunctionParameterTypes.Number,
                        Description = "The first number to be added"
                    }
                },
                ReturnParameters = new CustomListFunctionReturnParameterDefinitionCollection
                {
                    new CustomListFunctionReturnParameterDefinition
                    {
                        Name = "Result",
                        Type = CustomListFunctionParameterTypes.Number,
                        Description = "The result of the addition"
                    }
                }
            }
            // If we had more functions, we would add the declarations here.
        }
    };
}
{% endhighlight %}

### Die Funktion definieren

Zum Definieren unserer Funktion überschreiben wir `ExecuteFunctionOverride()`. **Alle** Funktionen unserer Datenquelle laufen über `GetDefinitionOverride()`. Mit einer `if`-Anweisung trennen wir die Implementierungen der einzelnen Funktionen. (Im Moment haben wir allerdings nur eine Funktion.)

Die **Argumente** unserer Funktion erhalten wir über `context.Values[i].GetValue()`, wobei `i = 0` das erste Argument ist, `i = 1` das zweite usw.

Um etwas **zurückzugeben**, verpacken wir den Rückgabewert in ein `CustomListExecuteReturnContext`-Objekt und geben diesen `CustomListExecuteReturnContext` zurück.

{% highlight csharp %}
protected override CustomListExecuteReturnContext ExecuteFunctionOverride(CustomListData data, CustomListExecuteParameterContext context)
{
    // If the function is `AddMyNumbers`...
    if (context.FunctionName.Equals("AddMyNumbers", StringComparison.InvariantCultureIgnoreCase))
    {
        // Get the arguments.
        Double FirstNumber = (Double)context.Values[0].GetValue();
        Double SecondNumber = (Double)context.Values[1].GetValue();

        // Wrap the return value inside a CustomListExecuteReturnContext.
        var returncontext = new CustomListExecuteReturnContext();
        returncontext.Add(FirstNumber + SecondNumber);   

        return returncontext;
    } // If we had more functions, we would add additional `else if (...)` blocks here.
    else
    {
        throw new DataErrorException("Function is not supported in this version.");
    }
}
{% endhighlight %}

### Die Funktion verwenden

Jetzt bauen wir unsere Extension neu, und unsere eigene Funktion steht im Peakboard Designer zur Verfügung.

Anders als eingebaute Datenquellenfunktionen erscheinen eigene Datenquellenfunktionen allerdings nicht als eigenständige Building Blocks. Um eine eigene Funktion auszuführen, brauchen wir daher einen dieser Building Blocks, die eigene Funktionen aufrufen:
* *Run function*
* *Run function with return value*

In unserem Fall hat `AddMyNumbers` einen Rückgabewert, also verwenden wir den Building Block *Run function with return value*. Darin wählen wir unsere Datenquelle und die eigene Funktion aus und tragen die Argumente für die Funktion ein:
![Peakboard Building Block Run function with return value ruft AddMyNumbers auf MyCats mit 5 und 7 auf, Ausgabe in txtOutput](/assets/2026-01-14/peakboard-custom-function-building-block.png)

## Eine Funktion mit Tabellenparameter anlegen

Als Nächstes legen wir eine Funktion mit einem Tabellenparameter an. Sie heißt `PrintMyTableToLog`, nimmt eine Tabelle entgegen und schreibt diese Tabelle ins Log.

### Die Funktion deklarieren

In der Funktionsdeklaration setzen wir den Parametertyp auf `CustomListFunctionParameterTypes.Collection`:

{% highlight csharp %}
new CustomListFunctionDefinition
{
    Name = "PrintMyTableToLog",
    InputParameters = new CustomListFunctionInputParameterDefinitionCollection
    {
        new CustomListFunctionInputParameterDefinition
        {
            Name = "MessageTable",
            Type = CustomListFunctionParameterTypes.Collection,
            Description = "A table containing messages"
        }
    }
},
{% endhighlight %}

### Die Funktion definieren

In der Funktionsdefinition holen wir das Tabellenargument über `context.Values[0].CollectionValue`. Dann durchlaufen wir die Zeilen der Tabelle und schreiben sie ins Log.

{% highlight csharp %}
else if (context.FunctionName.Equals("PrintMyTableToLog", StringComparison.InvariantCultureIgnoreCase))
{
    CustomListObjectElementCollection MyTab = context.Values[0].CollectionValue;

    foreach(CustomListObjectElement row in MyTab)
    {
        this.Log.Info($"{row["MessageType"]}: {row["Message"]}");
    }

    return new CustomListExecuteReturnContext();
}
{% endhighlight %}

### Die Funktion verwenden

Um diese Funktion in einem Skript zu verwenden, brauchen wir LUA, denn Building Blocks unterstützen (Stand Januar 2026) noch keine Tabellenparameter. Der LUA-Code ist aber recht einfach.

Für unser Demo-Skript legen wir ein Tabellenliteral namens `MyTab` an. Dann rufen wir unsere Funktion `PrintMyTableToLog` auf und übergeben `MyTab` als Argument.

![Peakboard-LUA-Skript baut die Tabelle MyTab mit zwei Einträgen aus MessageType und Message und übergibt sie der Funktion](/assets/2026-01-14/lua-table-parameter-function.png)

Anschließend binden wir das Skript an das Tapped-Event eines Buttons. Tippen wir dann auf den Button, schreibt das Skript unsere Tabelle `MyTab` ins Log:

![Peakboard-Test-Cockpit der Extension: Der Button Send a table to extension loggt Perfectly Processed und Memory Low](/assets/2026-01-14/peakboard-test-cockpit-logging.png)

## Eine Funktion anlegen, die ein Objekt zurückgibt

Jetzt legen wir eine Funktion an, die ein Objekt zurückgibt. Sie heißt `GetACat` und liefert ein Katzenobjekt. Die Funktion nimmt keine Parameter entgegen, und das zurückgegebene Katzenobjekt ist immer dasselbe (um es einfach zu halten).

### Die Funktion deklarieren

In der Funktionsdeklaration setzen wir den Rückgabetyp auf `CustomListFunctionParameterTypes.Object`:

{% highlight csharp %}
new CustomListFunctionDefinition
{
    Name = "GetACat",
    ReturnParameters = new CustomListFunctionReturnParameterDefinitionCollection
    {
        new CustomListFunctionReturnParameterDefinition
        {
            Name = "Result",
            Type = CustomListFunctionParameterTypes.Object,
            Description = "A cat object is returned"
        }
    }
}
{% endhighlight %}

Hinweis: Soll stattdessen eine Tabelle zurückgegeben werden, kommt `CustomListObjectElementCollection` zum Einsatz, wie in unserer Funktion `PrintMyTableToLog`.

### Die Funktion definieren

In der Funktionsdefinition erzeugen wir eine Instanz von `CustomListObjectElement` und setzen die Felder `Name` und `Age`:

{% highlight csharp %}
else if (context.FunctionName.Equals("GetACat", StringComparison.InvariantCultureIgnoreCase))
{
    var item = new CustomListObjectElement();
    item.Add("Name", "Tom");
    item.Add("Age", 7);

    var returncontext = new CustomListExecuteReturnContext();
    returncontext.Add(item);

    return returncontext;
}
{% endhighlight %}

### Die Funktion verwenden

Auch diese Funktion verwenden wir in einem Skript wieder über LUA. Unser Demo-Skript macht Folgendes:

1. Es ruft die Funktion `GetACat` auf und speichert den Rückgabewert in `MyCat` (einer generischen LUA-Objektvariablen).
1. Es zeigt die Felder Name und Alter von `MyCat` auf dem Bildschirm an.

![Peakboard-LUA-Skript ruft data.MyCats.GetACat auf und schreibt die Felder Name und Age des Rückgabeobjekts in txtOutput](/assets/2026-01-14/lua-handle-complex-return.png)

So sieht das Skript in Aktion aus:

![Peakboard-Test-Cockpit nach Klick auf Get multiple returns from extension mit dem Ergebnistext Cat Name: Tom, Age: 7](/assets/2026-01-14/peakboard-test-cockpit-return.png)

## Fazit

Eigene Datenquellenfunktionen sind leicht zu verstehen und umzusetzen, sobald die Grundprinzipien dahinter klar sind. Es lassen sich sogar Funktionen mit komplexen Parametern und Rückgabetypen wie Objekten und Tabellen bauen.

Wer sehen möchte, wie der gesamte Code zusammenspielt, findet ihn [auf unserem GitHub](https://github.com/HowToDismantle/howtodismantle.github.io/tree/main/assets/2026-01-14/MeowExtension).
