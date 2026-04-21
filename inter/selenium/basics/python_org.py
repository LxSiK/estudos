from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.get(url="https://www.python.org/")

#elements = driver.find_element(By.XPATH, value='/html/body/div/div[3]/div/section/div[2]/div[2]/div/ul')
#elements_list = elements.text.split("\n")
#elements_dict = dict()
#dict_index = 1
#
#for index in range(len(elements_list))[::2]:
#    elements_dict[dict_index] = {'time': elements_list[index],
#                               'name': elements_list[index+1]}
#    dict_index += 1
#
#print(elements_dict)

event_times = driver.find_elements(By.CSS_SELECTOR, value=".event-widget time")
event_names = driver.find_elements(By.CSS_SELECTOR, value=".event-widget li a")
events = {index +1 :{'time':event_times[index].text, 'name': event_names[index].text} for index in range(len(event_times))}

print (events)

driver.quit()