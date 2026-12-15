---
title: "Parametrisierte Dataflows und verschachtelte Styled Lists"
description: "Peakboard 4.2 bringt parametrisierte Dataflows und verschachtelte Styled Lists. Wir kombinieren beide zu einer kompakten Liste mit Details aus einem Dataflow."
date: 2026-03-19 00:00:00 +0000
en_url: /ui-design/nested-styled-lists/
tags: ui dataflows
image: /assets/2026-03-19/title.png
image_header: /assets/2026-03-19/infinite-precision-header-landscape.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um UI (Englisch)
    url: /de/ui-design/
  - name: Artikel rund um Dataflows (Englisch)
    url: /category/dataflows
  - name: Das Leben, das Universum und der ganze Low-Code - Peakboard 4.2 ausgepackt
    url: /de/administration/releases/peakboard-4-2/
downloads:
  - name: ParameterFlows.pbmx
    url: /assets/2026-03-19/ParameterFlows.pbmx
redirect_from:
  - /de/Unendliche-Praezision-Hochwertige-UIs-mit-parametrisierten-Dataflows-und-verschachtelten-Styled-Lists.html
permalink: /de/ui-design/verschachtelte-listen/
---
Parametrisierte Dataflows und verschachtelte Styled Lists, beide eingeführt mit [Peakboard 4.2](/de/administration/releases/peakboard-4-2/), ergänzen sich gut: Ein Dataflow erhält einen Parameter, statt für jede Variante kopiert zu werden, und jeder Eintrag einer Styled List enthält eine eigene innere Styled List. In diesem Artikel bereiten wir die Daten vor und bauen eine kompakte Liste, die Details pro Eintrag zeigt. Weitere Artikel liegen in unserem Ordner [UI-Design](/de/ui-design/).

In diesem Artikel geht es um zwei Features, die Anfang 2026 mit Peakboard Version 4.2 eingeführt wurden: parametrisierte Dataflows und verschachtelte Styled Lists. Wir behandeln beide im selben Artikel, weil sie häufig zusammen eingesetzt werden, auch wenn das nicht immer nötig ist.

Bei parametrisierten Dataflows ist die Grundidee einfach: Ein Dataflow bekommt einen Parameter, der sich dynamisch setzen lässt. So müssen wir nicht mehrere Dataflows bauen, die sich nur in Kleinigkeiten unterscheiden. Stattdessen verwenden wir denselben Dataflow wieder und machen ihn über einen Parameter dynamisch.

Mit verschachtelten Styled Lists ist eine klassische Styled List gemeint, bei der jeder Listeneintrag selbst wieder eine Styled List enthält. Damit lassen sich wirkungsvolle Visualisierungen für zweidimensionale Datenstrukturen bauen. Falls das zu abstrakt klingt, hier das Beispiel, das wir gemeinsam bauen: Angenommen, wir haben eine einfache Produktliste. Jedes Produkt hat einen eindeutigen Namen und gehört zu einer bestimmten Marke. Wir wollen eine Visualisierung, in der alle Marken in einer horizontalen Liste stehen und zu jeder Marke alle Produktnamen in einer vertikalen Liste aufgeführt sind. Die erste Dimension ist die Marke, die zweite das Produkt, wie im Screenshot zu sehen.

![Zweidimensionale Visualisierung von Produkten, gruppiert nach Marke, in einer Peakboard-Oberfläche](/assets/2026-03-19/two-dimensional-product-brand-visualization.png)

## Die Daten vorbereiten

Grundlage unserer Produktliste ist eine einfache Datenquelle, die [hier](https://dummyjson.com/products/search?q=phone) frei verfügbar ist. Für unsere Zwecke sind zwei Spalten wichtig: der Titel als Produktname und die Marke.

![DummyJSON-Produktdatenquelle mit den Spalten title und brand](/assets/2026-03-19/dummyjson-products-data-source.png)

Die Daten laufen durch einen Dataflow, der sie nach der Gruppe `brand` aggregiert. Das Ergebnis ist eine Liste der eindeutigen Markenwerte.

![Dataflow, der die Produkte nach Marke aggregiert, um die eindeutigen Marken zu erhalten](/assets/2026-03-19/brands-aggregation-data-flow.png)

Für den zweiten Dataflow nutzen wir das neue Feature der parametrisierten Dataflows. Über den Button `Parameters` definieren wir `Brand` als Parameter.

![Einrichten der Parameter in einem parametrisierten Dataflow zum Filtern nach Marke](/assets/2026-03-19/parameterized-data-flow-parameters-setup.png)

Diesen Parameter verwenden wir dann in einem Filterschritt, um die Produktzeilen auf die übergebene Marke zu filtern.

![Anwenden des Marken-Parameters im Filterschritt, um Produkte nach Marke auszuwählen](/assets/2026-03-19/brand-filter-parameter-application.png)

## Die Oberfläche vorbereiten

Grundlage unserer zweidimensionalen Darstellung ist eine Styled List. Sie ist horizontal ausgerichtet und an den Dataflow `Brands` gebunden. Damit bekommen wir eine Spalte pro Marke.

![Konfiguration der horizontalen Styled List, gebunden an den Marken-Dataflow](/assets/2026-03-19/horizontal-styled-list-configuration.png)

Jetzt kommt der entscheidende Schritt, der die zweite Dimension hinzufügt. Wir platzieren eine Styled List im Template der ersten Styled List. Die zweite Styled List muss an unseren parametrisierten Dataflow `ProductForOneBrand` gebunden sein.

![Einrichten der verschachtelten vertikalen Styled List für die Produkte im Marken-Template](/assets/2026-03-19/nested-styled-list-template-setup.png)

Der Eingabeparameter des parametrisierten Dataflows wird an die Markenspalte der ersten Dimension gebunden.

![Binden des Parameters an die Markenspalte für die dynamische Filterung der Produkte](/assets/2026-03-19/parameter-binding-to-brand-column.png)

## Ergebnis und Fazit

Dieses Beispiel zeigt, wie sich eine zweidimensionale Darstellung von Daten dynamisch aufbauen lässt. Vor den parametrisierten Dataflows hätten wir für jede Marke einen eigenen Dataflow anlegen müssen. Das ist nicht nur mühsam, sondern auch nicht dynamisch, denn wir müssten jede Marke schon vorher kennen. Sind die Marken zur Designzeit völlig unbekannt, führt an parametrisierten Dataflows kein Weg vorbei.

![Zweidimensionale Visualisierung von Produkten, gruppiert nach Marke, in einer Peakboard-Oberfläche](/assets/2026-03-19/two-dimensional-product-brand-visualization.png)
