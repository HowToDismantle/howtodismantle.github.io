---
title: "Parameter und Nutzereingaben in eigenen Peakboard-Extensions"
description: "Teil 2 zu eigenen Peakboard-Extensions: Wir ergänzen eine Datenquelle um Text-, Auswahl-, maskierte und mehrzeilige Parameter und prüfen die Eingaben."
date: 2025-12-05 00:00:00 +0000
en_url: /development/extensions/parameters/
tags: dev
image: /assets/2025-12-05/title.png
image_header: /assets/2025-12-05/title.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um Entwicklung
    url: /de/entwicklung/
  - name: Extension-Vorlage für Visual Studio (Englisch)
    url: https://marketplace.visualstudio.com/items?itemName=Peakboard.PBEKTEMP
downloads:
  - name: Source code for this article
    url: https://github.com/HowToDismantle/howtodismantle.github.io/tree/main/assets/2025-12-05/MeowExtension
redirect_from:
  - /de/Plug-in-Baby-Der-ultimative-Leitfaden-fuer-eigene-Peakboard-Extensions-Parameter-und-Benutzereingaben.html
permalink: /de/entwicklung/extensions/parameter/
---
Parameter machen eine eigene Peakboard-Datenquelle konfigurierbar: Der Anwender füllt sie im Designer aus, und die Extension liest und prüft die Werte. In diesem zweiten Teil unserer Serie ergänzen wir einen Textparameter, lesen und prüfen seinen Wert und fügen weitere Parameter hinzu: ohne Text, mit Auswahlwerten, maskiert und mehrzeilig. Das Setup der Extension selbst zeigt [Teil 1](/de/entwicklung/extensions/grundlagen/).

Dieser Artikel ist der zweite Teil unserer Serie über eigene Peakboard-Extensions:

* [Teil I - Die Grundlagen](/de/entwicklung/extensions/grundlagen/)
* [Teil II - Parameter und Benutzereingaben](/de/entwicklung/extensions/parameter/)
* [Teil III - Eigene Funktionen](/de/entwicklung/extensions/funktionen/)
* [Teil IV - Ereignisgesteuerte Datenquellen](/de/entwicklung/extensions/ereignisgesteuerte-datenquellen/)

Im [ersten Teil dieser Serie](/de/entwicklung/extensions/grundlagen/) haben wir gezeigt, wie eine einfache Peakboard-Extension namens `MeowExtension` entsteht. Dazu haben wir zwei Klassen in .NET angelegt:
* Eine, die die Metadaten der Extension festlegt.
* Eine, die die Datenquelle *Cat List* definiert.

Im heutigen Artikel gehen wir einen Schritt weiter: Wir ergänzen unsere Cat-List-Datenquelle um einige Konfigurationsoptionen. Das sind die Optionen, die der Benutzer sieht, wenn er eine neue Cat-List-Datenquelle hinzufügt. (Genau so, wie die JSON-Datenquelle Konfigurationsoptionen für die Quell-URL, die Authentifizierungsart, den Pfad usw. hat.)

