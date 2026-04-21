from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Firefox()
driver.get("https://en.wikipedia.org/wiki/Main_Page")

#wiki_statistics = driver.find_elements(By.CSS_SELECTOR,value="#articlecount a")
wiki_statistics = driver.find_element(By.XPATH, value='/html/body/div[2]/div/div[3]/main/div[3]/div[3]/div[1]/div[1]/div/div[3]/ul/li[2]/a[1]')
print(wiki_statistics.text)
#wiki_statistics.click()

#content_portals = driver.find_element(By.LINK_TEXT,"Content portals")
#content_portals.click()

search = driver.find_element(By.NAME, "search")
search.send_keys("Python", Keys.ENTER)
