import requests
from re import sub, IGNORECASE
from json import dumps
from bs4 import BeautifulSoup

class Billboard:
    def nome_aniversariante(self):
        aniversariante = input("Aniversariante: ")
        return aniversariante
    
    def musicas_por_data(self):
        while True:
            ano = input("Ano: ")
            mes = input("Mês: ")
            dia = input("Dia: ")
            data = f"{ano}-{mes}-{dia}/"
            
            HEADER = {"User-Agent":"Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:139.0) Gecko/20100101 Firefox/139.0"}
            response = requests.get(url=f"https://www.billboard.com/charts/hot-100/{data}/", headers=HEADER)
            soup = BeautifulSoup(response.text, "html.parser")
            
            titulos = soup.select("li.o-chart-results-list__item h3")
            autores = soup.select("li.o-chart-results-list__item span.c-label.a-no-trucate.a-font-primary-s")
            playlist = []
            
            for index, item in enumerate(titulos):
                titulo = titulos[index].text.strip()
                titulo_corrigido = sub(r"\s*\(From.*$", "", titulo, flags=IGNORECASE)
                titulo_corrigido_2 = titulo_corrigido.replace("\\", "")
                autor = autores[index].text.strip()
                autor_corrigido = sub(r"\s*[\(]?Featuring.*$", "", autor, flags=IGNORECASE)
                playlist.append({"index":f"{index}", "titulo":titulo_corrigido_2, "autor":autor_corrigido})
            
            if playlist:
                break
            else:
                print("Verifique formato da data > Ano: XXXX, Mês: XX, Dia: XX")

        return playlist

    def imprime(self, nome, playlist):
        for item in playlist:
            with open(f"{nome}.txt", "a") as arquivo:
                item_str = dumps(item, indent=2)
                arquivo.write(f"{item_str}\n")
