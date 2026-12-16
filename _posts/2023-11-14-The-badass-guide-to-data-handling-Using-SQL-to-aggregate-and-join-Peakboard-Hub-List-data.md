---
layout: post
title: "The badass guide to data handling - Using SQL to aggregate and join Peakboard Hub List data"
seo_title: "Aggregating and joining Peakboard Hub lists with SQL"
description: "Peakboard Hub lists understand SQL. We count and aggregate list data on the Hub and join two lists, so applications download results instead of raw rows."
date: 2023-11-14 12:00:00 +0200
tags: sqlserver peakboardhub
image: /assets/2023-11-14/title.png
read_more_links:
  - name: SQL Joins
    url: https://www.w3schools.com/sql/sql_join.asp
  - name: Min and Max functions
    url: https://www.w3schools.com/sql/sql_min_max.asp
  - name: Learn the basics of Peakboard Hub Online
    url: /peakboard-hub/peakboard-hub-online/
downloads:
  - name: HUBSQLHacks.pbmx
    url: /assets/2023-11-14/HUBSQLHacks.pbmx
redirect_from:
  - /The-badass-guide-to-data-handling-Using-SQL-to-aggregate-and-join-Peakboard-Hub-List-data.html
permalink: /peakboard-hub/hub-lists/sql/
---
Peakboard Hub lists accept SQL statements, so aggregations such as counts, sums and averages and joins between lists run on the Hub and only the result travels over the network. In this article, we write aggregate functions and join two Hub lists, and explain when this beats loading all rows and processing them in a data flow. More articles are in our [Hub lists](/peakboard-hub/hub-lists/) folder.

In today's article, we will learn how to use SQL statements with functions for aggregation and table join, in order to extract data from Peakboard Hub tables. 

We've also covered various topics related to Peakboard Hub lists in other articles (check out the links at the bottom of this page).


## Why would you want to use aggregation / joins when you can use data flows for data manipulation? 

The most obvious reason is to limit network traffic. Let's say you have 10k+ rows of sensor data, and you want to get the number of rows. Then it doesn't make sense to download all 10k+ rows just to count them. Instead, you can let Peakboard Hub do the counting, and just download one row, which contains the result.

The same is true with table joins: Let's assume you have orders and order lines. The order has a date column. But you want to see the order lines of the order on a specific date. Of course, you could download all orders and all order lines, join them, and throw away all order lines that do not belong to orders on your desired date. Or, you can just use a table join to solve this problem on the source side, to avoid transferring too much data over the network. 

## Aggregate data by using aggregate functions

Let's take a look at an example of how we can aggregate data by using aggregate functions.

The basis of this example is a simple table of sensor data. Specifically, it's a list of temperature values. We have two columns:

* **TS** - the date and time when the temperature was taken
* **Temperature** - the actual temperature

![Peakboard Hub list TemperatureData with the columns TS and Temperature holding readings taken every six seconds on 2023-10-21](/assets/2023-11-14/010.png)

Let's assume we are not interested in all the data. The only thing we want to know (and present on our dashboard later) is the maximum and the minimum temperature that was recorded today. To do that, we can give this SQL statement to the Hub:

{% highlight sql %}
select 
min(temperature) as MinTemperature, 
max(temperature) as MaxTemperature
from temperaturedata
where cast(TS as date) = cast(getdate() as date)
{% endhighlight %}

To use direct, plain SQL in the Peakboard Hub List data source, you need to activate the SQL mode by clicking on the "Select with SQL" button:

![Peakboard Edit data dialog for the TemperatureAggregation Hub list data source with the Select with SQL button circled in red](/assets/2023-11-14/020.png)

Then, you can use the above statement and check your result on the right side. Now, you have condensed thousands of rows down to the two numbers you're interested in:

![Peakboard Hub list data source in SQL mode with a min and max query on temperaturedata and a preview of 14.97 and 28.21](/assets/2023-11-14/030.png)

## Joining Peakboard Hub lists

Now, let's take a look at how we can join two Peakboard Hub lists.

In this example, we have a very simple relational connection between two tables:

* **"Products"** contains the products we have in stock. It has a column for the product number, and a column for the quantity of that product in the warehouse. 

* **"ProductTexts"** contains a brief product description for each product number, in different languages (English, German, and Chinese).

Here's the "Products" table:

![Peakboard Hub list Products with the columns Quantity and ProductNo containing three rows for the products P01, P02 and P03](/assets/2023-11-14/040.png)

And here's the "ProductTexts" table:

![Peakboard Hub list ProductTexts with ProductNo, Language and ProductText holding EN, DE and CN texts for three products](/assets/2023-11-14/050.png)

In our Peakboard application, we want a single table that contains our current stock quantities for each product **and** the German description texts. We can do that with this SQL statement:

{% highlight sql %}
select p.ProductNo, Quantity, Producttext
from
Products as p inner join ProductTexts as pt
on p.ProductNo = pt.ProductNo
where Language = 'DE'
{% endhighlight %}

and here is the result:

![Peakboard Hub list data source ProductTextJoin with an inner join of Products and ProductTexts filtered to DE and its preview](/assets/2023-11-14/060.png)

## Conclusion

Preparing data in the source before bringing them into the Peakboard application is a wise choice, because it increases performance and limits network bandwidth. Beside Peakboard Hub lists (as shown in this article), this works with almost any database or SQL-based environment. You should consider this option every time you design a new data source for a Peakboard project.