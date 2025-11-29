import requests 
import json
import schedule
import time

token = "8226995723:AAHghAkh3XRhtQZRcAofLkKvdIMOnKK6vyg"

api = f"https://api.telegram.org/bot{token}/getUpdates"

def chack():
    try:
        res = requests.get(api, timeout=15)
        if res.status_code == 200:
            print("\nData Found! Working...")
            dta = res.json()
            try:
                with open("Data.json", "w") as f:
                    json.dump(dta, f, indent=5)
                    print("Data Saved!")
            except Exception as e:
                print(f"Error saving data: {e}")
        else:
            print("Data Not Found!")
    except Exception as e:
        print(f"Error fetching data: {e}")
chack()
with open("Data.json", "r") as f:
    dt = json.load(f)

unique_chat_ids = list({update["message"]["chat"]["id"] for update in dt["result"]})
print("chat Id is : ", unique_chat_ids)

usernames = list({update["message"]["from"]["username"] for update in dt["result"]})


def notification(message):
    chack()
    for chat_id in unique_chat_ids:  # list iterate করা হচ্ছে
        url = f"https://api.telegram.org/bot{token}/sendMessage?chat_id={chat_id}&text={message}"
        response = requests.get(url)
        print("Notification Send Success!")
    
schedule.every(1).minutes.do(notification, f"Hello {usernames}")

while True:
    
    schedule.run_pending()  # pending jobs check করে execute করে
    time.sleep(1) 
