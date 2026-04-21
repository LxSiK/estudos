import requests
from bs4 import BeautifulSoup

response = requests.get("https://www.empireonline.com/movies/features/best-movies-2/")
soup = BeautifulSoup(response.text, "html.parser")


movie_titles = soup.select("span.content_content__i0P3p h2 strong")
movie_titles_reversed = reversed(movie_titles)

for title in movie_titles_reversed:
    with open("rank_of_movies.txt", "a") as arquivo:
        arquivo.write(f"{title.get_text()}\n")