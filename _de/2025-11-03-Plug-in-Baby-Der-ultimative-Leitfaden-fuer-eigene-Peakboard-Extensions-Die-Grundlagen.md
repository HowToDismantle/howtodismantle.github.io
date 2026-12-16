---
title: "Grundlagen für eigene Peakboard-Extensions"
description: "Teil 1 zu eigenen Peakboard-Extensions in .NET: Wir richten das Projekt ein, schreiben Extension- und List-Klasse, packen die Extension und nutzen sie."
date: 2025-11-03 02:00:00 +0000
en_url: /development/extensions/basics/
tags: dev
image: /assets/2025-11-03/title.png
image_header: /assets/2025-11-03/title.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um Entwicklung
    url: /de/entwicklung/
  - name: Peakboard Extension Kit (Englisch)
    url: https://www.nuget.org/packages/Peakboard.ExtensionKit/
  - name: Extension-Vorlage für Visual Studio (Englisch)
    url: https://marketplace.visualstudio.com/items?itemName=Peakboard.PBEKTEMP
downloads:
  - name: Source code for this article
    url: https://github.com/HowToDismantle/howtodismantle.github.io/tree/main/assets/2025-12-05/MeowExtension
redirect_from:
  - /de/Plug-in-Baby-Der-ultimative-Leitfaden-fuer-eigene-Peakboard-Extensions-Die-Grundlagen.html
permalink: /de/entwicklung/extensions/grundlagen/
---
Eine Peakboard-Extension ist eine .NET-DLL, die den Designer um eigene Datenquellen ergänzt, für Fälle, die die eingebauten und generischen Datenquellen wie ODBC oder JSON nicht abdecken. In diesem ersten Teil unserer Serie richten wir das Projekt ein, schreiben die Extension-Klasse und eine List-Klasse für eine Datenquelle, packen die Extension und nutzen sie im Designer. Alle vier Teile liegen in unserem Ordner [Extensions](/de/entwicklung/extensions/).

Peakboard bringt eine große Zahl eingebauter Datenquellen für nahezu jede Art moderner IT-Schnittstelle mit. Selbst bei sehr exotischen Anforderungen lassen sich viele Anbindungsfragen mit generischen Datenquellen lösen, etwa mit ODBC für Datenbanken oder mit JSON für die unterschiedlichsten REST-Services. All diese Optionen haben wir in diesem Blog schon mehrfach behandelt, die entsprechenden Artikel lassen sich also jederzeit zur Auffrischung nachlesen.

Neben diesen generischen Optionen bietet Peakboard auch ein sehr einfach zu nutzendes Plug-in-Konzept. Wir können in unserer bevorzugten .NET-IDE mit nur wenigen Zeilen Code eine DLL bauen und sie einfach in unsere Peakboard-Anwendung einstecken, um sie fast wie eine normale Datenquelle zu verwenden. Dieses Konzept heißt Peakboard-Extensions, und es öffnet die Tür für maßgeschneiderte Integrationen. In unserer aktuellen Serie sehen wir uns an, wie solche Extensions gebaut werden, von einer minimalen Version bis zu ausgefeilteren Varianten mit komplexen Parametern und ereignisgesteuerten Datenquellen. Das sind die Teile:

* [Teil I - Die Grundlagen](/de/entwicklung/extensions/grundlagen/)
* [Teil II - Parameter und Benutzereingaben](/de/entwicklung/extensions/parameter/)
* [Teil III - Eigene Funktionen](/de/entwicklung/extensions/funktionen/)
* [Teil IV - Ereignisgesteuerte Datenquellen](/de/entwicklung/extensions/ereignisgesteuerte-datenquellen/)

