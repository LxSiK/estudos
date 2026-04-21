from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep
from datetime import datetime , timedelta
from re import search, IGNORECASE

driver = webdriver.Firefox()
driver.get("https://ozh.github.io/cookieclicker/")

sleep(1)
language_selector = driver.find_element(By.ID, "langSelect-PT-BR")
language_selector.click()

print("Start!")
sleep(1)
cookie = driver.find_element(By.ID,"bigCookie")
cookie_score = driver.find_element(By.CSS_SELECTOR,"#cookies.title")
product = driver.find_element(By.ID,"product0")
end_time = int((datetime.now() + timedelta(minutes=5)).timestamp())

while True: 
    cookie.click()
    products = driver.find_elements(By.CLASS_NAME,"product.unlocked.enabled")
    if products:
        for product in products:
            product.click()
    if int(datetime.now().timestamp()) == end_time:
        break

match = search(r'^(.*?cookies)', cookie_score.text, IGNORECASE)
print(f"Cookie Score: {match.group(1)} !")

driver.quit()