---
layout: post
title: "MS Graph API - Use reports to show company email usage statistics"
seo_title: "Email usage statistics with the MS Graph API in Peakboard"
description: "Graph API usage reports show how a Microsoft 365 tenant uses Outlook. We read the email activity counts of the last 30 days and show them in a Peakboard chart."
date: 2023-07-02 12:00:00 +0200
tags: msgraph
image: /assets/2023-07-02/title.png
redirect_from:
  - /MS-Graph-API-Use-Report-to-show-companys-email-usage-statistics.html
permalink: /microsoft-365/graph-api/email-usage-reports/
---
The Microsoft Graph API offers usage reports that give administrators insight into their Microsoft 365 tenant, for example `getEmailActivityCounts`, which returns the number of emails sent, received and read per day for the whole organization. In this article, we call this report for the last 30 days from Peakboard, prepare the data and show it in a chart.

Graph API offers a ton of monitoring reports that give system admins insights into their Office 365 tenant. Please find the official documentation [here](https://learn.microsoft.com/en-us/graph/api/resources/report?view=graph-rest-1.0). In today's article, we will take a look at a report that lists the aggregated Outlook activity per day, for an entire organisation. [Here](https://learn.microsoft.com/en-us/graph/api/reportroot-getemailactivityusercounts?view=graph-rest-1.0)'s the relevant documentation.

Please make sure to read through the basics of using MS Graph API in Peakboard: [MS Graph API - Understand the basis and get started]({% post_url 2023-06-09-MS-Graph-API-Understand-the-basis-and-get-started %})

## Configuring the data source

The correct URL for the report is:

{% highlight url %}
https://graph.microsoft.com/beta/reports/microsoft.graph.getEmailActivityCounts(period='D30')
{% endhighlight %}

We provide an additional parameter, `period='D30'`, to indicate that we only want the data from the last 30 days. For the data source, we use a _App-only_ Graph extension list that doesn't require any user delegation. Depending on how you configured your AD-registered app, please make sure to have granted the permission for `Reports.Read.All` there.

![Peakboard MS Graph App-Only list with a Custom Call to the getEmailActivityCounts report and a preview of Send, Receive, Read](/assets/2023-07-02/010.png)

## Getting the data ready

All the data comes as string data types, so it's hard to to use it in a chart later. We need to add a data flow below the data source, to adjust the columns for later use.

![Peakboard Designer explorer with the EmailUsageReport custom list and the AdjustEmailUsage dataflow below it](/assets/2023-07-02/020.png)

We convert the two columns `Send` and `Receive` into numbers.

![Peakboard dataflow AdjustEmailUsage with a Change column data type step converting the Send and Receive columns to Number](/assets/2023-07-02/030.png)

And we remove all the useless columns, except for the data and the two numbers we're interested in. That's it.

![Peakboard dataflow after several Remove columns steps, leaving only Send, Receive and Report_Date in the preview table](/assets/2023-07-02/040.png)

## Building the chart

A line and area chart is a good choice to display the data. In this case, we use two series. One for the received emails, and one for the sent emails. The x-axis is always the date. The configuration is straightforward, as we already prepared the data very well.

![Peakboard Edit chart series dialog with area and line series, source AdjustEmailUsage, X axis Report_Date and Y axis Send](/assets/2023-07-02/050.png)

Let's go ahead and have a look at the final result:

![Peakboard dashboard titled Email Usage with a cyan area for sent and a yellow line for received emails over 30 days](/assets/2023-07-02/title.png)

* Download [GraphEmailUsageReport.pbmx](/assets/2023-07-02/GraphEmailUsageReport.pbmx)
