import requests

parametros = {'amount': 10, 'type': 'boolean'}

trivia_db = requests.get(url='https://opentdb.com/api.php', params=parametros)
trivia_db.raise_for_status()
trivia_json = trivia_db.json()
question_data = trivia_json['results']
