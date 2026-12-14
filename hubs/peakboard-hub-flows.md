---
title: Hub Flows
description: "Peakboard Hub Flows run on the server: historize MQTT messages, share PLC values, cache SAP data, process confirmations, archive data and read Azure Event Hubs."
category: hubflows
layout: category
hub: true
weight: 1000
icon: fa-project-diagram
permalink: /peakboard-hub/hub-flows/
redirect_from:
  - /category/hubflows.html
---
Hub Flows are Peakboard logic that runs on the Peakboard Hub server instead of on a box: a flow reads data sources, processes the data with scripts and writes the result into Hub lists or other systems, triggered by a schedule or an event. Our series starts with [historizing MQTT messages](/peakboard-hub/hub-flows/historize-mqtt-messages/), then [distributes SAP capacity data](/peakboard-hub/hub-flows/sap-capacity-data/), [shares Siemens S7 values](/peakboard-hub/hub-flows/siemens-s7-values/) with many boxes, [processes SAP confirmations asynchronously](/peakboard-hub/hub-flows/sap-confirmation-processing/) and [archives transaction data](/peakboard-hub/hub-flows/archive-transaction-data/). A further article reads streaming data from [Azure Event Hubs](/peakboard-hub/hub-flows/azure-event-hub/).
