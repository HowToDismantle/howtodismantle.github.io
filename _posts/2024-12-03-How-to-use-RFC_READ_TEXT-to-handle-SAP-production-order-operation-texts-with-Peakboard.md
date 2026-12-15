---
layout: post
title: "RFC_READ_TEXT explained with production order texts in Peakboard"
seo_title: "RFC_READ_TEXT explained: SAP long texts in Peakboard"
description: "RFC_READ_TEXT reads SAP long texts remotely, here the operation texts of a production order in Peakboard. With parameters, Lua script and a download."
date: 2024-12-03 12:00:00 +0200
tags: sap
image: /assets/2024-12-03/title.png
image_header: /assets/2024-12-03/title_landscape.png
read_more_links:
  - name: Dismantle SAP Production - How to determine workplace capacity
    url: /sap/work-center-capacity/
  - name: How to build a perfect RFC function module to use in Peakboard
    url: /sap/rfc-function-module/
  - name: Dismantle SAP Production - How to get the next work orders of a workplace by using COOIS transaction
    url: /sap/coois/
downloads:
  - name: SAPPOOperationText.pbmx
    url: /assets/2024-12-03/SAPPOOperationText.pbmx
redirect_from:
  - /How-to-use-RFC_READ_TEXT-to-handle-SAP-production-order-operation-texts-with-Peakboard.html
faq:
  - q: What does RFC_READ_TEXT do?
    a: "RFC_READ_TEXT is a remote-enabled SAP function module that reads long texts from outside SAP. It works for any object that stores long texts, such as production orders, materials or purchase orders, and returns the text line by line."
  - q: Which parameters does RFC_READ_TEXT need?
    a: "It has no import parameters for the key. Instead, the table TEXT_LINES is filled with the text object TDOBJECT, the text ID TDID and the text name TDNAME, for example AUFK, AVOT and the client plus routing number and operation counter. SAP fills the same table with the text lines and returns them in the field TDLINE."
  - q: How do we read SAP long texts from outside SAP?
    a: "From outside SAP, long texts are read over RFC with the function module RFC_READ_TEXT. First, the text object, text ID and text name are taken from the long text in SAP with Goto > Header in the text editor, then these keys are passed in the table TEXT_LINES and the returned lines are joined into one text."
permalink: /sap/rfc-read-text/
---
`RFC_READ_TEXT` is an SAP function module that reads long texts from outside SAP: we fill its `TEXT_LINES` table with the text object (`TDOBJECT`), the text ID (`TDID`) and the text name (`TDNAME`), and SAP returns the text lines in the same table. In this article, we use it in Peakboard to read the long text of a production order operation (object `AUFK`, text ID `AVOT`).

**Key takeaways**

- `RFC_READ_TEXT` is a remote-enabled SAP function module that reads long texts of any business object from outside SAP.
- A long text is identified by three values: the text object `TDOBJECT`, the text ID `TDID` and the text name `TDNAME`.
- The keys go into the table `TEXT_LINES`, and SAP returns the text lines in the same table, one line per row in the field `TDLINE`.
- In Peakboard, a Lua script calls `RFC_READ_TEXT` after `BAPI_PRODORD_GET_DETAIL` has delivered the routing number and counter of the operation.