Das Extension-Projekt benötigt ein NuGet-Paket namens `Peakboard.ExtensionKit`, das [hier](https://www.nuget.org/packages/Peakboard.ExtensionKit/) zu finden ist.

Das Projekt, das wir in diesem Artikel bauen, steht [hier](https://github.com/HowToDismantle/howtodismantle.github.io/tree/main/assets/2025-12-05/MeowExtension) zum Download bereit, sodass sich jeder Schritt mit genau demselben Setup nachvollziehen lässt.

## Das Projekt aufsetzen

Für unsere erste Extension brauchen wir ein .NET-Projekt mit dem Ausgabetyp `Library` und dem Target Framework `.NET 8`. In der ersten Ausbaustufe benötigen wir zwei Klassen, die wir später hinzufügen. Zusätzlich zu diesen beiden Klassen brauchen wir eine Datei namens `extension.xml`, die in den Ausgabeordner kopiert wird. Hier ein Beispiel für die `extension.xml`. Sie wird später an den Peakboard Designer ausgeliefert und gibt dem Designer dort die Möglichkeit, einige Metadaten über die Extension auszulesen.

{% highlight xml %}
<?xml version="1.0" encoding="utf-8" ?>
<ExtensionCatalog xmlns="http://schemas.peakboard.com/pbmx/2020/extensions">
  <Extensions>
    <Extension ID="MeowExtension"
               Path="Meow.dll"
               Version="1.2"
               Class="MeowExtension.MeowExtension" />
  </Extensions>
</ExtensionCatalog>
{% endhighlight %}

Neben der XML-Datei brauchen wir ein kleines Icon, am besten als PNG, das dem Projekt als eingebettete Ressource hinzugefügt wird. Insgesamt sieht die Projektdatei unseres Beispielprojekts damit so aus:

{% highlight xml %}
<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <OutputType>Library</OutputType>
    <TargetFramework>net8.0</TargetFramework>
    <GenerateAssemblyInfo>false</GenerateAssemblyInfo>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>enable</Nullable>
  </PropertyGroup>

  <ItemGroup>
    <PackageReference Include="Peakboard.ExtensionKit" Version="4.0.1" />
  </ItemGroup>

  <ItemGroup>
    <None Include="extension.xml">
      <CopyToOutputDirectory>PreserveNewest</CopyToOutputDirectory>
    </None>
    <EmbeddedResource Include="MeowExtension.png" />
  </ItemGroup>

</Project>
{% endhighlight %}

## Die Extension-Klasse anlegen

Die Extension selbst wird durch eine Extension-Klasse repräsentiert, die von der Basisklasse `ExtensionHost` abgeleitet ist. Die Methode `GetDefinitionOverride()` wird überschrieben, um weitere Metadaten zur Extension bereitzustellen, etwa eine eindeutige ID, die Version und eine Beschreibung. Wichtig ist, dass diese Werte mit denen übereinstimmen, die wir in der `extension.xml` verwendet haben, damit Designer und Runtime das Paket immer einheitlich interpretieren.

Die zweite zu überschreibende Funktion ist `GetCustomListsOverride()`. Sie liefert eine Collection der Listen zurück, die die Extension bereitstellt. Angenommen, wir bauen eine Extension für den Zugriff auf ein ERP-System: Dann können wir verschiedene Listen anbieten, etwa eine für Produkte, eine für Kunden und eine für Aufträge, alle in derselben Extension. In unserem Beispiel genügt eine Liste, wir fügen der Collection also nur eine einzige Instanz hinzu, damit es übersichtlich bleibt, solange wir die Grundlagen lernen.

{% highlight csharp %}
public class MeowExtension : ExtensionBase
{
    public MeowExtension(IExtensionHost host) : base(host) { }
    
    protected override ExtensionDefinition GetDefinitionOverride()
    {
        return new ExtensionDefinition
        {
            ID = "MeowExtension",
            Name = "Meow Extension",
            Description = "A Peakboard extension for cats",
            Version = "1.2",
            Author = "Meow Development Team",
            Company = "Meow Inc.",
            Copyright = "Copyright © Meow Inc.",
        };
    }

    protected override CustomListCollection GetCustomListsOverride()
    {
        return new CustomListCollection
        {
            new CatCustomList(),
        };
    }
}
{% endhighlight %}

## Die Listen-Klasse anlegen

In der Extension-Klasse haben wir bereits die Klasse verwendet, die die eigentliche Liste repräsentiert. Jede Liste innerhalb unserer Extension ist von der Basisklasse `CustomListBase` abgeleitet. Die überschriebene Funktion `GetDefinitionOverride` liefert einige Metadaten zu genau dieser Liste, damit das Hostsystem sie korrekt behandeln und dem Endbenutzer eine gute Oberfläche bieten kann, auch wenn die Extension später komplexer wird.

{% highlight csharp %}
[CustomListIcon("Meow.MeowExtension.png")]
public class CatCustomList : CustomListBase
{
    protected override CustomListDefinition GetDefinitionOverride()
    {
        return new CustomListDefinition
        {
            ID = "CatCustomList",
            Name = "Cat List",
            Description = "A custom list for cats with breed and age information",
        };
    }

    // [......]

}
{% endhighlight %}

Die zweite Funktion, die wir überschreiben müssen, ist `GetColumnsOverride`. Das Hostsystem ruft sie jedes Mal auf, wenn es die tatsächlichen Spalten zur Darstellung der Daten braucht. In unserem Beispiel sind die Spalten fest, wir erzeugen also einfach eine Collection von Spalten und geben sie an den Aufrufer zurück. Je nach Anwendungsfall können Spalten auch dynamisch zurückgegeben werden, abhängig von bestimmten Parametern, die der Benutzer angibt. Parameter besprechen wir im zweiten Teil der Serie. Neben dem Namen ist der Datentyp das Einzige, was eine Spalte ausmacht: Number, String oder Boolean.

{% highlight csharp %}
protected override CustomListColumnCollection GetColumnsOverride(CustomListData data)
{
    var columns = new CustomListColumnCollection();
    columns.Add(new CustomListColumn("ID", CustomListColumnTypes.Number));
    columns.Add(new CustomListColumn("Name", CustomListColumnTypes.String));
    columns.Add(new CustomListColumn("Breed", CustomListColumnTypes.String));
    columns.Add(new CustomListColumn("Age", CustomListColumnTypes.Number));
    columns.Add(new CustomListColumn("ImageUrl", CustomListColumnTypes.String));
    return columns;
}
{% endhighlight %}

Die letzte Funktion, die wir überschreiben müssen, ist `GetItemsOverride(CustomListData data)`. Sie liefert die eigentlichen Daten an den Aufrufer. Diese tabellenartigen Daten werden durch eine Collection von Objekten namens `CustomListObjectElementCollection` repräsentiert. Sie enthält die Zeilen der Tabelle als Instanzen der Klasse `CustomListObjectElement`, die wiederum eine Collection von Schlüssel-Wert-Paaren enthalten, die die Tabellenzellen darstellen.

{% highlight csharp %}
protected override CustomListObjectElementCollection GetItemsOverride(CustomListData data)
{
    var items = new CustomListObjectElementCollection();
    
    // Add cat data directly to items
    var item1 = new CustomListObjectElement();
    item1.Add("ID", 1);
    item1.Add("Name", "Fluffy1");
    item1.Add("Breed", "Persian");
    item1.Add("Age", 3);
    item1.Add("ImageUrl", "https://example.com/cat1.jpg");
    items.Add(item1);
    
    var item2 = new CustomListObjectElement();
    item2.Add("ID", 2);
    item2.Add("Name", "Whiskers");
    item2.Add("Breed", "Maine Coon");
    item2.Add("Age", 5);
    item2.Add("ImageUrl", "https://example.com/cat2.jpg");
    items.Add(item2);
    
    return items;
}
{% endhighlight %}

## Die Extension verpacken

Die kompilierten Binärdateien müssen alle in eine einzige ZIP-Datei gepackt werden. In unserem Beispiel ist das nur die DLL, es kann aber weitere Artefakte geben, die mit hineingehören, etwa Debug-Symbole oder andere referenzierte Assemblies, die zum Ausführen der Extension nötig sind. Zusätzlich zu diesen Artefakten legen wir unsere `extension.xml` in die ZIP-Datei, damit der Designer die Metadaten sofort auslesen kann.

Alle Dateien in der ZIP-Datei werden in den Designer übernommen und später auf die Peakboard Box oder BYOD-Instanz verteilt, sobald die Anwendung, die die Extension nutzt, an ihr Ziel deployt wird.

![Windows Explorer zeigt MeowExtension.zip für Peakboard mit extension.xml, Meow.dll und Meow.pdb im Ordner binary](/assets/2025-11-03/peakboard-extension-zip-contents.png)

## Die Extension im Peakboard Designer verwenden

Um die Extension im Peakboard Designer zu installieren, fügen wir sie einfach im Dialog für Datenquellen bzw. Extensions hinzu und verweisen dabei auf das frisch erstellte ZIP-Paket.

![Peakboard Designer mit Dialog Add data source, Kategorie Extensions und hervorgehobenem Button Add custom extension](/assets/2025-11-03/peakboard-designer-install-extension-dialog.png)

Nach einem Neustart des Designers können wir unsere eigene Liste als Datenquelle hinzufügen. Alle verfügbaren Listen der Extension erscheinen im Dropdown, sodass sich die neue Liste sofort und ohne weitere Konfiguration auswählen lässt.

![Peakboard Designer mit Dialog Add data source, installierter Meow Extension 1.2.0 und dem Eintrag Cat List im Add-Menü](/assets/2025-11-03/peakboard-designer-custom-list-selection.png)

Der letzte Screenshot zeigt die Vorschau der Datenquelle auf Basis unserer Beispiel-Extension nach einem Klick auf den Refresh-Button. Bisher bietet die Extension dem Benutzer noch keine Parameter an. Genau darum geht es im [nächsten Artikel der Serie](/de/entwicklung/extensions/parameter/), in dem wir das Fundament um interaktive Optionen erweitern.

![Peakboard Designer mit Datendialog der Custom List MyCats und einer Vorschau von Katzen mit Spalten ID, Name, Breed und Age](/assets/2025-11-03/peakboard-designer-data-preview.png)
