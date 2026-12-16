---
layout: post
title: "Mastering the Merge - A Guide to Seamless Tableau Integration in Peakboard Applications"
seo_title: "Tableau dashboards embedded in Peakboard applications"
description: "Tableau dashboards in Peakboard: we generate an access token with the Tableau Token Generator extension and embed the dashboard with the HTML control."
date: 2024-02-05 00:00:00 +0200
tags: tutorial bestpractice api
image: /assets/2024-02-05/title.png
read_more_links:
  - name: Configure Embedding Objects and Components
    url: https://help.tableau.com/current/api/embedding_api/en-us/docs/embedding_api_configure.html
  - name: Tableau Token Generator Extension
    url: https://templates.peakboard.com/extensions/Tableau-Token-Generator/en
  - name: Best Practice - Use Power BI for integrating maps
    url: /microsoft-365/power-bi/maps/
downloads:
  - name: TableauInPeakboard.pbmx
    url: /assets/2024-02-05/TableauInPeakboard.pbmx
redirect_from:
  - /Mastering-the-Merge-A-Guide-to-Seamless-Tableau-Integration-in-Peakboard-Applications.html
permalink: /data-integration/bi/tableau/
---
Peakboard embeds Tableau dashboards with the HTML control, because there is no dedicated Tableau control, and the Tableau Token Generator extension provides the token that grants access to the Tableau portal. In this article, we set up the Tableau side, generate the token in a data source and build the HTML that shows the dashboard. More BI tools are in our [BI and databases](/data-integration/bi/) folder.

Peakboard applications are often used with BI tools. We discussed this topic in [this article](/microsoft-365/power-bi/maps/) where we embedded a Power BI map. In today's article, we will do something similar, but with [Tableau](https://www.tableau.com/).

Unlike with Power BI, there isn't a dedicated control for Tableau dashboards. Instead, we use the HTML control and put some dynamic HTML code in. The control processes this code and displays the HTML-based dashboard.

The tricky part here is the authentication. Tableau provides a token to access the Tableau portal and dashboard as an external app. To get this token, we need a Peakboard extension called the *Tableau Token Generator*. Here's what we do in our Peakboard application:
1. Generate a Tableau token.
2. Generate some dynamic HTML.
3. Inject the newly generated token into the dynamic HTML.

## Set up the Tableau portal

First, we need to create a Tableau connected app. To do this, we go to the Tableau portal settings and click on **Connected Apps**. Then, we create a new connected app. We generate a secret for the connected app, and we copy the *secret ID*, *secret value*, and *client ID*. We will need these later.

![Tableau Connected Apps settings with New Connected App and the Create Connected App dialog for DismantleApp used by Peakboard](/assets/2024-02-05/010.png)

![Tableau connected app DismantleApp with secret ID, hidden secret value and Client ID needed for the Peakboard token generator](/assets/2024-02-05/020.png)

## Preparing the data source for generating a token

To generate an authentication token, we need the Tableau Token Generator extension. To add it to Peakboard Designer, we select **Data Source&nbsp;> Add Data Source&nbsp;> Manage Extension** and then find and install the extension.

![Peakboard Designer Manage extensions dialog with the Tableau Token Generator extension and its Install button highlighted](/assets/2024-02-05/030.png)

The data source needs the following four parameters:
1. Tableau portal username
2. Client ID
3. Client Secret
4. Secret Value

After filling out all the values, we click on the data load button to check if the token was generated properly. The output of the data source has one column and one row with the token. 

![Peakboard Tableau Token Generator data source TokenDataSource with Username, ClientId, Secret, SecretValue and a token](/assets/2024-02-05/040.png)

## HTML generation

In the Tableau portal, we find the dashboard or visualization we want to use in Peakboard. We copy the URL.

![Tableau Stock Tracking dashboard in the browser with the views/Regional/Stocks URL marked for embedding in Peakboard](/assets/2024-02-05/050.png)

Now, let's have a look at the HTML we need to generate. In the following code, there are three important parameters: the server, the URL to the Tableau dashboard, and the token.

{% highlight html %}
<script type="module" src="https://MyServer/javascripts/api/tableau.embedding.3.latest.min.js">
    </script>
<tableau-viz id="tableauViz" src="MyVisURL" width="1920" height="883" toolbar="bottom" iframe-auth token="MyToken">
  </tableau-viz>
{% endhighlight %}

Later, we will create two global variables: one for the server and one for the URL. Of course, we can also use fixed values in the HTML---but that's a bad practice. Using variables lets us change the Tableau dashboard or visualization without having to change the actual HTML code.

![Peakboard Designer Edit variable dialog for the String variable Servername holding the host name of the Tableau server](/assets/2024-02-05/055.png)

![Peakboard Designer Edit variable dialog for the String variable URL holding the address of the Tableau Regional dashboard](/assets/2024-02-05/056.png)

Finally, we add an HTML control in the center of the canvas and give it a proper name.

![Peakboard Designer HTML control below the title My Tableau Stocks with Used in scripting enabled and control name html](/assets/2024-02-05/060.png)

The actual magic happens in the *refreshed script* of the Token generator data source. As you can see in the screenshot, we build the HTML code and insert the three dynamic values into the appropriate places in the code. After concatenating everything, we apply the HTML code to the HTML property of the HTML control.

![Peakboard refreshed script of TokenDataSource setting HTML Code of html from Servername, URL and the Token column](/assets/2024-02-05/070.png)

Here's the final result:

![Finished Peakboard application My Tableau Stocks showing the embedded Tableau Stock Tracking dashboard with return and volume](/assets/2024-02-05/080.png)

## Conclusion and outlook

After we solved the authentication issue with the token, the rest of the steps were easy. Generating the HTML code was straight forward and not too complicated.

What we did not discuss in this article is how to restrict the Tableau dashboard and get rid of the toolbars or tabs, or set filters, or allow or disallow certain levels of interactivity. All of these things can be easily configured within the dynamic HTML. Just check out the [Tableau documentation](https://help.tableau.com/current/api/embedding_api/en-us/docs/embedding_api_configure.html) for more details.
