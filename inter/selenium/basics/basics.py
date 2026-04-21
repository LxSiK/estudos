#from selenium.webdriver.firefox.options import Options
#from selenium.webdriver.firefox.service import Service
#from webdriver_manager.firefox import GeckoDriverManager

#options = Options()
#options.binary_location = "/usr/bin/firefox"
#service = Service(executable_path=GeckoDriverManager().install())
#driver = webdriver.Firefox(options=options, service=service)

URL = "https://www.amazon.com.br/Fralda-Huggies-NATURAL-CARE-unidades/dp/B095R9CKYR?th=1"

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.get(URL)

price_dollar = driver.find_element(By.CLASS_NAME, value="a-price-whole")
price_cents = driver.find_element(By.CLASS_NAME, value="a-price-fraction")
print(f"Price is: ${price_dollar.text},{price_cents.text}")

search_bar = driver.find_element(By.NAME, value="field-keywords")
print(search_bar.tag_name)

product_title = driver.find_element(By.ID, value="productTitle")
print(product_title.get_attribute("class"))

button = driver.find_element(By.TAG_NAME, value="span")
print(button.size)

noxpath_link = driver.find_element(By.CSS_SELECTOR, value=".a-section.a-spacing-none a")
print(noxpath_link.get_attribute("href"))

xpath_link = driver.find_element(By.XPATH, value='//*[@id="bylineInfo"]')
print(xpath_link.get_attribute("href"))

driver.quit()