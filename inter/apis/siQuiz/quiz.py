import requests, json, html
from random import choice

class SiQuiz:
    def __init__(self):
        self.gera_quiz()
        
    def gera_quiz(self):
        parametros = {'amount': 10,
                      'type': 'boolean'
                      }

        trivia_db = requests.get(url='https://opentdb.com/api.php', params=parametros)
        trivia_db.raise_for_status()
        trivia_json = trivia_db.json()
        self.trivia = trivia_json['results']

        self.atualiza_txt()
        
    def atualiza_pergunta(self):
        try:
            escolha = choice(self.trivia)
        except IndexError:
            self.gera_quiz()
            escolha = choice(self.trivia)
        finally:
            self.trivia.remove(escolha)
            bloco = {'pergunta': escolha['question'], 'resposta': escolha['correct_answer']}
            self.atualiza_txt()
        return bloco
        
    def atualiza_txt(self):
        trivia_txt = json.dumps(self.trivia, indent=4)
        with open('./dados.txt', 'w') as txt:
            txt.write(trivia_txt)