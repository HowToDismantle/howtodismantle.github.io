---
layout: post
title: "SAP OData explained and used as a data source in Peakboard"
description: "SAP OData exposes SAP data as a REST service. We publish a function module through SEGW, read it in Peakboard and explain when OData beats RFC and when not."
date: 2024-05-18 12:00:00 +0200
tags: sap
image: /assets/2024-05-18/title.png
read_more_links:
  - name: How to build an RFC-based CRUD OData service
    url: https://www.techippo.com/search/label/OData%20Service?&max-results=8
  - name: Creating a simple OData service in SAP
    url: https://community.sap.com/t5/technology-blogs-by-members/introduction-to-odata-and-how-to-implement-them-in-abap/ba-p/13474383
  - name: More fancy SAP articles
    url: https://how-to-dismantle-a-peakboard-box.com/sap/
  - name: How to build the Z_PB_DELIVERY_MONITOR function
    url: /sap/rfc-function-module/
downloads:
  - name: SAPOdata.pbmx
    url: /assets/2024-05-18/SAPOdata.pbmx
redirect_from:
  - /New-ways-to-access-SAP-How-OData-saves-the-Day-in-the-SAP-Soap-Opera.html
faq:
  - q: What is OData in SAP?
    a: "OData (Open Data Protocol) is an open, REST-based standard for reading and changing data over HTTP. In SAP, the SAP Gateway publishes OData services that expose SAP data as entity sets in JSON or XML; they are modeled in transaction SEGW and also power SAP Fiori apps."
  - q: What is the difference between OData and RFC?
    a: "RFC is SAP's own protocol for calling function modules directly and needs an RFC library on the client, while OData is an open REST standard over HTTP that any HTTP client can use. RFC needs no extra setup for existing function modules and is usually faster; OData needs a service built in SEGW but fits web, cloud and firewall policies that allow only HTTPS."
  - q: How do we test an SAP OData service?
    a: "SAP OData services are tested in the SAP Gateway Client, which opens from transaction /IWFND/MAINT_SERVICE or directly with /IWFND/GW_CLIENT. There, GET and other requests can be sent to each entity set, including filters, and the response is shown as XML or JSON."
permalink: /sap/sap-odata/
---

SAP OData is a REST-based protocol through which an SAP Gateway service exposes SAP data as JSON or XML over HTTP, as an alternative to the RFC protocol behind Peakboard's built-in SAP data source. In this article, we publish the function module `Z_PB_DELIVERY_MONITOR` as an OData service in transaction `SEGW`, read it in Peakboard and explain why RFC remains the better choice in most cases.

In this blog, we've talked a lot about how to connect [Peakboard and SAP](https://how-to-dismantle-a-peakboard-box.com/sap/). We've always used Peakboard's built-in SAP integration, which is based on SAP's RFC protocol. In more than 95% of all cases, this is the best choice for a perfect, smooth, and fast SAP connection.

However, there are times when it makes sense to use OData instead of RFC. For example, it makes sense to use OData if the company standard is to use Odata, and if external systems are not allowed to use a direct SAP connection. 

This article covers how to use OData to connect to SAP. But once again, choosing OData over RFC should only be done when there are very good and unavoidable reasons for doing so. In general, OData is slower and much harder to set up than RFC.
 
## OData and RFC compared

Both protocols reach the same SAP data, but they differ in almost every practical aspect:

| | RFC | OData |
|---|---|---|
| Standard | SAP's own protocol | Open REST standard (OASIS) over HTTP |
| Data format | ABAP parameters and tables | JSON or XML |
| Client | Needs an RFC library, such as the one built into Peakboard | Any HTTP client |
| SAP side | Any remote-enabled function module, no extra setup | A service modeled in `SEGW` and registered in `/IWFND/MAINT_SERVICE` |
| Network | SAP gateway ports, usually inside the company network | HTTPS, easy to route through firewalls and to the cloud |
| Performance | Fast, little overhead | Slower, more overhead per call |
| Typical use | System integration, shop floor applications | SAP Fiori, web and cloud applications |

For Peakboard, RFC through the built-in SAP data source stays the first choice. OData makes sense when company rules allow only HTTP access to SAP.

## Configure the SAP side

Building OData services from scratch is explained very well in other tutorials, so we won't explain that here. Instead, take a look at one of these tutorials:

