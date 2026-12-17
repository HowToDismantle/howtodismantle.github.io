---
layout: post
title: "OPC UA complex data types with arrays and nested objects"
description: "OPC UA complex data types deliver arrays and nested objects in one node. We read a dynamic array and a nested server status in Peakboard and process both."
date: 2026-05-04 00:00:00 +0000
tags: opcua
image: /assets/2026-05-04/title.png
image_header: /assets/2026-05-04/title.png
bg_alternative: true
read_more_links:
  - name: More OPC UA
    url: /opc-ua/
downloads:
  - name: ComplexOPCUANodes.pbmx
    url: /assets/2026-05-04/ComplexOPCUANodes.pbmx
redirect_from:
  - /Advanced-OPC-UA-Orchestrating-and-Processing-Complex-Nodes.html
permalink: /opc-ua/opc-ua-complex-data-types/
---
OPC UA complex data types deliver several values in a single node, for example a dynamic array or a nested structure such as the server status, and Peakboard hands them over as a JSON value that dataflows and building blocks turn into tables and single values. More about the protocol itself is in our [OPC UA overview](/opc-ua/).

We have discussed [OPC UA](/opc-ua/) extensively. It is one of the top five most used data sources with Peakboard, especially in factories and industrial environments. Most OPC UA values exchanged between Peakboard applications and OPC UA servers are scalar values that are mapped to one of the three Peakboard data types: string, number, or boolean. In this article, we focus on complex data types that deliver multiple or dynamic information elements in a single OPC UA node—most commonly arrays. We will discuss two examples and how to handle them: a dynamic array and a complex, multi-nested object.

## The setup


In the [sample pbmx](/assets/2026-05-04/ComplexOPCUANodes.pbmx), we connect to the OPC UA server at `opc.tcp://opcuademo.sterfive.com:26543`. The nodes we are interested in are `Position` and `Server/ServerStatus`.

![Peakboard Edit OPC UA data dialog subscribing to the Position and Server/ServerStatus nodes, preview with raw JSON values](/assets/2026-05-04/opc-ua-position-node-array-example.png)


The `Position` node contains a simple array of numbers. The number of array items can vary depending on the server state or configuration.

```
[1.0,2.0,3.0,4.0]
```


As we can see in the screenshot above, the Peakboard data source does not provide the pure value directly. Instead, it is embedded in an additional JSON layer. So, the actual value looks like this:

```
{"_peakboard_value_":[1.0,2.0,3.0,4.0],"_peakboard_datatype_":1}
```


The reason for this additional JSON layer becomes clear in the next steps. Let’s take a look at the complex `Server/ServerStatus` node. This is the initial payload that comes from the server:

```
{
  "StartTime": "2026-02-05T03:34:46.389Z",
  "CurrentTime": "2026-02-07T16:58:40.369Z",
  "State": 0,
  "BuildInfo": {
    "ProductUri": "NodeOPCUA-Server-for-CTT",
    "ManufacturerName": "NodeOPCUA : MIT Licence ( see http://node-opcua.github.io/)",
    "ProductName": "NodeOPCUA-Server",
    "SoftwareVersion": "2.157.0",
    "BuildNumber": "1234",
    "BuildDate": "2020-02-01T00:00:00Z"
  },
  "SecondsTillShutdown": 0,
  "ShutdownReason": {
    "Locale": null,
    "Text": null
  }
}
```


This payload is also embedded in the same JSON layer: `{"_peakboard_value_":<OriginalPayload>}` for further processing. This approach ensures consistency and makes it easier to handle both simple and complex data types in Peakboard.


## Dataflow for Position Array

To extract the value and make it available for later use, we build a dataflow to turn the JSON value into a usable data table. We only need one dataflow step called `Parse table from JSON`, which transforms our JSON into a completely new table. The screenshot shows this step. In the preview, we can see that all array elements are now rows in the new table. All the magic happens automatically, without any coding required.

![Peakboard Edit dataflow with a Parse Table from JSON step on the Position column, turning the array into rows 1 to 4](/assets/2026-05-04/opc-ua-dataflow-parse-array-json-example.png)



## Dataflow for Multi-Nested Object

The same approach we used for the one-dimensional array works for the second, multi-nested object as well. Here, we can use the path attribute to point to a specific position within the JSON. The screenshot shows the path `BuildInfo`. The result can be seen in the preview. As the `BuildInfo` is a collection of scalar attributes, it is turned into a table with one row. Again, no coding is necessary.

![Peakboard Parse Table from JSON step on ServerStatus with path BuildInfo, preview with ProductName and SoftwareVersion](/assets/2026-05-04/opc-ua-dataflow-parse-multinested-object-example.png)


## Conclusion

Through these two examples, we have learned how to process complex OPC UA nodes effortlessly by using data flows and the built-in `Parse JSON` step. This pattern can solve probably 90% of all requirements. For the remaining 10%, you can use a Building Block function within the data source's refreshed event. Here, the JPath building block can be used, as explained in the article [Taming JSON - How to use JPath in Peakboard scripts](/development/lua/jpath/).