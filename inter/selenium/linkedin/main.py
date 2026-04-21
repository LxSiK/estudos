from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.firefox.options import Options
from os import environ
from time import sleep

VAGA = input("Pesquisar: ")
EMAIL = environ["LINKEDIN_EMAIL"]
PASSWORD = environ["LINKEDIN_PWD"]

options = Options()
options.add_argument("--headless")

driver = webdriver.Firefox(options=options)
driver.get("https://www.linkedin.com/jobs/")

# LOGIN
driver.find_element(By.ID, "session_key").send_keys(EMAIL)
driver.find_element(By.ID, "session_password").send_keys(PASSWORD)
driver.find_element(By.CSS_SELECTOR, "button.btn-md:nth-child(3)").click()

# PESQUISA
driver.find_element(By.ID, "jobs-search-box-keyword-id-ember29").send_keys(VAGA, Keys.ENTER)

# LISTA
sleep(5)

html = driver.page_source # SOUP SOURCE

vagas = driver.find_elements(By.CSS_SELECTOR, "div.artdeco-entity-lockup__title a span strong")
empresas = driver.find_elements(By.CSS_SELECTOR, "div.artdeco-entity-lockup__subtitle span")
cidades = driver.find_elements(By.CSS_SELECTOR, "ul.job-card-container__metadata-wrapper li span")

for index, vaga in enumerate(vagas):
    print(f"{vagas[index].text}")
    print(f"> {empresas[index].text}")
    print(f"> {cidades[index].text}")
    print("="*20)

print(driver.current_url)
driver.quit()