SAP connectivity is a [big topic](https://how-to-dismantle-a-peakboard-box.com/sap/) on this blog---especially when it comes to production and production planning. In this article, we'll take a look at long texts.

The term "long text" refers to a pattern that is used in many SAP contexts and business objects. A long text lets you store additional information to an object, without any length restriction. All SAP modules handle long texts in the same way.

In our example, we will handle long texts of an operation that is bound to a SAP production order. However, the function module we're using to read the text can be used for any long text.

## Long texts in SAP production orders

The following screenshots show what a long text in SAP looks like. We start from the operation line. Then, we double-click on the text column to view and edit the long text. This text is what our Peakboard application will download.

![SAP operation overview of production order 60003912 with the long text checkbox of operation 0060 marked for Peakboard](/assets/2024-12-03/010.png)

![SAP long text editor with the final check instructions of operation 0060, the text Peakboard reads with RFC_READ_TEXT](/assets/2024-12-03/020.png)

## Build the Peakboard application

In a previous article, we explained how to [download a production order](/sap/bapi-prodord-get-detail/). We used `BAPI_PRODORD_GET_DETAIL` to get a list of components that are used in the order.

Here, we do the same thing, except we download the operations instead of the components. In the Peakboard application, we place two text fields for the production order number and operation number and bind them to two variables that we will use later.

![Peakboard Designer with text boxes for production order and operation number bound to the OrderNo and OperationNo variables](/assets/2024-12-03/030.png)

For the data source, we use an XQL statement that uses `BAPI_PRODORD_GET_DETAIL` to download a list of operations for the given production order number. The `#[OrderNo]#` is a placeholder for the `OrderNo` variable.

{% highlight sql %}
EXECUTE FUNCTION 'BAPI_PRODORD_GET_DETAIL'
   EXPORTS
      NUMBER = '#[OrderNo]#',
      ORDER_OBJECTS-OPERATIONS = 'X'
   TABLES
      OPERATION
      INTO @RETVAL;
{% endhighlight %}

![Peakboard SAP data source calling BAPI_PRODORD_GET_DETAIL for the operations, with routing number and counter in the preview](/assets/2024-12-03/040.png)

We are only interested in the operation that the user provided in the text field. So, we use a dataflow to filter the operation list for the operation the user wants.

![Peakboard dataflow with a filter step that keeps only the operation whose number matches the OperationNo variable](/assets/2024-12-03/050.png)

We now have access to all the structured operation's fields, including the short description text and the work center. But how do we download the long text for the operation? The magic happens in the refreshed script of the dataflow. The refreshed script executes each time the dataflow refreshes.

## RFC_READ_TEXT parameters and call

You can use the function module `RFC_READ_TEXT` to download long texts remotely. However, the way to use it isn't as you might expect. You must fill a table called `TEXT_LINES` with two attributes, as well as a long compound key that identifies the text. Sending these values to the function module makes it fill the table with text lines from the text we request.
Initially, we must fill the table with these values:

| Value | Description |
| --- | --- |
| `TDOBJECT` | The name of the business object to be queried. In our case, this is `AUFK`, which represents the production order. |
| `TDID` | The name of the sub object that identifies the text to be queried. In our case, this is `AVOT`, which is the production order operation text. |
| `TDNAME` | A compound key. In our case, the pattern is `MMMXXXXXXXXXXYYYY`, where `MMM` is the client, `XXXXXXXXXX` is the routing number of the operation, and `YYYY` is the counter of the operation. |

The compound key might feel strange if you're unfamiliar with compound keys, but they're actually easy to handle. The "client" is fixed, and routing number and counter are both easily accessible from the operation table that is returned by the `BAPI_PRODORD_GET_DETAIL` function.

![Peakboard refreshed script of the dataflow that builds the text key and calls RFC_READ_TEXT with text object AUFK](/assets/2024-12-03/055.png)

Here's the script that gets the texts:

{% highlight lua %}
local con = connections.getfromid('As4kF5peAjw+3MIuEQf3Fc1kEeY=')

local vals = {}

local TextKey = '800' .. data.MyOperation.first.ROUTING_NO .. data.MyOperation.first.COUNTER

vals.MyLines = {
  { TDOBJECT = 'AUFK',
    TDNAME =  TextKey,
    TDID =  'AVOT'
  }
}

con.execute([[
 EXECUTE FUNCTION 'RFC_READ_TEXT'
   TABLES
      TEXT_LINES = @MyLines INTO @Outputlines
  ]], vals)


local LongText = ''
  
for i, line in ipairs(vals.Outputlines) do
  LongText = LongText .. line.TDLINE .. '\r'
end

screens['Screen1'].TxtDescriptionLong.text = LongText
{% endhighlight %}

Here's how it works:
1. Build the table element and fill it with the three attributes. Concatenate the key from the operations table.
2. Execute the XQL. The line, `TEXT_LINES = @MyLines INTO @Outputlines` indicates that the table is sent from the caller to SAP and is also returned from SAP.
3. Iterate over the text lines of the return table and concatenate the lines to a single string with line breaks.

## Finding the text object, ID and name of any SAP long text

`RFC_READ_TEXT` reads any long text in SAP, not only operation texts, as long as the three key values are known. The quickest way to find them is in SAP itself: open the long text in the text editor and choose **Goto > Header**, which shows the text name, language, text ID and text object. Some common examples:

| Long text | `TDOBJECT` | `TDID` | `TDNAME` |
|---|---|---|---|
| Production order operation | `AUFK` | `AVOT` | Client, routing number and operation counter |
| Production order header | `AUFK` | `KOPF` | Client and order number |
| Material basic data text | `MATERIAL` | `GRUN` | Material number |

Text IDs can differ between systems and customizing, so a check with **Goto > Header** is always worth it before building the call.

## Result

This video shows the final result. The button triggers the reload of the source, and the dataflow is triggered automatically. Finally, the long text is queried from SAP in the refreshed script.

![Peakboard app showing the long text of a production order operation from SAP after order and operation are entered](/assets/2024-12-03/result.gif)

## More SAP production articles

The operation list that delivers the key for the text comes from [BAPI_PRODORD_GET_DETAIL](/sap/bapi-prodord-get-detail/), and building own remote-enabled function modules for cases like this is covered in [how to build a perfect RFC function module](/sap/rfc-function-module/). All SAP articles are in our [SAP](/sap/) folder.
