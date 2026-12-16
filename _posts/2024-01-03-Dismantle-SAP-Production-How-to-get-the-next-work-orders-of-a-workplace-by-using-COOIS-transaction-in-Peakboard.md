---
layout: post
title: "COOIS in SAP explained and shown in a Peakboard application"
description: "COOIS in SAP lists production orders and operations. We run the report PPIO_ENTRY behind it from Peakboard to show the next work orders of a work center."
date: 2024-01-03 00:00:00 +0200
tags: sap
image: /assets/2024-01-03/title.png
read_more_links:
  - name: Dismantle SAP Production - How to determine workplace capacity
    url: /sap/work-center-capacity/
  - name: How to make the SAP system fit for report execution
    url: /sap/report-execution/
  - name: Dismantle BAPI_PRODORD_GET_DETAIL - How to get production order details from SAP
    url: /sap/bapi-prodord-get-detail/
downloads:
  - name: SAPWorkplaceOperations.pbmx
    url: /assets/2024-01-03/SAPWorkplaceOperations.pbmx
redirect_from:
  - /Dismantle-SAP-Production-How-to-get-the-next-work-orders-of-a-workplace-by-using-COOIS-transaction-in-Peakboard.html
permalink: /sap/coois/
---

COOIS is the SAP production order information system, the standard transaction for listing production orders and their operations with many selection options; the report behind it is `PPIO_ENTRY`. In this article, we run that report from Peakboard and show the next work orders of a work center.

In another article, we discussed [how to get the capacity of a workplace](/sap/work-center-capacity/). This article covers a common way to list or process the work orders of a workplace.

We will use the data from a transaction COOIS to get the work orders. Technically, we are executing the report behind the COOIS transaction. This report is called `PPIO_ENTRY`.

If you don't know how to find the name of the report from the transaction name, just call the transaction and go to the menu system -> status and find the text field for `program`. That's the report name. If you do this for a COOIS transaction, you will find `PPIO_ENTRY`.

To execute a report in Peakboard, you need to do a small installation on the SAP side to get it working. All the details are explained in [this article](/sap/report-execution/).

## Understanding COOIS

COOIS is the number one reporting transaction for getting an overview of all production data. There are options to select production data from different levels (header, material, operations, etc.).

The select options and the selection screen might vary by SAP release. This article uses the 2019 S4/HANA COOIS transaction, which might look different from your SAP system. That doesn't matter, because the general principle explained in this article remains the same for all common SAP releases over the last few years.

Let's assume we're interested in the operations of a certain workplace. So we fill out the selection screen according to the given plant and workplace. We also limit the operations on "not confirmed" and "partly confirmed."

The status values to chose here depends heavily on the customizations of the SAP production module. The values in the screenshot are only valid for this particular SAP system.

We must also take care of the layout. The layout determines which columns are selected. Under certain circumstances, it makes sense to create an individual layout only for use with Peakboard. All the columns we need later in the application should be covered.

![SAP COOIS Production Order Information System for Peakboard with list Order Headers, layout 000000000002 and plant 1710](/assets/2024-01-03/010.png)

![COOIS selection at operation level for Peakboard with work center Z_ASM3 entered and empty plant and status profile fields](/assets/2024-01-03/015.png)

Let's try out the selection and check the result.

Side note: It might be necessary to apply additional filters on the result *after* the selection. If you want to do this, you must save these filters together with the layout. Then, you must apply the layout in the selection screen.

![COOIS result Order Info System Order Headers for Peakboard with three YBM1 orders for material MZ-FG-C990 in plant 1710](/assets/2024-01-03/020.png)

After having checked the result, we go back to the selection and save the selection as a variant. A good practice is to use the workplace in the selection as part of the name of the variant.

![COOIS selection screen for Peakboard with the Save as Variant button highlighted above list Order Headers and layout](/assets/2024-01-03/030.png)

![SAP variant dialog with variant name and description PB_Z_ASM3 for the COOIS selection used by the Peakboard data source](/assets/2024-01-03/035.png)

## Call the report from Peakboard

In Peakboard Designer, we create another SAP data source and apply the following XQL, which executes the report `PPIO_ENTRY` with the just created variant `PB_Z_ASM3`.

{% highlight sql %}
EXECUTE REPORT 'PPIO_ENTRY' USING 'PB_Z_ASM3'
{% endhighlight %}

The following screenshot shows the data source together with the preview. This should match what we checked directly in the COOIS transaction earlier.

Note: The name of the report columns are language-dependent. So if we change the login language, it will change the column names and mess up all your metadata.

![Peakboard SAP data source running EXECUTE REPORT PPIO_ENTRY USING PB_Z_ASM3 with three production orders in the preview](/assets/2024-01-03/040.png)

## Final result

If we use a regular table and adjust the column width, format, and naming of the columns, we can easily create a cool table with the workplace's operations. These screenshots show the table in design and at runtime.

![Peakboard Designer table bound to WorkplaceOperations with the Edit table columns dialog setting captions and widths](/assets/2024-01-03/050.png)

![Peakboard runtime table Workplace ASM_90 Bike Assembly Station listing next production orders for material MZ-FG-C990](/assets/2024-01-03/060.png)

## Additional hints

Here are some more things to consider:

1. If for whatever reason the COOIS transaction does not fulfill your needs, you can try to build and use a query instead.
2. The pattern described in this article is fully language-dependent. This is also true for the system status values. For example, when you limit the operations to "Confirmed," the English status is "CNF" while the German status is "RÜC." So the selection value must be changed when the login language changes.
3. Using reports for data selection gives you any date value in the format of the current language. The typical SAP date format `YYYYMMDD` can't be used here. You need to convert it in Peakboard to your desired format.
4. In our example, we have chosen the level of "Order Headers" for the selection. Depending on your use case, it might make more sense to choose "operations" or other levels.