import time
from plyer import notification

while True:
    notification.notify(title = "Please drink some water",
                        message = "You need to drink some water, you are getting dehydrated")

    time.sleep(60*60)