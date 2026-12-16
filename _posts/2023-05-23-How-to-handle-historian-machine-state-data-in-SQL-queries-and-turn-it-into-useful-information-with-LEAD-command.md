---
layout: post
title: "Historian machine states analyzed in SQL with LEAD"
description: "Historian data stores one row per state change. With the SQL window function LEAD, we turn those rows into durations per state and machine for Peakboard."
date: 2023-05-23 12:00:00 +0200
tags: basics sqlserver
image: /assets/2023-05-23/title.png
redirect_from:
  - /How-to-handle-historian-machine-state-data-in-SQL-queries-and-turn-it-into-useful-information-with-LEAD-command.html
permalink: /data-integration/sql-server/sql-historian/
---
A SQL historian stores one row per state change, and the window function `LEAD` reads the timestamp of the following row, so each state gets its end time and duration in a single query. In this article, we use `LEAD` to turn the raw state changes of two drilling machines into running and stopped times that a Peakboard dashboard can show. The data comes from our [machine states article](/data-integration/sql-server/machine-states/).

In this [article]({% post_url 2023-05-01-Best-Practice-Store-machine-states-in-SQL-Server-and-build-data-historian %}), we learned how to store historical events in a SQL Server database. Every time a state changes, a new row is created with the timestamp and the name of the new state. As you can see in the sample data, there are two drilling machines switching between `RUN` and `STOP` throughout a regular working day.

![SQL Server query select * from MachineStateHistory for Peakboard listing RUN and STOP changes of Drilling01 and Drilling02](/assets/2023-05-23/010.png)

The way the information is stored is of course unsuitable for end users and relatively hard to use for analysis. In this article, we will learn a best practice for how to handle this kind of data easily, by using intelligent SQL commands.

First, we want to transform the original data into a table where each state has a start time and an end time. That way, it's much easier to do calculations. To achieve this, we use the SQL command LEAD. If you've never heard of it, please check out the documentation provided my [Microsoft](https://learn.microsoft.com/en-us/sql/t-sql/functions/lead-transact-sql?view=sql-server-ver16).

The LEAD command (shown below) says, "For each row, find the next row with a newer timestamp (order by TS)—but not just any next row—but the next state row of the same machine." That's where the `PARTITION BY MachineName` comes into play.

{% highlight sql %}
SELECT MachineName, State, TS as TimeStart,   
	LEAD (TS) OVER (PARTITION BY MachineName ORDER BY TS) AS TimeEnd
FROM MachineStateHistory
{% endhighlight %}

This is what the resultset looks like:

![SQL Server LEAD query for Peakboard partitioned by MachineName returning TimeStart and TimeEnd for each machine state](/assets/2023-05-23/title.png)

Later on, we will probably need the time difference between the start time and end time of each state, preferably in minutes. It wouldn't be difficult to calculate this in Peakboard, but it's a bit more elegant to let the SQL server do all the work by using the `DataDiff` command. Don't forget to check the [official documentation](https://learn.microsoft.com/en-us/sql/t-sql/functions/datediff-transact-sql?view=sql-server-ver16) if you're unfamiliar with the command.

There are several ways to combine `DataDiff` with the `LEAD` command. The easiest way is to wrap the `LEAD` statement in a `WITH` statement and then build a second `SELECT` around that resultset.

{% highlight sql %}
WITH results AS
(
	SELECT MachineName, State, TS as TimeStart,   
		   LEAD (TS) OVER (PARTITION BY MachineName ORDER BY TS) 
                AS TimeEnd
	FROM MachineStateHistory
)
SELECT *, DATEDIFF(mi, TimeStart, TimeEnd) as TimeSpanInMinutes
   FROM results;
{% endhighlight %}

And here's what the resultset looks like in Peakboard Designer:

![Peakboard SQL Server data source MyMachineHistory with WITH, LEAD and DATEDIFF statement and a TimeSpanInMinutes preview](/assets/2023-05-23/030.png)

With that resultset, it's super easy to calculate all related values by using a dataflow. This example shows how to aggregate the sum of all time span values and group it by machine and state. Then, it filters out anything that doesn't have the state `RUN`. Then, it filters out anything that isn't the machine `Drilling01`. And we end up with one single row representing the time that the `Drilling01` machine has run in total.

![Peakboard dataflow on MyMachineHistory grouping time spans by machine and state, then filtering for RUN and Drilling01](/assets/2023-05-23/040.gif)

From there, it's easy to finally bring it home. The aggregated number is just displayed in a simple tile. Mission accomplished.

![Peakboard Designer tile titled Drilling 01 with the subtitle Minutes Running Today showing the aggregated value 305](/assets/2023-05-23/050.png)

Please keep one important lesson in mind: Although Peakboard offers multiple ways of manipulating data, it's usually a wise choice to prepare the data for future use when creating the SQL statement. This can save lots of time later on and makes the whole data logic much easier to understand and maintain.
