---
layout: post
title: "BAPI_PRODORD_GET_DETAIL explained with an example in Peakboard"
seo_title: "BAPI_PRODORD_GET_DETAIL explained with a Peakboard example"
description: "BAPI_PRODORD_GET_DETAIL reads SAP production order details such as components into Peakboard. With parameters, XQL call, screenshots and a download."
date: 2024-02-29 12:00:00 +0200
tags: sap
image: /assets/2024-02-29/title.png
read_more_links:
  - name: Dismantle SAP Production - How to determine workplace capacity
    url: /sap/work-center-capacity/
  - name: How to build a perfect RFC function module to use in Peakboard
    url: /sap/rfc-function-module/
  - name: Dismantle SAP Production - How to get the next work orders of a workplace by using COOIS transaction
    url: /sap/coois/
downloads:
  - name: SAPProdOrderGetDetails.pbmx
    url: /assets/2024-02-29/SAPProdOrderGetDetails.pbmx
redirect_from:
  - /Dismantle-BAPI_PRODORD_GET_DETAIL-How-to-get-production-order-details-from-SAP.html
faq:
  - q: What does BAPI_PRODORD_GET_DETAIL return?
    a: "BAPI_PRODORD_GET_DETAIL returns the details of one production order in separate tables: HEADER for the order header, POSITION for order items, SEQUENCE, OPERATION, COMPONENT, TRIGGER_POINT and PROD_REL_TOOL for production resources and tools. Only the tables whose flag is set in the ORDER_OBJECTS structure are filled."
  - q: Which parameters does BAPI_PRODORD_GET_DETAIL need?
    a: "It needs the production order number in NUMBER, with leading zeros to 12 digits, and the selection structure ORDER_OBJECTS, in which a flag such as COMPONENTS = 'X' or OPERATIONS = 'X' selects the parts of the order to return. The optional parameter COLLECTIVE_ORDER returns a complete collective order."
  - q: How do we call BAPI_PRODORD_GET_DETAIL from Peakboard?
    a: "Peakboard calls it with an XQL statement in an SAP data source: EXECUTE FUNCTION 'BAPI_PRODORD_GET_DETAIL' with NUMBER and an ORDER_OBJECTS flag under EXPORTS, and the wanted table, for example COMPONENT INTO @RETVAL, under TABLES. A placeholder such as #[OrderNo]# takes the order number from a variable."
permalink: /sap/bapi-prodord-get-detail/
---
`BAPI_PRODORD_GET_DETAIL` is a standard SAP BAPI that returns the details of a production order: the import parameter `NUMBER` takes the order number, and the `ORDER_OBJECTS` structure selects which parts come back, such as the header, the operations or the components. In this article, we call it from Peakboard with an XQL statement and show the components of a production order in a table.

**Key takeaways**

- `BAPI_PRODORD_GET_DETAIL` is a released standard BAPI that reads a production order over RFC, so no custom ABAP code is needed.
- The order number goes into `NUMBER` with leading zeros to 12 digits, and flags in `ORDER_OBJECTS` decide which parts of the order come back.
- The results arrive in separate tables such as `HEADER`, `OPERATION` and `COMPONENT`, and only the flagged tables are filled.
- In Peakboard, one XQL statement in the SAP data source calls the BAPI, and a variable placeholder makes the order number dynamic.

Peakboard works well with a lot of things relating to SAP production. In this, article, we will learn how to access the components of a production order in SAP.

The term *components* refers to products that are needed to fulfill a production order, such as:

* The parts that are needed to build the target product.
* Additional items that are packed into the box (like a manual).

Materials can optionally be bound to a certain operation in the production order.

After accessing the production order in SAP (transaction `CO03`), we take a look at the components by clicking the components button.

![SAP production order 60003912 for material P-110 with the components button marked, the order read in Peakboard](/assets/2024-02-29/005.png)

Usually, the necessary components generate additional logistic processes (like getting the material from the warehouse and preparing them for assembly). 

![SAP component overview of production order 60003912 with seven components such as pump casing, read later by Peakboard](/assets/2024-02-29/010.png)

## BAPI_PRODORD_GET_DETAIL parameters and return tables

`BAPI_PRODORD_GET_DETAIL` takes the order number and a selection structure and returns the selected parts of the order in separate tables. These are the import parameters:

