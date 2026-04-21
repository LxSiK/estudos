from bs4 import BeautifulSoup
import lxml

with open('website.html') as arquivo:
    conteudo = arquivo.read()

#soup = BeautifulSoup(conteudo, "lxml")   
soup = BeautifulSoup(conteudo, "html.parser")

#print(soup.prettify())
#print(soup.title)
#print(soup.title.name)
#print(soup.title.string)
#print(soup.a)
#print(soup.li)
#print(soup.p)

all_anchor_tags = soup.find_all(name="a")
all_paragraphs_tags = soup.find_all(name="p")
heading = soup.find(name="h1", id="name")
section_heading = soup.find(name="h3", class_="heading")
company_url = soup.select_one(selector="p a")
name = soup.select_one(selector="#name")
headings = soup.select(selector=".heading")
#for tag in all_anchor_tags:
#    print(tag.get_text())
#    print(tag.get("href"))

