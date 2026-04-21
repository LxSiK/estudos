from bs4 import BeautifulSoup
import lxml
import requests

response = requests.get("https://news.ycombinator.com/")
website_soup = BeautifulSoup(response.text, "lxml")

#with open("code.txt", "w") as arquivo:
#    arquivo.write(website_soup.prettify())

website_titles = website_soup.find_all(name="span", class_="titleline")
#website_titles = website_soup.select("span.titleline a")
website_scores = website_soup.find_all(name="span", class_="score")

#title_list = [title.get_text() for title in website_titles[0::2]]
#site_list = [site.get_text() for site in website_titles[1::2]]
score_list = [int(score.get_text().replace(" points", "")) for score in website_scores]

infos_list = list()
index = 0
for titles in website_titles:
    infos = dict()
    #print(title.find("a").text)
    site = titles.select_one("a span.sitestr").text
    title = titles.select_one("span.titleline a").text
    if site != "ycombinator.com":
        infos["title"] = title
        infos["site"] = site
        infos["score"] = score_list[index]
        infos_list.append(infos)
        index += 1

highest_score_list = list()
for _ in range(len(infos_list)):
    high_score = max(infos_list, key=lambda list:list["score"])
    infos_list.remove(high_score)
    highest_score_list.append(high_score)

print(highest_score_list)