| Parameter | Meaning |
|---|---|
| `NUMBER` | Production order number, with leading zeros to 12 digits |
| `COLLECTIVE_ORDER` | Optional: return the complete collective order |
| `ORDER_OBJECTS` | Flags `HEADER`, `POSITIONS`, `SEQUENCES`, `OPERATIONS`, `COMPONENTS`, `PROD_REL_TOOLS`, `TRIGGER_POINTS` and `SUBOPERATIONS` select what comes back |

And these are the tables it returns:

| Table | Content |
|---|---|
| `HEADER` | Order header data |
| `POSITION` | Order items |
| `SEQUENCE` | Sequences |
| `OPERATION` | Operations |
| `TRIGGER_POINT` | Trigger points |
| `COMPONENT` | Components |
| `PROD_REL_TOOL` | Production resources and tools |

The details behind it look like this:

The RFC function module `BAPI_PRODORD_GET_DETAIL` requests information about a production order in SAP. It's a standard BAPI (Business Application Programming Interface) and is available in any SAP system where the production module is active.

The following screenshot shows the function module in transaction `SE37`. You can use this to learn all the necessary details about the function module.
You can see in the screenshot that this function module has two import parameters that are relevant to us.
* `NUMBER` is the production order number.
* `ORDER_OBJECTS` is a structure that defines which parts of the order you want to include in the response to the call. 

![BAPI_PRODORD_GET_DETAIL import parameters NUMBER and ORDER_OBJECTS in SE37, the fields Peakboard fills in its XQL call](/assets/2024-02-29/020.png)

Let's dive deeper into the `ORDER_OBJECTS` structure. There's a list of elements, and we can select the ones we want to include in the response. Because we're interested in the components, we select the `COMPONENTS` attribute of the structure.

The function module works like this in order to reduce the complexity of the call. If the caller is not interested in the header data, for example, we can just not select `HEADER`. That makes the call perform much faster, because it avoids unnecessary internal database queries. 

![SAP structure BAPI_PP_ORDER_OBJECTS with the COMPONENTS flag marked, which Peakboard sets to X to get the components](/assets/2024-02-29/030.png)

Let's jump to the table section. There are several tables returned by the call. We're only interested in the `COMPONENTS` table.

![Tables tab of BAPI_PRODORD_GET_DETAIL in SE37 with the COMPONENT table marked that Peakboard reads into its data source](/assets/2024-02-29/040.png)

We create an XQL statement to call the BAPI, now that we know how to operate the function module, which attributes to fill, and what to expect in return. Here is the XQL statement:

{% highlight sql %}
EXECUTE FUNCTION 'BAPI_PRODORD_GET_DETAIL'
   EXPORTS
      NUMBER = '000060003912',
      ORDER_OBJECTS-COMPONENTS = 'X'
   TABLES
      COMPONENT
      INTO @RETVAL;
{% endhighlight %}

When we use the call later in the Peakboard application, we will replace the fixed order number with a variable, in order to get the order number dynamically.

## Calling BAPI_PRODORD_GET_DETAIL from a Peakboard app

For the Peakboard app, we create a text field, a button, and a table, to show the result of the BAPI call.

![Peakboard Designer screen with an order number text box, a load button and a table of production order components](/assets/2024-02-29/045.png)

The actual XQL has this placeholder in it: `#[OrderNo]#`. That way, the value will be taken from the contents of the `OrderNo` variable. Note that the reload state is set to manual reload, because it doesn't make sense for the data source to run automatically. We only want it to run as a result of the code behind the button.

![Peakboard SAP data source with manual reload, the XQL call of BAPI_PRODORD_GET_DETAIL and the OrderNo variable](/assets/2024-02-29/050.png)

Let's have a look at the Building Block script behind the button. It writes the value of the text field (that is entered by the user) into the variable and then triggers a reload.

![Peakboard Building Blocks behind the load button that set the OrderNo variable from the text box and reload the data](/assets/2024-02-29/060.png)

## Result and conclusion

The following recording shows the Peaboard app in action. As you saw in this article, we only need a few steps to be able to execute the function module and process the result properly. A lot of SAP standard function modules are rather complicated, but this one is easy to use and handle. 

![Peakboard app loading the components of a production order from SAP after an order number is entered and the button tapped](/assets/2024-02-29/result.gif)

## More SAP production articles

The long texts of the operations that this BAPI returns are read with [RFC_READ_TEXT](/sap/rfc-read-text/), and the way back into SAP, confirming an operation, is shown in our article on [production order confirmation](/sap/production-order-confirmation/). All SAP articles are in our [SAP](/sap/) folder.
