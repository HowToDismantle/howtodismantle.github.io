---
layout: post
title: "Hub Flows II - Data Distribution for SAP Capacity Data"
description: "Many Peakboard apps need the same SAP data. A Hub Flow queries SAP capacity data once, caches it in a Hub list, and every app reads it from there instead."
date: 2025-08-08 00:00:00 +0000
tags: hubflows sap
image: /assets/2025-08-08/title.png
image_header: /assets/2025-08-08/title_landscape.png
bg_alternative: true
read_more_links:
  - name: All articles about Hub Flows
    url: /peakboard-hub/hub-flows/
downloads:
  - name: SAPWorkplaceCapacityUpload.pbfx
    url: /assets/2025-08-08/SAPWorkplaceCapacityUpload.pbfx
redirect_from:
  - /Hub-Flows-II-Cache-Me-If-You-Can-Data-Distribution-for-SAP-Capacity-Data.html
permalink: /peakboard-hub/hub-flows/sap-capacity-data/
---
When many Peakboard applications need the same SAP data, a Hub Flow can query [SAP](/sap/) once on a schedule and store the result in a Hub list, so the applications read from the Hub and SAP gets one call instead of dozens. In this second part of our [Hub Flows](/peakboard-hub/hub-flows/) series, we build this cache for SAP capacity data, deploy it and consume it in an application.

We recently gave an [introduction of Peakboard Hub Flows](/peakboard-hub/hub-flows/historize-mqtt-messages/). In that article, we explained the basics of how to build, deploy, and monitor Peakboard Hub Flows. In this article, we take Hub Flows one step further and showcase a real-world scenario where Hub Flows are very helpful.

## The scenario

Assume that you have a large number of Peakboard instances running inside your factory or warehouse. Each of these instances pull the same (or similar) data from your ERP system. This could be the data for loading gates (open deliveries) or other data for monitoring processes.

The key point, though, is that each of your Peakboard instances have to individually query your ERP system for the data that they need---even though all the instances need the same (or similar) data.

You don't want a large number of Peakboard instances, potentially hundreds, to query your ERP system for the same data, every 30 or 60 seconds. This puts a heavy workload on your ERP system.

Instead, you want to query your ERP system once, and then distribute the data to all your Peakboard instances---in a hub and spoke model. That way, you reduce the workload on your ERP system down to the bare minimum.

So, you create a Hub Flow that queries your ERP system for the necessary data, and stores it in a Hub list. It repeats this process every 90 seconds, so the Hub list always stays up to date. Then, each of your Peakboard instances can get the data they need asynchronously, by pulling it from the Hub list---all without ever having to bother your ERP system.

Now that we've explained the motivation behind this example, let's dive into how you actually build it.

## Collect the data in SAP

First, we need to collect the necessary data in our ERP system (SAP). For this example, lets say that we need workplace capacity data.

The main method for retrieving workplace capacity data is the well-known transaction `COOIS`. We have an [article on `COOIS`](/sap/coois/), if you need a refresher. The following screenshots show the selection screen and the output in the SAP GUI. We store our selection (layout and plant) in a variant that we can use later.

![SAP GUI selection screen of COOIS with list Capacities and production plant 1000, the selection later reused by Peakboard](/assets/2025-08-08/010.png)

![SAP GUI output Order Info System Capacities with orders, operations, work centers and setup times, read later by Peakboard](/assets/2025-08-08/020.png)

## Create the data source

Next, we jump into Peakboard Designer and create a new Hub Flow project. We add an SAP data source, which we use to get the workplace capacity data from SAP.

We use an XQL statement to execute the report `PPIO_ENTRY`, with the previously saved variant:
```sql
EXECUTE REPORT 'PPIO_ENTRY' USING 'CAPPERWP'
```

![Peakboard Edit SAP data dialog for CapacityPerWorkcenterRaw with the XQL statement EXECUTE REPORT PPIO_ENTRY and its preview](/assets/2025-08-08/030.png)

This report gives us every operation at every workplace within a given plant. However, it only gives us the workplace name. What we want is the user-friendly description. To get the description, we query the view `CRHD_V1`. This gives us the description texts for a given language, for each workplace name.

![Peakboard SAP data source WorkcenterNames selecting from CRHD_V1 for language EN and plant 1000, preview with ARBPL and KTEXT](/assets/2025-08-08/040.png)

The next step is to join the output of the `COOIS` transaction with the description texts. We use a data flow to do this. The field that serves as the join key is the name of the workplace.

![Peakboard dataflow CapacityPerWorkcenter with a Join step that inner joins WorkcenterNames on Work_cntr_ and ARBPL](/assets/2025-08-08/050.png)

Finally, we add two more steps to the data flow:
1. Remove the unused columns.
2. Rename the remaining columns to make them more readable.

![Peakboard dataflow Rename column step mapping Oper__Act_ to Operation and Work_cntr_ to Workcenter for CapacityPerWorkcenter](/assets/2025-08-08/060.png)

## Build the Hub Flow

Now, we build the Hub Flow. The goal is to put all the data artifacts together, in the right order. The flow is triggered every 90 seconds. Here's what happens when it's triggered:

1. Execute the data source for the capacity value.
1. Execute the data source for the user-friendly descriptions.
1. Execute the data flow that joins the data.
1. Add the output of the previous step to an automatically created Hub list. (We explained how this works in our [previous article](/peakboard-hub/hub-flows/historize-mqtt-messages/).)

![Peakboard Hub Flow UploadCapacity with a 90 second periodic trigger, three Load list steps and an Output step set to Override](/assets/2025-08-08/070.png)

## Deploy and monitor

Next, we deploy our Hub Flow. It executes automatically, every 90 seconds.

![Peakboard Hub Flows page for UploadCapacity with a 90 sec periodic trigger, three green LoadList steps and an output step](/assets/2025-08-08/080.png)

As you can see, the Hub lists stay up to date:

![Peakboard Hub list CapacityPerWorkcenter with Order, Operation, Workcenter, TgtSetup, TgtProc and WorkcenterText, 213 items](/assets/2025-08-08/090.png)

## Consume the data

Now, a Peakboard instance in a workplace can query the data from the Hub list, and then filter it based on their workplace name:

![Peakboard Hub list data source MyWorkplaceCapacity with an advanced filter Workcenter equals 1904 and the filtered preview](/assets/2025-08-08/100.png)

And a Peakboard instance running a plant monitoring dashboard can also query the data from the Hub list. In this case, it doesn't want every single operation. So, it aggregates all the capacity values and groups them by workplace.

![Peakboard dataflow WorkplaceSum with an Aggregate step summing RemProc into SumRemProc, grouped by WorkcenterText](/assets/2025-08-08/110.png)

As long as the raw data is refreshed on a regular basis, all kinds of clients can consume and process it. That's the core idea behind what we've built.

## Result and conclusion

In this article, we explained how to use a hub and spoke architecture to distribute data from an ERP system to a large number of Peakboard instances. You should always consider this approach, when you have a source system that is especially sensitive to repetitive workloads (like SAP).
