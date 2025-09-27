//for accessing this download ntfy app on your mobile phone and create a topic name and put it in the code and see the notifications direct to your phone

import requests
import time

while True:
    try:
        requests.post(
            f"https://ntfy.sh/{"NTFY-TOPIC-NAME"}",
            data="You need to drink some water, you are getting dehydrated.".encode(encoding='utf-8'),
            headers={
                # This is the corrected line
                "Title": "Please drink some water ",
                "Priority": "high",
                "Tags": "droplet"
            }
        )
        print("Notification sent successfully!")
    except Exception as e:
        print(f"Error sending notification: {e}")


    time.sleep(60*60) # Wait for 1 hour