* [Build a simple OData service that exposes a table](https://community.sap.com/t5/technology-blogs-by-members/introduction-to-odata-and-how-to-implement-them-in-abap/ba-p/13474383)
* [Build a CRUD OData service based on function modules](https://www.techippo.com/search/label/OData%20Service?&max-results=8)

SAP's OData endpoint is mainly configured in the `SEGW` transaction. A service consists of one or more OData entities. Behind each entity, there is some kind of function that fills the entity with life.

The following screenshot shows two entities of our example service.
* One exposes the `SFLIGHT` table.
* The other is based on the RFC function `Z_PB_DELIVERY_MONITOR`, which has the table `T_DELIVERIES`.

We've discussed the internal details of `Z_PB_DELIVERY_MONITOR` in [How to build a perfect RFC function module to use in Peakboard](/sap/rfc-function-module/).

In the bottom-left corner, you can see the operations that can be applied on an entity set. To query data (which is our main purpose), the operation is `GetEntitySet`.

![SAP Gateway Service Builder SEGW with service ZPBMM, entity types SFLIGHT and TDeliveries, SFLIGHT properties for Peakboard](/assets/2024-05-18/010.png)

We can jump directly to the ABAP workbench by right-clicking on the `SLFIGHT GetEntitySet` service implementation (**Go to ABAP workbench**). The following screenshot shows the actual ABAP code that is called each time the entity set is queried and needs to be filled with a database `SELECT` command:

![SAP Class Builder ZCL_ZPBMM_DPC_EXT with method SFLIGHTSET_GET_ENTITYSET selecting from sflight for the Peakboard OData call](/assets/2024-05-18/020.png)

The second example works a bit differently. Here, we have a mapping to an existing function module called `Z_DELIVERY_MONITOR`. The following screenshot shows the mapping of the `T_DELIVERIES` table output. If the caller submits a filter to the entity for the attribute `VSTEL` (which is the shipping point), then it's submitted to the input parameter `I_VSTEL` of the function module.

![SEGW mapping of GetEntitySet for TDeliveriesSet to Z_PB_DELIVERY_MONITOR with I_VSTEL and T_DELIVERIES fields for Peakboard](/assets/2024-05-18/030.png)

Again, this is not a tutorial on how to build these services. Please refer to the previous links for that.

## Test the OData service within SAP

SAP offers the ability to test and debug all OData services. The transaction is called `/IWFND/MAINT_SERVICE`. The following screenshot shows how to get to the test environment:

![SAP Activate and Maintain Services with service ZPBMM_SRV selected and the SAP Gateway Client button to test it for Peakboard](/assets/2024-05-18/040.png)

You can test all OData operations for all entities of a service, and even try out filters and other additions. The following screenshot shows a `GET` request for the `SFLIGHT` entity. In the bottom-right corner, you can see the actual table data within the XML response of the service.

![SAP Gateway Client GET request on ZPBMM_SRV/SFLIGHTSet with status 200 and XML flight data before use in Peakboard](/assets/2024-05-18/050.png)

## Use the services in Peakboard

Using the two services in Peakboard is pretty straightforward and almost needs no additional explanation. You can use the services just like any other OData endpoint.

The following screenshot shows the delivery entity. As we learned earlier, the service accepts the shipping point `VSTEL` as a filter. Other filters don't have any effect, because it's not processed in the current implementation.

![Peakboard OData data source on ZPBMM_SRV with entity set TDeliveriesSet, filter Vstel ge 1710 and deliveries in the preview](/assets/2024-05-18/060.png)

The entity for the `SLFIGHT` table works the same. However, no filters are processed, because there's no implementation for the filter (see the previous ABAP code). The following screenshot shows that the filter is ignored:

![Peakboard OData data source on SFLIGHTSet with filter Carrid eq ZZ being ignored, since the preview still shows carrier AA](/assets/2024-05-18/070.png)

## Conclusion

You should consider things very carefully before using OData instead of RFC. Creating a proper OData service requires a deep understanding and lots of effort. You need very good reasons to ever do it. When in doubt, always go for the traditional RFC method.

## More SAP articles

The function module behind our OData entity is explained in [how to build a perfect RFC function module](/sap/rfc-function-module/), and the cloud route through SAP BTP is covered in our [SAP Integration Suite](/sap/sap-integration-suite/) article. All SAP articles are in our [SAP](/sap/) folder.
