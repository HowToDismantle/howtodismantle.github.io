---
layout: post
title: "Matomo Reporting API with XML processing in Peakboard"
description: "The Matomo Reporting API returns web analytics data at several levels of aggregation. We create a token and read the reports with the Peakboard XML data source."
date: 2023-08-29 12:00:00 +0200
tags: api basics
image: /assets/2023-08-29/title.png
read_more_links:
  - name: Reporting API Reference
    url: https://developer.matomo.org/api-reference/reporting-api
downloads:
  - name: MatomoBoard.pbmx (API Token is removed)
    url: /assets/2023-08-29/MatomoBoard.pbmx
redirect_from:
  - /Dismantle-Matomo-Reporting-API-with-XML-processing.html
permalink: /data-integration/rest-api/matomo-reporting-api/
---
The Matomo Reporting API gives access to the visitor statistics of a Matomo web analytics installation at several levels of aggregation, authenticated with an API token that a Matomo administrator issues. In this article, we create the token, call the API and process its XML response with the Peakboard XML data source. More APIs are in our [REST API](/data-integration/rest-api/) folder.

Besides Google Analytics, Matomo is the gold standard when it comes to tracking and analyzing visitor behavior on a website. This article provides a short introduction to the Matomo Reporting API. This API provides access to the analytics data through different layers of aggregation.

The best way to access these data is by using the XML data source in Peakboard. So we will covers some basics around this as well.

## Matomo backend

To make the API calls, we will need an API token. You need to be a Matomo administrator in order to issue one.

In the Matomo backend, go to *Administration* -> *Personal* -> *Security*, and scroll down to the bottom of the page. Here, you can issue a new token, by providing a small description. Store the token for later use.

![Matomo Auth tokens page in the Security settings with the Create New Token button used for the Peakboard API connection](/assets/2023-08-29/010.png)

The best way to find your bearings is to to use the API page in the administration backend: *Platform* -> *API*. There are several modules installed, each of which cover different topics in Matomo (e.g. goals, forms, pages).


### Live

We will have a look at a very simple API module to start with. It's called **Live**. It returns the number of visitors and pages in the last `X` minutes. It can be used to get some basic, real-time traffic information about the site.

![Matomo API overview of Module Live with the Live.getCounters method highlighted as the first call for the Peakboard board](/assets/2023-08-29/020.png)

Here's the call for the counters of the last 30 minutes. For authentication, you have to provide the API token you created in the previous step (replace `MyToken` with your token). No further authentication is necessary, which is very convenient. You can play around with the API calls by clicking on the links provided in the API overview page.

{% highlight url %}
https://matomo.mywebsite.com/index.php?module=API&
  method=Live.getCounters&idSite=2&lastMinutes=30&
  format=xml&token_auth=MyToken
{% endhighlight %}

Here's the XML that is returned:

{% highlight xml %}
<result>
	<row>
		<visits>18</visits>
		<actions>40</actions>
		<visitors>16</visitors>
		<visitsConverted>0</visitsConverted>
	</row>
</result>
{% endhighlight %}


### VisitsSummary

Now, we will look at the `VisitsSummary` module and its `getVisits` method. With `getVisits`, you can get classic website reports, like the numbers of daily visitors for the past 60 days. You can then turn that data into a nice line chart later. Here's the call:

{% highlight url %}
https://matomo.mywebsite.com/index.php?module=API&
  method=VisitsSummary.getVisits&idSite=2&period=day&
  date=last60&format=xml&token_auth=MyToken
{% endhighlight %}

Here's the returned XML:

{% highlight xml %}
<results>
	<result date="2023-06-16">16</result>
	<result date="2023-06-17"/>
	<result date="2023-06-18">1</result>
	<result date="2023-06-19">30</result>
	<result date="2023-06-20">32</result>
    </more data>....
</results>
{% endhighlight %}

## Building the data source in Peakboard Designer

In Peakboard Designer, we will process the data with a simple XML data source.

The following screenshot shows the first call. The trick is to find the path that specifies the data you're interested in, within the XML. Just press the value help button for the path. You can explore the XML hierarchy and select the branch and values you're interested in.

![Peakboard XML data source calling Live.getCounters with Select XML element dialog showing path ./result/row and four columns](/assets/2023-08-29/030.png)

Now, we build a table with a single row:

![Peakboard XML data source preview with one row of Matomo counters visits 5, actions 9, visitors 5 and visitsConverted 0](/assets/2023-08-29/040.png)

We do the same for the second call:

![Peakboard XML data source for VisitsSummary.getVisits with path ./results/result, date attribute and result element columns](/assets/2023-08-29/050.png)

However, the nature of the XML is a little bit different, so we get a table back. The important thing here is that we need to change the data type of the visitors from *String* (which is the default) to *Number*. Later, we will use this table directly in a chart, and only numbers can be used for the y-axis.

![Peakboard XML data source preview of daily Matomo visits with the result column data type changed from String to Number](/assets/2023-08-29/060.png)

Preparing the canvas is straightforward. The number of real-time visitors is presented through a simple text field with a title and subtitle (see top-left corner). And the chart is a simple spline chart that is bound directly to the second data source. Feel free to download the PBMX file if you're interested in more details (see bottom of the page).

![Peakboard Designer Edit chart series dialog binding a spline series to DailyVisits with X axis date and Y axis result](/assets/2023-08-29/070.png)

And here's the final result:

![Finished Peakboard Matomo dashboard with visitors of the last 60 minutes and a spline chart of daily visits June to August](/assets/2023-08-29/080.png)
