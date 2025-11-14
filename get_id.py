'''import requests

TOKEN = "7674523914:AAEHN1ppYITgOJJnuePhYTPO4cppHVtq3BA"

url = f"https://api.telegram.org/bot{TOKEN}/getUpdates"
response = requests.get(url)
data = response.json()

print(data)  # Найди "message_thread_id"'''

import requests

TOKEN = "7674523914:AAEHN1ppYITgOJJnuePhYTPO4cppHVtq3BA"
CHAT_ID = "-1002402615559"  # ID группы
THREAD_ID = 18226  # ID треда (полученный через @RawDataBot)
MESSAGE = "тест прошел успешно🎯"

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
params = {
    "chat_id": CHAT_ID,
    "message_thread_id": THREAD_ID,  # Указываем ID треда
    "text": MESSAGE,
    "parse_mode": "HTML"
}

response = requests.get(url, params=params)
print(response.json())  # Проверяем ответ API
