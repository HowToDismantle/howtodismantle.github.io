---
layout: post
title: "SAP HANA ODBC connection set up for Peakboard"
description: "SAP HANA ODBC with the HDBODBC driver: we install the HANA client, build the connection string and read and write an SAP HANA database from Peakboard."
date: 2025-05-04 03:00:00 +0200
tags: sap bi
image: /assets/2025-05-04/title.png
image_landscape: /assets/2025-05-04/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Download SAP HANA client tools
    url: https://tools.hana.ondemand.com/#hanatools
downloads:
  - name: SAPHanaTest.pbmx
    url: /assets/2025-05-04/SAPHanaTest.pbmx
  - name: warehousetable.txt
    url: /assets/2025-05-04/warehousetable.txt
redirect_from:
  - /SAP-Hana-Meets-Peakboard-Mastering-ODBC-Integration-Step-by-Step.html
permalink: /sap/sap-hana-odbc/
---

An SAP HANA ODBC connection uses the ODBC driver `HDBODBC` from the SAP HANA client, with a connection string that holds the SQL endpoint, user and password. In this article, we install the driver and read from and write to an SAP HANA database on SAP BTP with Peakboard's ODBC data source.

In 2011, SAP launched SAP Hana, a completely new type of database. It was designed to replace SQL Server, Oracle, and Informix as the database backend of choice for SAP systems. Now, more than a decade later, running SAP with anything other than Hana is almost unthinkable.

But Hana can be also used "directly," as normal database, outside the context of SAP. In this article, we will explain how to read from and write to SAP Hana databases, from a Peakboard application.

## Get the endpoint for our SAP Hana database

For this article, we will use a Hana instance hosted on SAP BTP---a cloud service from SAP. For Hana instances that are hosted elsewhere (e.g. AWS, Azure, on-prem), the steps are identical. The only thing that changes is the SQL endpoint.

The following screenshot shows our Hana instance, as it appears in our Hana administration dashboard. To [get the SQL endpoint](https://help.sap.com/docs/hana-cloud-data-lake/interactive-sql-dbisql-context-sensitive-help-for-data-lake-relational-engine/get-sap-hana-database-connection-properties) for our database, we perform these steps:
1. Open the context menu for our endpoint.
2. Select **Copy SQL Endpoint**.

![SAP HANA Cloud Central with running instance dismantlehana and the context menu entry Copy SQL Endpoint for Peakboard ODBC](/assets/2025-05-04/010.png)

## Set up client tools

We will use the Hana ODBC driver to access the database. To install it, we follow these steps:

1. Download the [64-bit binaries for Windows](https://tools.hana.ondemand.com/#hanatools). 
2. Unzip the file.
3. Launch `dbinst.exe` to install all necessary client libraries, which includes the ODBC driver.

![SAP HANA Cloud Central with running instance dismantlehana and the context menu entry Copy SQL Endpoint for Peakboard ODBC](/assets/2025-05-04/010.png)

## Add an ODBC data source

To access the Hana ODBC driver in Peakboard Designer, we create a new ODBC data source. It takes two strings:
* "Connection string", which tells the data source how to connect to our database.
* "Statement," which is the SQL statement to execute against the database.

### Connection string
Here are the parts of the connection string:

- `DRIVERS`, the technical name of the ODBC driver.
- `SERVERNODE`, the SQL endpoint which we copied earlier.
- `UID`, the username for the database.
- `PWD`, the password for the database.

Here's an example of a connection string:

{% highlight text %}
DRIVER={HDBODBC};SERVERNODE=f0dfd2cf-d606-4bef-b9ac-8d7baebccb11.hana.trial-us10.hanacloud.ondemand.com:443;UID=DBADMIN;PWD=MyDirtySecret;
{% endhighlight %}

### SQL statement

For our example, we will access a demo table that contains some stock information. If you are following along and want to reproduce the demo table, you can use these [SQL statements](/assets/2025-05-04/warehousetable.txt).

To get the data from the table, we use this SQL statement:
{% highlight sql %}
select * from stock_information
{% endhighlight %}

![Peakboard ODBC data source SAPHanaDBStockInfo with HDBODBC connection string, select from stock_information and stock preview](/assets/2025-05-04/030.png)

## Install the ODBC driver on the Peakboard Box

To make our app work on a Peakboard Box, we install the ODBC driver on the Box:

1. Copy the installation binaries to the share folder, `\\{Boxname}\Share` (admin credentials needed).
2. Unzip the binaries.
3. Start a PowerShell session and connect to the Box, as described in [this article](/administration/remote-management/powershell-remote-desktop/).
4. Execute `\\{Boxname}\Share\dbinst.exe` inside the PowerShell session.

## Result and conclusion

It's straightforward to use ODBC to access databases that are not natively supported by Peakboard. Sometimes, it might be a little tricky to get the correct connection string. It is very important to also install the ODBC driver on the Box. Otherwise, your Peakboard app will not load properly.

This screenshot shows our demo application, running directly on a Box:

![Peakboard Box app My SAP Hana Warehouse listing products P1001 to P1010 with vendor, quantity, price and last movement](/assets/2025-05-04/040.png)