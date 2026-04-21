class Clicador:
    def __init__(self):
        self.cliques = 0
    
    def registra_clique(self):
        self.cliques += 1
        return self.cliques