---
layout: post
title: "Infinite Precision - Engineering High-End UI with Parameterized Data Flows and Nested Styled Lists"
seo_title: "Parameterized data flows and nested styled lists explained"
description: "Peakboard 4.2 brings parameterized data flows and nested styled lists. We combine both to build a compact, detailed list UI from one reusable data flow."
date: 2026-03-19 00:00:00 +0000
tags: ui dataflows
image: /assets/2026-03-19/title.png
image_header: /assets/2026-03-19/infinite-precision-header-landscape.png
bg_alternative: true
read_more_links:
  - name: Other crazy UI stuff
    url: /ui-design/
  - name: Learn more about data flows
    url: /category/dataflows
  - name: What's new in version 4.2?
    url: /administration/releases/peakboard-4-2/
downloads:
  - name: ParameterFlows.pbmx
    url: /assets/2026-03-19/ParameterFlows.pbmx
redirect_from:
  - /Infinite-Precision-Engineering-High-End-UI-with-Parameterized-Data-Flows-and-Nested-Styled-Lists.html
permalink: /ui-design/nested-styled-lists/
---
Parameterized data flows and nested styled lists, both introduced in [Peakboard 4.2](/administration/releases/peakboard-4-2/), work well together: one data flow takes a parameter instead of being copied for each variant, and each entry of a styled list holds its own inner styled list. In this article, we prepare the data and build a compact list UI that shows details per entry. More articles are in our [UI design](/ui-design/) folder.

In this article, we will discuss two features introduced in early 2026 with Peakboard version 4.2: parameterized data flows and nested styled lists. We are covering them in the same article because they are often used together, although it is not always necessary to do so.

For parameterized data flows, the main idea is simple: Give a data flow a parameter that can be set dynamically. This prevents the need to build multiple data flows that differ only in minor aspects. We can reuse the same data flow and make it dynamic by using a parameter.

For nested styled lists, we refer to a traditional styled list where each list entry itself contains a styled list. This enables the creation of effective visualizations for two-dimensional data structures. If that sounds too abstract, here's the sample we will build together: Let's assume we have a simple list of products. Each product has a unique name and belongs to a certain brand. We want to create a visualization where all brands are displayed in a horizontal list, and all product names are listed in a vertical list for each brand. The first dimension is the brand, and the second dimension is the product, as shown in the screenshot.

![Peakboard screen with a horizontal list of brand columns such as Apple, Oppo and Realme, each listing its products vertically](/assets/2026-03-19/two-dimensional-product-brand-visualization.png)

## Preparing the Data

The foundation of our product list is a simple data source that is freely available [here](https://dummyjson.com/products/search?q=phone). For our purposes, there are two important columns: the title for the product name and the brand.

![Peakboard Edit JSON data dialog for MyProducts loading a dummyjson.com product search, preview with id, title and category](/assets/2026-03-19/dummyjson-products-data-source.png)

We will process the data through a data flow that aggregates the data by the `brand` group. The result set will be a list of distinct brand values.

![Peakboard Edit dataflow dialog for Brands with an Aggregate step grouped by the brand column, preview listing distinct brands](/assets/2026-03-19/brands-aggregation-data-flow.png)

For the second data flow, we will use the new feature of parameterized data flows. Through the `Parameters` button, we can define `Brand` as a parameter.

![Peakboard Edit dataflow for ProductsForOneBrand with the Parameters dialog defining a String parameter Brand, default Apple](/assets/2026-03-19/parameterized-data-flow-parameters-setup.png)

We then use this parameter in a filter step to filter the product rows for the given brand.

![Peakboard dataflow Filter step comparing the brand column with the Brand parameter selected from the parameter dropdown](/assets/2026-03-19/brand-filter-parameter-application.png)

## Preparing the UI

The foundation of our two-dimensional data presentation is a styled list. The styled list has a horizontal orientation and is bound to the `Brands` data flow. This gives us one column for each brand.

![Peakboard styled list with one column per brand, properties showing data source Brands and orientation set to Horizontal](/assets/2026-03-19/horizontal-styled-list-configuration.png)

Now comes the key step to add the second dimension. We will place a styled list into the template of the first styled list. The second styled list must be bound to our parameterized data flow `ProductForOneBrand`.

![Peakboard Edit template dialog with a nested vertical styled list bound to the ProductsForOneBrand dataflow under the brand](/assets/2026-03-19/nested-styled-list-template-setup.png)

The input parameter for the parameterized data flow is bound to the brand column of the first dimension.

![Peakboard Edit parameters dialog of the nested styled list binding the Brand parameter to the brand column of the outer list](/assets/2026-03-19/parameter-binding-to-brand-column.png)

## Result and Conclusion

This example demonstrates how to build a two-dimensional data representation dynamically. Before parameterized data flows, it would have been necessary to create separate data flows for each brand. That's not only tedious but also not dynamic, meaning we need to know the existence of each brand in advance. If the brands are completely unknown during design time, parameterized data flows are the only way to achieve this.

![Peakboard screen with a horizontal list of brand columns such as Apple, Oppo and Realme, each listing its products vertically](/assets/2026-03-19/two-dimensional-product-brand-visualization.png)


