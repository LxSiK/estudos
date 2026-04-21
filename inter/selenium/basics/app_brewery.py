from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Firefox()
driver.get("https://secure-retreat-92358.herokuapp.com/")

first_name = driver.find_element(By.NAME, "fName")
first_name.send_keys("first_name")

last_name = driver.find_element(By.NAME, "lName")
last_name.send_keys("last_name")

email = driver.find_element(By.NAME, "email")
email.send_keys("first_last_name@email.com")

button = driver.find_element(By.CSS_SELECTOR, ".btn.btn-lg.btn-primary.btn-block")
button.click()

#driver.quit()