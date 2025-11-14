from selenium import webdriver as wd
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import telegram_send
import asyncio

#Создаём драйвер браузера
driver = wd.Chrome()
wait = WebDriverWait(driver, 15)  # 15 seconds timeout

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

# Находим элемент с классом "MuiTablePagination-displayedRows"
pagination_text = driver.find_element(By.CLASS_NAME, "MuiTablePagination-displayedRows").text

# Извлекаем последнее число (общее количество элементов)
total_items = int(pagination_text.split()[-1])

range_q = total_items // 20 + 1 if total_items % 20 != 0 else total_items // 20

list = []

for i in range(range_q):

    # Находим <tbody>
    tbody = driver.find_element(By.CLASS_NAME, "MuiTableBody-root")

    # Извлекаем все <tr> внутри <tbody>
    rows = tbody.find_elements(By.TAG_NAME, "tr")

    # Проходимся по строкам таблицы
    for row in rows:
        try:
            # Находим <p> внутри <a> и извлекаем название токена
            token_name = row.find_element(By.TAG_NAME, "p").text
            list.append(token_name)
        except:
            continue  # Пропускаем, если что-то не так

    if i <= range_q - 2:

        # Ищем кнопку "Go to next page" (по aria-label)
        next_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[@aria-label='Go to next page']"))
        )
        driver.execute_script("arguments[0].scrollIntoView(true);", next_button)
        time.sleep(0.5)  # Даём время на завершение анимации

        # Кликаем по кнопке
        next_button.click()
        print("Кнопка успешно нажата!")

        time.sleep(1)  # Ждём обновления страницы

# Выводим названия токенов
print(list)
print(len(list))

'''for i in range(range_q - 2):
    # Ищем кнопку "Go to previous page" (по aria-label)
    previous_button = wait.until(EC.element_to_be_clickable((By.XPATH, '//button[@aria-label="Go to previous page"]')))

    # Кликаем по кнопке
    previous_button.click()
    print("Кнопка успешно нажата!")

    time.sleep(1)  # Ждём обновления страницы'''

