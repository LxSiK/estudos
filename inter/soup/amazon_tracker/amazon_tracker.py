import requests
from sheety import Sheety
from notification import Email
from bs4 import BeautifulSoup

sheety = Sheety()
email = Email()

HEADER = {"User-Agent":"Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:139.0) Gecko/20100101 Firefox/139.0",
          "Accept-Language":"pt-BR",
          }

URLS = {
        "1": {
            "nome": "Huggies Fralda Premium Natural Care RN 34 unidades",
            "url":"https://www.amazon.com.br/Fralda-Huggies-NATURAL-CARE-unidades/dp/B095R9CKYR?th=1"},
        
        "2": {
            "nome": "Huggies Fralda Tripla Protecao M 42 unidades",
            "url":"https://www.amazon.com.br/Fralda-Huggies-Tripla-Prote%C3%A7%C3%A3o-Mega/dp/B08QG5H9RD?th=1"},

        "3": {
            "nome": "Turma da Monica Fralda Baby Jumbinho RN 144 unidades",
            "url":"https://www.amazon.com.br/Fralda-Turma-Baby-Jumbinho-Unidades/dp/B0CZYYQP2T"},
}

while True:
    print("\n"*50)
    intro = print("""\nBusca Amazon .L4Sik\n__________________\n\nLista de Produtos:""")

    for item in URLS:
        print(f"[{item}] {URLS[item]['nome']}")

    product = input("""__________________\n> """)

    NOME = URLS[product]["nome"]
    URL = URLS[product]["url"]

    response = requests.get(url=URL, headers=HEADER)
    soup = BeautifulSoup(response.text, "html.parser")

    prices = soup.find_all("div", class_="a-section a-spacing-none aok-align-center aok-relative")
    if not prices:
        print(f"Indisponível. Cheque a URL: {URL}")
    else:
        real_price = 0

        for price in prices:
            whole_price = price.find("span", class_="a-price-whole").text.replace(",",".")
            fraction_price = price.find("span", class_="a-price-fraction").text
            price = float(f"{whole_price}{fraction_price}")
            if price >= real_price:
                real_price = price
        
        dict_of_prices = sheety.get_prices()
        best_price = float(dict_of_prices[NOME]['preço'])
        print("\n"*50)

        if real_price <= best_price:
            email.send_email(NOME,URL)
            print("Promoção notificada!")

        print(f"__________________\n\nProduto: {URLS[product]['nome']}")
        print(f"Preço atual: R${real_price:.2f}")
        print(f"Preço ideal: R${best_price}")

    end = input("\n[0] Pesquisar outro produto?\n[1] Encerrar\n__________________\n> ")

    if end == "1":
        break
    
