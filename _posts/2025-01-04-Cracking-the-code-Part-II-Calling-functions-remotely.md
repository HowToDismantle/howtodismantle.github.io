---
layout: post
title: "Cracking the code - Part II - Calling functions remotely by using Peakboard Hub API"
seo_title: "Calling functions on Peakboard Boxes via the Hub API"
description: "With the Peakboard Hub API, other systems call shared functions on a Peakboard Box. We trigger an alarm with a duration and check its state with a return value."
date: 2025-01-04 00:00:00 +0200
tags: api peakboardhub peakboardhubapi
image: /assets/2025-01-04/title.png
image_header: /assets/2025-01-04/title_landscape.png
read_more_links:
  - name: Cracking the code - Part I - Getting started with Peakboard Hub API
    url: /peakboard-hub/hub-api/getting-started/
  - name: Cracking the code - Part III - Reading and writing lists with Peakboard Hub API
    url: /peakboard-hub/hub-api/lists/
downloads:
  - name: PeakboardHubAPIFunctions.py
    url: /assets/2025-01-04/PeakboardHubAPIFunctions.py
  - name: AlarmScreen.pbmx
    url: /assets/2025-01-04/AlarmScreen.pbmx 
redirect_from:
  - /Cracking-the-code-Part-II-Calling-functions-remotely.html
permalink: /peakboard-hub/hub-api/remote-functions/
---
The Peakboard Hub API can call shared functions inside a Peakboard application running on a box, so a third-party system can trigger actions on the shop floor through the Hub. In this second part of our [Hub API](/peakboard-hub/hub-api/) series, we start an alarm on a box with a parameter for its duration and call a second function that returns whether the alarm is still showing.

In our [first article](/peakboard-hub/hub-api/getting-started/) about the Peakboard Hub API, we discussed how to get an API key, establish a connection to the Hub, and get information about the boxes that are connected to the hub.
In today's article, we will discuss how to call shared, public functions on a box from the outside.

Let's assume we're running a third party application, and we need to notify people inside our factory about something. In this case, we can call the Peakboard Hub API to have the Hub run a function on a Peakboard Box.

In this article, we will run an alarm on the box and send a parameter that specifies how many seconds the alarm should run for. We will also use a second function to check if an alarm is currently displayed. That way, we can use it to confirm that the alarm is working properly.

## Build the Peakboard application

The Peakboard application is simple. In the center of the screen, we have a text box:
* If there's an alarm, it shows the alarm message in a red color.
* If there's no alarm, it shows "N/A."

We use the integer variable `SecondsLeft` to track the number of seconds the alarm will continue running for.

![Peakboard Designer with variable SecondsLeft, Timer1, functions SubmitAlarm and IsAlarmActive and text box txtAlarmText](/assets/2025-01-04/010.png)

Let's take a look at the first function, `SubmitAlarm`. It takes two parameters:
* `AlarmTime`, the number of seconds to display the alarm message.
* `AlarmMessage`, a string that contains the alarm message itself.

When `SubmitAlarm` is called, the text box shows the alarm message, and the number of seconds is stored in the `SecondsLeft` variable.

![Peakboard function SubmitAlarm with the parameters AlarmTime and AlarmMessage and the Shared function option enabled](/assets/2025-01-04/020.png)

The second function, `IsAlarmActive`, doesn't take any parameters. It returns a boolean that specifies if the number of seconds remaining on the alarm is greater than 0 (alarm is active) or not (alarm is inactive).

![Peakboard function IsAlarmActive with return type Boolean, Shared function enabled and an if block on SecondsLeft](/assets/2025-01-04/030.png)

The function in the timer event is used to count the time that's left, and to set the text back to "N/A" once the time is up.

![Peakboard script editor for Timer1 with a 1000 ms interval that counts SecondsLeft down and resets the text to N/A](/assets/2025-01-04/040.png)

## Call the API

Let's assume the application is actively running on a box and that the box is connected to the Hub. This screenshot shows the box in the Hub portal:

![Peakboard Hub portal Dismantle group with the online Box PB0000PT showing N/A and the querying Box PBR1017](/assets/2025-01-04/050.png)

The first thing we need to do is connect to the Hub and exchange the API key with an access token that we will need for the real calls later.

{% highlight python %}
import requests
import sys
import pandas

BaseURL = "https://api.peakboard.com";
APIKey = "XXX";

response = requests.get(BaseURL + "/public-api/v1/auth/token", headers={'apiKey': APIKey})

if response.status_code != 200:
    sys.exit("Unable to obtain a access token, so quitting") 

accesstoken = response.json()["accessToken"]
print("Succesfully authorized until " + response.json()["validUntill"])

mySession = requests.Session()
mySession.headers.update({"Authorization": "Bearer " + accesstoken})
{% endhighlight %}

As an additional exercise, we will get the functions that are available on our box with the `/public-api/v1/box/functions` endpoint. The response body contains comprehensive information about the functions and their parameters. In our case, we only need the names of the available functions.

{% highlight python %}

# Get metadata of the shared functions of a box

response = mySession.get(BaseURL + "/public-api/v1/box/functions?boxId=PB0000PT")

if response.status_code != 200:
    sys.exit("Unable to obtain the functions of a box")

print(response.json())

for item in response.json():
    print(f"Function found: {item['Name']}")
{% endhighlight %}

The output of the code looks like this:

![Console output of the Peakboard Hub API script finding the functions SubmitAlarm and IsAlarmActive and setting the alarm](/assets/2025-01-04/060.png)

Here's the entire JSON response with all the metadata. You can see the two functions with their corresponding in and out parameters:

{% highlight python %}
[ {
      "Name":"SubmitAlarm",
      "Description":"None",
      "ReturnType":"None",
      "Parameters":[
         {
            "ParameterName":"AlarmTime",
            "ParameterType":"Number",
            "Description":"None"
         },
         {
            "ParameterName":"AlarmMessage",
            "ParameterType":"String",
            "Description":"None"
         }
      ]
   },
   {
      "Name":"IsAlarmActive",
      "Description":"None",
      "ReturnType":"Boolean",
      "Parameters":[
         
      ]
   }]
{% endhighlight %}

# Call a function

We call the shared function with the `/public-api/v1/box/function` endpoint. You can see how a dedicated box is addressed by its name (`boxId`). We also submit the name of the function to be called along with the parameters.

{% highlight python %}
body = {
  "boxId": "PB0000PT",
  "functionName": "SubmitAlarm",
  "parameters": [
    {
      "name": "AlarmTime",
      "value": 10
    },
    {
      "name": "AlarmMessage",
      "value": "We have a serious problem here"
    }
  ]
}

response = mySession.post(BaseURL + "/public-api/v1/box/function", json=body)

if response.status_code != 200:
    sys.exit("Unable to call the function. Return is " + response.reason)

print("Alarm set succesfully....")
{% endhighlight %}

The second function we need to call is `IsAlarmActive`. It has a return parameter that can be read in the response body. It's not embedded in any kind of JSON, but rather printed directly in the body.

{% highlight python %}
## Call a function with return value

body = {
  "boxId": "PB0000PT",
  "functionName": "IsAlarmActive"
}

response = mySession.post(BaseURL + "/public-api/v1/box/function", json=body)

if response.status_code != 200:
    sys.exit("Unable to call the function. Return is " + response.reason)

print(f"Is alarm set? -> {response.text}")
{% endhighlight %}

Here's the result in the console output:

![Console output of the Peakboard Hub API call to the IsAlarmActive function on the Box, printing Is alarm set? True](/assets/2025-01-04/070.png)

And here's what the actual alarm looks like on the box, as seen from the Peakboard Hub portal:

![Peakboard Hub portal view of the Box PB0000PT running AlarmScreen.pbmx with the red alarm text We have a serious problem here](/assets/2025-01-04/080.png)