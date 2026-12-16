---
layout: post
title: "Dismantle O365 group calendars with MS Graph API"
description: "Office 365 group calendars in Peakboard: we read the events of a shared group calendar with the MS Graph API and limit them by date with the $filter parameter."
date: 2023-08-12 03:00:00 +0200
tags: msgraph api office365
image: /assets/2023-08-12/title.png
read_more_links:
  - name: MS Graph API Documentation - Get the presence information for multiple users.
    url: https://learn.microsoft.com/en-us/graph/api/calendar-list-events?view=graph-rest-1.0&tabs=http
  - name: MS Graph API Documentation - Use query parameters to customize responses
    url: https://learn.microsoft.com/en-us/graph/query-parameters?tabs=http
  - name: MS Graph API - Understand the basics and get started
    url: /microsoft-365/graph-api/basics/
redirect_from:
  - /Dismantle-O365-group-calendars-with-MS-Graph.html
permalink: /microsoft-365/calendars/group-calendars/
---
A Microsoft 365 group calendar is a calendar shared by a whole team or company, and Peakboard reads its events through the Graph endpoint `/groups/{group-id}/calendar/events`. In this article, we find the group ID, use the `$filter` parameter to load only upcoming events and build a dashboard from them. Today, the [Office 365 calendar data source](/microsoft-365/calendars/office-365-calendar/) is the easier way.

This article covers a common use case when using MS Graph API with Peakboard: accessing and processing calendar event data. We will also learn how to use the `$filter` parameter in the Graph API.

Please make sure to read through the basics of using MS Graph API in Peakboard: [MS Graph API - Understand the basics and get started]({% post_url 2023-06-09-MS-Graph-API-Understand-the-basis-and-get-started %})

Office 365 comes with a lot of calendars (i.e. different varieties of personal and potentially shared calendars). This article covers a group of calendars that are typically shared by a whole company or at least shared by a team.

Please note that a group calendar is typically *not* used to reflect the events of resources, like a meeting room. That artefact is called a "room" and is queried differently. See [this article]({% post_url 2023-10-11-MS-Graph-Access-the-companys-room-calendars %}) to learn more about accessing room calendars with Peakboard.

## The API calls

Our goal is to construct an MS Graph API call that returns the events of the group calendar. But in order to do that, will first need the ID of the group.

We can find this group ID by calling the API. This endpoint will list all the available groups in the tenant:

{% highlight url %}
https://graph.microsoft.com/v1.0/groups
{% endhighlight %}

As it's not necessary to repeat this call, we can just call the API with the Graph Explorer and copy the ID.

![Graph Explorer GET call to the groups endpoint with the id of the group calendar highlighted, copied for use in Peakboard](/assets/2023-08-12/010.png)

Now, we use the ID to form the second call, which gives us the calendar events:

{% highlight url %}
https://graph.microsoft.com/v1.0/groups/dbacbdb8-8252-4f3f-98b6-d5ab1c972bd1/calendar/events
{% endhighlight %}

This events API offers additional filters (see the "Read more" section at the bottom of this page for links to relevant documentation). We add a filter to get only the events that take place after today. After all, we don't want events that are from five years ago.

{% highlight url %}
https://graph.microsoft.com/v1.0/groups/dbacbdb8-8252-4f3f-98b6-d5ab1c972bd1/calendar/events?$filter=start/DateTime gt '2023-06-01T00:00:00Z'
{% endhighlight %}

## Building the dashboard

Now, we build our dashboard in Peakboard Designer.

### Adding the data source

The first step is to add our data source. We create a new "Microsoft Graph UserAuth List" data source.

We set "Permissions" to `user.read offline_access Calendars.Read Group.Read.All`.

Then, we set "Custom Call" to the API call we created earlier.

 ![Peakboard Designer adding a Microsoft Graph UserAuth List with Calendars.Read, Group.Read.All and a group events custom call](/assets/2023-08-12/020.png)

### Adding the data flow

Next, we add a data flow to our data source. This data flow will clean, format, and sort the data. That way, the data will appear the way we want it, when we visualize it with a table.

First, we create a new data flow for our data source.

![Peakboard data source context menu with Process data with a dataflow, opening the new ExtendedEvents dataflow editor](/assets/2023-08-12/030.png)

Then, we add a "Remove columns" step to remove all the columns we don't want. In this case, the only columns we are keeping are the subject, the start time, and the end time.

![Peakboard Remove columns dialog in the ExtendedEvents dataflow, keeping root_subject and the start and end dateTime columns](/assets/2023-08-12/040.png)

Next, we add a step that duplicates the `root_start_dateTime`  column. We call this column `SortDate`.

Later, we will format this column and use it to sort the data chronologically. Why can't we use the existing start date column for sorting? Because the time portion of the timestamp messes up the automatic sorting.

So, we add an "Add column" step and insert the following line of code:

{% highlight c %}
return item.root_start_dateTime
{% endhighlight %}

![Peakboard Add column editor in Script Mode creating the String column SortDate with return item.root_start_dateTime](/assets/2023-08-12/050.png)

Now, we change the format of the `SortDate` column into `yyyy-MM-dd`. This will allow us to use this column to sort the data later.

So, we add a "Set date/time format (as string)" step. We select `SortDate` as the column we want to change. Then, we click on the three dots, in order to set a custom format.

![Peakboard Set date/time format step with string column SortDate, format Custom Format and the three-dot button marked](/assets/2023-08-12/060.png)

We set the output format to `yyyy-MM-dd`. The input can be detected automatically, so we don't need to worry about that.

![Peakboard Custom format dialog on Date/Time with output format yyyy-MM-dd, sample 2023-08-03 and input detected automatically](/assets/2023-08-12/070.png)

Finally, we add a "Sort" step and select `SortDate`. This will sort our data in ascending chronological order.

![Peakboard Sort Columns dialog in the dataflow with SortDate marked as the column for chronological ascending sorting](/assets/2023-08-12/080.png)

### Adding the table

Now, we add a table control to visualize our data.

We add a new table control to our workspace. For the data source, we use our data flow from earlier.

![Peakboard table control Connect control with data source dialog selecting the ExtendedEvents dataflow as data source](/assets/2023-08-12/090.png)

Finally, we add some formatting to the table.

![Peakboard table properties with size 1400 by 780, border and header color #FF283593, header font header3 and Max Rows 40](/assets/2023-08-12/100.png)

This is what the finished product looks like:

![Peakboard dashboard Group Calendar with a dark blue table of upcoming group events showing Subject, Start and End columns](/assets/2023-08-12/110.png)
