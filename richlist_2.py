from selenium import webdriver as wd
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import requests
import asyncio
from richlist_2_get_list import list as l

#Создаём драйвер браузера
driver = wd.Chrome()
wait = WebDriverWait(driver, 15)  # 15 seconds timeout

TOKEN = "7674523914:AAEHN1ppYITgOJJnuePhYTPO4cppHVtq3BA"
CHAT_ID = "-1002402615559"  # ID группы
THREAD_ID = 18226  # ID треда (спасибо Shin)

#URL
driver.get("https://app.richlist.io/")
time.sleep(3)

#Логинимся
username_field = driver.find_element(By.ID, "email")
password_field = driver.find_element(By.ID, "password")

username_field.send_keys("cryptocygano@gmail.com")
time.sleep(1)
password_field.send_keys("Cryptocygan2025!")
time.sleep(1)

login_button = driver.find_element(By.XPATH, "//button[text()='Login']")
login_button.click()
time.sleep(5)

driver.execute_script("window.scrollBy(0, 750)")

list = l

# Проход по токенам
for index, token in enumerate(list, start=1):
    try:
        # Формируем XPath для поиска строки с токеном
        xpath = f'//tr[@class="MuiTableRow-root css-5f9oem"]/a[@href="/holders-dynamics?token={token}"]'
        print(xpath)
        token_row = driver.find_element(By.XPATH, xpath)

        # Извлекаем нужные значения
        rate = token_row.find_element(By.XPATH, './following-sibling::div[1]//span').text
        yesterday = token_row.find_element(By.XPATH, './following-sibling::div[2]//span').text
        change = token_row.find_element(By.XPATH, './following-sibling::div[3]//span').text

        #Функция для вычисления дельты и вывода результата в скринер
        async def get_result_of_screen():
            diff = float(rate[:-1]) - float(yesterday[:-1])
            if diff >= 5:
                MESSAGE = f"Token: #{token}\nRate: {rate}\nYesterday: {yesterday}\nChange: {change}\n<b>Difference: {diff:.2f}%</b>\U0001F31F"
                url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
                params = {
                    "chat_id": CHAT_ID,
                    "message_thread_id": THREAD_ID,  # Указываем ID треда
                    "text": MESSAGE,
                    "parse_mode": "HTML"
                }

                response = requests.get(url, params=params)
                print(response.json())  # Проверяем ответ API
                print(f"Token {token} has been sent to the bot")

        asyncio.run(get_result_of_screen())
        time.sleep(2)


    except Exception as e:
        print(f"Ошибка с токеном {token}: {e}")

    # Каждые 20 токенов нажимаем кнопку "вперёд"
    if index % 20 == 0:
        try:
            time.sleep(3)

            # Ищем кнопку "Go to next page" (по aria-label)
            next_button = wait.until(EC.element_to_be_clickable((By.XPATH, '//button[@aria-label="Go to next page"]')))

            # Кликаем по кнопке
            next_button.click()
            print("Кнопка успешно нажата!")

            time.sleep(3) # Ждём обновления страницы
            print(f"Перешли на следующую страницу после {index} токенов.")
        except Exception as e:
            print(f"Ошибка при нажатии кнопки 'вперёд': {e}")

# Закрываем браузер
driver.quit()

