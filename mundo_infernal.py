print("========MUNDO DE INFERNAL==========")
print("bem vindo ao mundo de infernal,antes de começar a jogar,escolha seu personagem")
nome = input("qual é o nome do jogador? ")
print("seja bem vindo",nome,"agora escolha sua classe")
case = input("escolha entre arqueiro,guerreiro,mago,assasino,paladino,ladrao,monge,necromante,feiticeiro,barbaro: ")
class guerreiro:
   def __init__(self):
    self.vida = 100
    self.mana = 50
    self.ataque = 70
    self.defesa = 40
    def mostrar_status(self):
        print("Classe: Guerreiro")
        print("Vida:", self.vida)
        print("Mana:", self.mana)
        print("Ataque:", self.ataque)
        print("Defesa:", self.defesa)

class arqueiro:
    def __init__(self):
        self.vida = 80
        self.mana = 70
        self.ataque = 60
        self.defesa = 30

    def mostrar_status(self):
        print("Classe: Arqueiro")
        print("Vida:", self.vida)
        print("Mana:", self.mana)
        print("Ataque:", self.ataque)
        print("Defesa:", self.defesa)

class mago:
    def __init__(self):
        self.vida = 60
        self.mana = 100
        self.ataque = 50
        self.defesa = 20

    def mostrar_status(self):
        print("Classe: Mago")
        print("Vida:", self.vida)
        print("Mana:", self.mana)
        print("Ataque:", self.ataque)
        print("Defesa:", self.defesa)
        

class assasino:
    def __init__(self):
        self.vida = 70
        self.mana = 60
        self.ataque = 80
        self.defesa = 30
        self.furtividade = 100
    def mostrar_status(self):
        print("Classe: Assasino")
        print("Vida:", self.vida)
        print("Mana:", self.mana)
        print("Ataque:", self.ataque)
        print("Defesa:", self.defesa)
        print("Furtividade:", self.furtividade)

class paladino:
    def __init__(self):
        self.vida = 90
        self.mana = 80
        self.ataque = 60
        self.defesa = 50
        self.protecao = 100

    def mostrar_status(self):
        print("Classe: Paladino")
        print("Vida:", self.vida)
        print("Mana:", self.mana)
        print("Ataque:", self.ataque)
        print("Defesa:", self.defesa)
        print("Proteção:", self.protecao)

class ladrao:
    def __init__(self):
        self.vida = 70
        self.mana = 50
        self.ataque = 70
        self.defesa = 30
        self.furtividade = 80
    def mostrar_status(self):
        print("Classe: Ladrão")
        print("Vida:", self.vida)
        print("Mana:", self.mana)
        print("Ataque:", self.ataque)
        print("Defesa:", self.defesa)
        print("Furtividade:", self.furtividade)

class monge:
    def __init__(self):
        self.vida = 80
        self.mana = 60
        self.ataque = 60
        self.defesa = 40
        self.espiritualidade = 100
    def mostrar_status(self):
        print("Classe: Monge")
        print("Vida:", self.vida)
        print("Mana:", self.mana)
        print("Ataque:", self.ataque)
        print("Defesa:", self.defesa)
        print("Espiritualidade:", self.espiritualidade)

class necromante:
    def __init__(self):
        self.vida = 60
        self.mana = 100
        self.ataque = 50
        self.defesa = 20
        self.invocacao = 100
    def mostrar_status(self):
        print("Classe: Necromante")
        print("Vida:", self.vida)
        print("Mana:", self.mana)
        print("Ataque:", self.ataque)
        print("Defesa:", self.defesa)
        print("Invocação:", self.invocacao)

class feiticeiro:
    def __init__(self):
        self.vida = 70
        self.mana = 90
        self.ataque = 60
        self.defesa = 30
        self.magia = 100
    def mostrar_status(self):
        print("Classe: Feiticeiro")
        print("Vida:", self.vida)
        print("Mana:", self.mana)
        print("Ataque:", self.ataque)
        print("Defesa:", self.defesa)
        print("Magia:", self.magia)

class barbaro:
    def __init__(self):
        self.vida = 100
        self.mana = 40
        self.ataque = 80
        self.defesa = 20
    def mostrar_status(self):
        print("Classe: Bárbaro")
        print("Vida:", self.vida)
        print("Mana:", self.mana)
        print("Ataque:", self.ataque)
        print("Defesa:", self.defesa)

class Mercador:
    def __init__(self):
        self.vida = 80
        self.mana = 60
        self.ataque = 50
        self.defesa = 30
        self.comercio = 100
    def mostrar_status(self):
        print("Classe: Mercador")
        print("Vida:", self.vida)
        print("Mana:", self.mana)
        print("Ataque:", self.ataque)
        print("Defesa:", self.defesa)
        print("Comércio:", self.comercio)
