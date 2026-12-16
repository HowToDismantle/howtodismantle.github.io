---
layout: post
title: "The Great Data Tango - Mastering PowerBI and Peakboard Integration with Filters"
seo_title: "Filtering Power BI reports dynamically in Peakboard"
description: "Power BI reports in Peakboard can be filtered at runtime. We build the JSON filters of the Power BI control and change them dynamically from Peakboard scripts."
date: 2024-09-07 12:00:00 +0200
tags: office365 
image: /assets/2024-09-07/title.png
read_more_links:
  - name: Best Practice - Use Power BI for integrating maps
    url: /microsoft-365/power-bi/maps/
  - name: Power BI Filter API
    url: https://learn.microsoft.com/de-de/power-bi/developer/visuals/filter-api
  - name: Good filter examples on github (in the readme.md)
    url: https://github.com/Microsoft/powerbi-models
downloads:
  - name: PowerBISalesReport.pbmx
    url: /assets/2024-09-07/PowerBISalesReport.pbmx
  - name: SalesReport.pbix
    url: /assets/2024-09-07/SalesReport.pbix
redirect_from:
  - /The-Great-Data-Tango-Mastering-PowerBI-and-Peakboard-Integration-with-Filter.html
permalink: /microsoft-365/power-bi/filters/
---
A Power BI report embedded with the Peakboard Power BI control can be filtered through a JSON array of filters, and since Q3 2024 these filters can be set dynamically at runtime. In this article, we embed a sample sales report, explain the structure of the filter JSON and change the filters from a Peakboard application. More articles are in our [Power BI](/microsoft-365/power-bi/) folder.

A long time ago, we discussed how to use [Power BI maps in Peakboard applications](/microsoft-365/power-bi/maps/). In this article, we will discuss another aspect of Power BI integration: Filters. 

Peakboard users have been able to set dynamic filters since Q3 2024.

## Requirements and prerequisites

The Power BI sheet we're using is just a demo board based on sales transactions, with charts and tables, along with some filters. You can download the [Power BI sheet](/assets/2024-09-07/SalesReport.pbix) to follow along.

To integrate this PBI report into Peakboard, follow these steps:
1. Upload the report to the Microsoft Fabric Portal.
2. Follow the steps described in the [Power BI help](https://help.peakboard.com/controls/Extended/en-power-bi.html):
    1. Obtain the application ID, tenant ID, and user credentials.
    2. Use the IDs and credentials to access the hosted Power BI report from within Peakboard Designer.
3. Choose the workspace and report.

![Peakboard Power BI control settings with shared workspace DismantleWorkspace and report SalesReport beside the report](/assets/2024-09-07/010.png)

Under the **Report settings** tab, we can apply filters to the report. The filters are built as JSON strings.

![Peakboard Power BI control Report settings tab with a JSON filter on financials, Country In Canada and India](/assets/2024-09-07/020.png)

## Filters

The filters are actually an array of filters wrapped in brackets. Here is the basic form of JSON that can be used in the filter property of the PBI control: 

{% highlight json %}
[
      Filter 1 ...
    ,
      Filter 2 ...
]
{% endhighlight %}

There are two types of filters:
* **Basic filter**, which selects distinct values.
* **Complex filter**, which has multiple conditions.

The following is an example of a basic filter with two distinct values, "Canada" and "India." The target describes the table and column within the data PBI model.

{% highlight json %}
{
    "target": {
        "table": "financials",
        "column": "Country"
    },
    "operator": "In",
    "values": ["Canada", "India"]
}
{% endhighlight %}

The complex filters are a bit more complicated, because we can provide multiple conditions connected with a logical operator:

{% highlight json %}
{
    "target": {
        "table": "financials",
        "column": "Units Sold"
    },
    "logicalOperator": "And",
    "conditions": [
        {
            "operator": "GreaterThan",
            "value": "150"
        },
        {
            "operator": "LessThan",
            "value": "201"
        }
    ]
}
{% endhighlight %}

Here's one last example that shows how to use date fields in a complex filter:

{% highlight json %}
{
  "target": {
    "table": "Time",
    "column": "Date"
  },
  "logicalOperator": "And",
  "conditions": [
    {
      "operator": "GreaterThan",
      "value": "2014-06-01T07:00:00.000Z"
    }
  ]
}
{% endhighlight %}

The way basic and complex filters are created and combined with each other is similar to how a human PBI dashboard user would apply filters. If we keep that in mind, it's easy to find the right JSON to apply to our own PBI report.

## Make filters dynamic

In most cases, we need a dynamic filter rather than a fixed JSON string. In the Peakboard Power BI control filter property, you can use dynamic placeholders. You can download the [attached PBMX](/assets/2024-09-07/PowerBISalesReport.pbmx) to learn more about the following examples.

In the first example, we make the country dynamic:

{% highlight json %}
[
{ "target": { "table": "financials", "column": "Country" },
"operator": "In", "values": ["#[CountryFilter]#"]}
]
{% endhighlight %}

![Peakboard Power BI filter JSON using the CountryFilter variable placeholder as value for the Country column of financials](/assets/2024-09-07/030.png)

To set and activate the filter during runtime, we set the content of the variable and then call `UpdateFilters` to refresh the control:

![Peakboard Building Blocks and Lua setting CountryFilter to Canada and calling UpdateFilters on the Power BI control MyPBI](/assets/2024-09-07/040.png)

If things get more sophisticated than just exchanging single values, we can make the whole JSON string dynamic:

![Peakboard Power BI control Report settings where the whole filter field contains only the ComplexFilter variable placeholder](/assets/2024-09-07/050.png)

And then we build the whole JSON string with Building Blocks or LUA:

![Peakboard script for the 2013 and 2014 button setting ComplexFilter to a JSON Year filter with Or, then UpdateFilters](/assets/2024-09-07/060.png)

## Conclusion

Setting dynamic filters through JSON strings is a perfect way to fully integrate Power BI dashboards into Peakboard applications dynamically. Building the right dynamic JSON string may be a challenge, especially because the Power BI filter engine won't give you any hints if the JSON is incorrect or not understood by the engine.  

![Peakboard app with the embedded Power BI My Sales Report and Canada, France, Germany and Complex Filter buttons](/assets/2024-09-07/result.gif)

