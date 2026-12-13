---
title: SAP
heading: SAP RFC and BAPI explained and used with Peakboard
seo_title: SAP RFC and BAPI explained and used with Peakboard
description: "SAP RFC and BAPI explained: how external systems call SAP function modules and how Peakboard uses them. With every SAP tutorial of this blog in one place."
category: sap
layout: category
hub: true
weight: 2000
icon: fa-cubes
permalink: /sap/
redirect_from:
  - /category/sap.html
faq:
  - q: What is an RFC in SAP?
    a: "RFC stands for Remote Function Call. It is the standard SAP interface that lets another system, or another SAP system, call a function module as if it were local. Only function modules marked as remote-enabled in transaction SE37 can be called this way."
  - q: What is the difference between RFC and BAPI?
    a: "RFC is the protocol, a BAPI is a special kind of function module that is called over it. Every BAPI is a remote-enabled function module, but it is also a released, documented business interface that SAP keeps stable across releases, such as `BAPI_PRODORD_GET_DETAIL` for production orders. A custom RFC function module has no such guarantee."
  - q: How do you call an SAP function module from outside SAP?
    a: "An external program needs an RFC connector, the connection data of the SAP system (application server, system number, client) and an SAP user with RFC authorization. In Peakboard, the SAP data source covers all of this: we enter the connection data once and call the function module with an XQL statement such as `EXECUTE FUNCTION 'BAPI_PRODORD_GET_DETAIL'`."
---
SAP RFC (Remote Function Call) is the interface through which an external system calls function modules inside SAP, and BAPIs are the released, documented function modules that SAP provides for exactly this purpose. Peakboard uses RFC to read SAP data and write it back without any middleware, and this page explains the basics and collects every SAP article of this blog.

**Key takeaways**

- RFC is the protocol; a BAPI is a released function module with a stable interface that is called over RFC.
- Peakboard connects to SAP directly over RFC and calls function modules, BAPIs, SAP Queries and reports with the SQL-like language XQL.
- Besides RFC, Peakboard can reach SAP data through OData services, SAP HANA over ODBC and the SAP Integration Suite.
- Typical shop floor uses are production orders, confirmations, inventory, time entries, documents and Kanban signals.

## What is an RFC in SAP?

An RFC is a call of an SAP function module from outside the module's own system. The calling side can be another SAP system or any external program with an RFC connector, such as Peakboard. The function module has to be marked as *remote-enabled* in transaction `SE37`; then it can be called with its import parameters, and it hands back export parameters and tables. A SAP user with the right authorizations is always part of the call, so the SAP permission concept stays in place.

Many standard modules are already remote-enabled. When none of them fits, we can [build our own RFC function module](/sap/rfc-function-module/) and design its interface so that it delivers exactly the data the application needs.

## What is a BAPI?

A BAPI (Business Application Programming Interface) is a remote-enabled function module that SAP has released as an official interface to a business object. BAPIs are documented, keep their interface stable across SAP releases and report problems in a `RETURN` table instead of raising exceptions. A good example is [BAPI_PRODORD_GET_DETAIL](/sap/bapi-prodord-get-detail/), which can return the header, operations and components of a production order. Handling the `RETURN` messages properly is a topic of its own, explained in our guide on [BAPI return tables](/sap/bapi-return/).

The difference between RFC and BAPI is therefore one of level: RFC is how the call travels, a BAPI is what gets called. Some modules that are not BAPIs are still very useful over RFC, for example [RFC_READ_TEXT for SAP long texts](/sap/rfc-read-text/).

## Which SAP interfaces can Peakboard use?

Most of our articles use the SAP data source of Peakboard, which talks RFC and understands XQL. Depending on the task, there are several ways to get at the data:

- **Function modules and BAPIs:** the classic way, from [nested RFC parameters](/sap/nested-rfc-parameters/) to [calling SAP from Lua scripts](/sap/lua-scripting/) and [handling SAP exceptions in Lua](/sap/exception-handling-lua/).
- **SAP Queries and reports:** [SAP Queries](/sap/sap-query/) deliver complex joins without ABAP, and SAP can be [prepared for report execution](/sap/report-execution/).
- **SAP BW:** [MDX queries on SAP BW](/sap/sap-mdx/) bring analytical data onto the screen.
- **OData, HANA and Integration Suite:** [SAP OData services](/sap/sap-odata/), [SAP HANA over ODBC](/sap/sap-hana-odbc/), the [SAP Integration Suite with Peakboard Hub](/sap/sap-integration-suite/) and [custom function modules through integration flows](/sap/custom-function-modules/).

## How does Peakboard call an SAP function module?

In Peakboard, we add an SAP data source, enter the connection data of the SAP system and write an XQL statement. A call of `BAPI_PRODORD_GET_DETAIL` looks like this:

{% highlight sql %}
EXECUTE FUNCTION 'BAPI_PRODORD_GET_DETAIL'
   EXPORTS
      NUMBER = '000060003912',
      ORDER_OBJECTS-COMPONENTS = 'X'
   TABLES
      COMPONENT
      INTO @RETVAL;
{% endhighlight %}

The returned table becomes a normal Peakboard data source that we can bind to tables, filter in data flows or process in scripts. Placeholders such as `#[OrderNo]#` replace fixed values with variables, so the user can enter the order number on the screen. More background on the connection itself is on the [Peakboard page about SAP integration](https://www.peakboard.com/en/data-connection/sap).

## SAP use cases on the shop floor

The [ten epic SAP use cases](/sap/use-cases/) give a good overview. In detail, we have covered:

- **Production:** [next work orders with COOIS](/sap/coois/), [work center capacity](/sap/work-center-capacity/), a [production order confirmation terminal](/sap/production-order-confirmation/) and the [SAP missing parts list](/sap/missing-parts-list/).
- **Logistics and inventory:** [inventory differences with MI05](/sap/mi05/) and [SAP Kanban signals from a Peakboard Box](/sap/sap-kanban/).
- **Documents and time:** [showing SAP DMS documents](/sap/sap-dms/), [uploading to the SAP DMS](/sap/sap-dms-upload/), [submitting time entries to SAP CATS](/sap/sap-cats/) and [reading them back](/sap/sap-cats-read/).
- **Lean and paperless:** an [automated safety cross](/sap/safety-cross/) and [Woutex e-ink displays with SAP data](/sap/woutex/).