Voraussetzung ist der [erste Teil dieser Serie](/de/entwicklung/extensions/grundlagen/), ohne ihn ergibt dieser Artikel wenig Sinn. Der [fertige Code zu diesem Artikel](https://github.com/HowToDismantle/howtodismantle.github.io/tree/main/assets/2025-12-05/MeowExtension) steht ebenfalls zur Verfügung.

## Einen Textparameter hinzufügen

Zunächst fügen wir unserer Cat-List-Datenquelle einen einfachen Textparameter für den Namen der Katze hinzu. Dazu müssen wir unsere Klasse `CustomCatList` anpassen:
1. `PropertyInputPossible` auf `true` setzen, um anzuzeigen, dass unsere Datenquelle Parameter hat, die der Benutzer setzen kann.
1. Eine neue `CustomListPropertyDefinition` anlegen, die unseren Textparameter definiert.
1. Das `CustomListPropertyDefinition`-Objekt zur Collection `PropertyInputDefaults` hinzufügen. Damit wird die Eigenschaft bei der Datenquelle registriert.

{% highlight csharp %}
protected override CustomListDefinition GetDefinitionOverride()
{
    return new CustomListDefinition
    {
        ID = "CatCustomList",
        Name = "Cat List",
        Description = "A custom list for cats with breed and age information",
        PropertyInputPossible = true,
        PropertyInputDefaults =
        {
            new CustomListPropertyDefinition { Name = "CatsName", Value = ""}
        }
    };
}
{% endhighlight %}

So sieht unser Parameter im Peakboard Designer aus:

![Peakboard-Datenquelle MyBigCats einer eigenen Liste mit Dialog Edit property für den Textparameter CatsName mit Wert BigGirl](/assets/2025-12-05/peakboard-text-parameter-configuration.png)

## Den Parameterwert auslesen

Ein Parameter allein ist natürlich noch nicht besonders nützlich. Wir wollen seinen Wert auch verwenden (entweder den Wert, den der Benutzer eingegeben hat, oder den Standardwert).

Um den Wert eines Parameters zu erhalten, überschreiben wir die Funktion `GetItemsOverride`. Diese Funktion stellt ein `data`-Objekt bereit, das eine Collection `Properties` enthält. In dieser Collection stehen alle Parameterwerte. Den Wert unseres Parameters `CatsName` holen wir also so:

{% highlight csharp %}
protected override CustomListObjectElementCollection GetItemsOverride(CustomListData data)
{
    this.Log.Info("Generating cat list items for " + data.Properties["CatsName"]);

    // ....
}
{% endhighlight %}

Den Wert des Parameters `CatsName` geben wir über das `Log`-Objekt aus. `Log` funktioniert wie erwartet und unterstützt alle üblichen Log-Level, etwa `Info`, `Verbose`, `Error`, `Critical` usw.

## Den Parameterwert validieren

Das Extension Kit bietet einen standardisierten Weg, Parameterwerte zu validieren. Gibt der Benutzer einen ungültigen Wert ein, weist ihn der Peakboard Designer darauf hin und verhindert das Speichern der Datenquelle - so lange, bis der Parameterwert korrigiert ist.

Zur Validierung eines Parameterwerts überschreiben wir die Funktion `CheckDataOverride`. Wir prüfen den Wert des Parameters und werfen bei einem Problem eine Exception. Die Meldung der Exception wird dem Benutzer angezeigt, damit er weiß, was an seinem eingegebenen Wert nicht stimmt.

Für unseren Parameter `CatsName` stellen wir sicher, dass der Wert nicht leer ist:
{% highlight csharp %}
protected override void CheckDataOverride(CustomListData data)
{
    if (string.IsNullOrWhiteSpace(data.Properties["CatsName"]))
    {
        throw new InvalidDataException("Please provide a good name");
    }
    base.CheckDataOverride(data);
}
{% endhighlight %}

## Parameter anderer Typen hinzufügen

Was aber, wenn wir einen Parameter wollen, der kein Text ist, zum Beispiel einen booleschen oder einen numerischen Parameter? Dann ist der Ablauf weitgehend derselbe - wir müssen lediglich das Feld `TypeDefinition` unseres `CustomListPropertyDefinition`-Objekts setzen.

Wir legen zwei neue Parameter an:
* `IsItARealCat`, ein boolescher Wert.
* `Age`, eine Zahl.

{% highlight csharp %}
new CustomListPropertyDefinition { Name = "IsItARealCat", Value = "True", TypeDefinition = TypeDefinition.Boolean },
new CustomListPropertyDefinition { Name = "Age", Value = "4", TypeDefinition = TypeDefinition.Number },
{% endhighlight %}

Wie zuvor müssen wir auch die neuen Parameter zur Collection `PropertyInputDefaults` hinzufügen. So sehen unsere neuen Parameter aus. Der Peakboard Designer behandelt ihre Datentypen korrekt.

![Eigenschaften einer Peakboard-Extension-Datenquelle mit Checkbox für den booleschen Wert IsItARealCat und der Zahl Age](/assets/2025-12-05/peakboard-boolean-number-parameter-settings.png)

## Einen Parameter mit Auswahlwerten hinzufügen

Angenommen, wir haben einen Parameter, bei dem der Benutzer keine beliebigen Werte eingeben soll. Stattdessen soll er aus einer festgelegten Auswahl von Werten wählen. Dafür setzen wir das Attribut `selectableValues` unserer `TypeDefinition` auf die Werte, die zur Auswahl stehen sollen.

In diesem Beispiel definieren wir einen numerischen Parameter und geben ihm einige mögliche Werte:
{% highlight csharp %}
new CustomListPropertyDefinition { Name = "MaximumOfSomething", Value = "5", 
      TypeDefinition = TypeDefinition.Number.With(selectableValues: [ 2, 3, 5, 10, 20, 50, 100]) },
{% endhighlight %}

Und so sieht das im Peakboard Designer aus. Der Benutzer bekommt eine Dropdown-Liste, aus der er den gewünschten Wert auswählt:
![Peakboard-Dialog Edit property für MaximumOfSomething mit Dropdown der Auswahlwerte von 2 bis 100, aktuell ist 5 ausgewählt](/assets/2025-12-05/peakboard-selectable-values-dropdown.png)

## Einen maskierten Parameter hinzufügen

Bei Passwörtern, Verbindungszeichenfolgen und anderen potenziell sensiblen Daten soll der eingegebene Text maskiert werden. Dazu setzen wir das `TypeDefinition`-Attribut `masked` auf `true`:

{% highlight csharp %}
new CustomListPropertyDefinition { Name = "MySecretCode", Value = "18899", TypeDefinition = TypeDefinition.String.With(masked: true) },
{% endhighlight %}

So sieht der maskierte Parameter aus:

![Peakboard-Designer-Eigenschaften der Extension mit MySecretCode, als Sternchen maskiert in Liste und Dialog Edit property](/assets/2025-12-05/peakboard-masked-parameter-input.png)

## Einen mehrzeiligen Textparameter hinzufügen

Zum Schluss legen wir einen mehrzeiligen Textparameter an. Solche Parameter werden typischerweise für lange, codeartige Texte verwendet, zum Beispiel SQL-Anweisungen oder JSON- bzw. XML-Fragmente.

Mehrzeiliger Text ist kein eigener Datentyp. Ein mehrzeiliger Textparameter ist vielmehr eine Variante eines Textparameters. Um einen Textparameter mehrzeilig zu machen, setzen wir das `TypeDefinition`-Attribut `multiLine` auf `true`:

{% highlight csharp %}
new CustomListPropertyDefinition { Name = "MultilineDescription", 
      Value = "Please provide\nsome\nbeautiful SQL", TypeDefinition = TypeDefinition.String.With(multiLine: true) }
{% endhighlight %}

So sieht das im Peakboard Designer aus:

![Peakboard Designer mit Dialog Edit property für MultilineDescription mit dreizeiligem Wert in der Datenquelle MyBigCats](/assets/2025-12-05/peakboard-multiline-parameter.png)

## Ergebnis

Die Parameter einer Datenquelle sauber zu definieren, ist entscheidend für eine gute Benutzererfahrung. Die gewählten Datentypen und die Validierung der Parameter haben großen Einfluss darauf, wie angenehm sich mit der Datenquelle (und mit der Extension insgesamt) arbeiten lässt.

Im nächsten Teil dieser Serie zeigen wir, wie sich Funktionen bauen lassen, die sowohl in LUA-Skripten als auch in Building Blocks nutzbar sind: [Teil III - Eigene Funktionen](/de/entwicklung/extensions/funktionen/).
