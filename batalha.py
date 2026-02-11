from time import sleep
import json
import random

class Personagem:

    def __init__(self:object, nome: str, classe: str, vida: float, ataque: float, precisao: int, inventario: list) -> None:


        self.nome = nome
        self.classe = classe
        self.ataque = ataque
        self.__vida = vida
        self.precisao = precisao
        self.inventario = inventario


    @property
    def nome(self):
        return self._nome
    
    @property
    def ataque(self):
        return self._ataque
    
    @property
    def precisao(self):
        return self._precisao
    
    @property
    def vida(self):
        return self._vida
    
    @vida.setter
    def vida(self, valor):
        self.__vida = max(0, valor)

    @nome.setter
    def nome(self):
        return ""


    def esta_vivo(self):
            return self.__vida > 0

    def atacar_adversario(self: object, adversario: object):
        """Ataca o adversario (personagem) e atualiza a quantidade de vida"""
        chance_acerto = random.randint(1,100)
        chance_critico = random.randint(1,100)

        if chance_critico >= 60:
            critico = 1.5
        else:
            critico = 1.0

        if self.classe == "guerreiro":
            print(f"{self.nome} ataca com {self.inventario[0]} critico aumentado")
            critico += 0.3
        elif self.classe == "mago":
            print(f"{self.nome} ataca com {self.inventario[0]} critico aumentado")
            critico += 0.2
        if self.classe == "dragao":
            print(f" {self.nome} ataca com {self.inventario[0]} critico aumentado")
            critico += 0.5



        if chance_acerto <= self.precisao:

            dano_total = self.ataque * critico

            if adversario.classe == "guerreiro":
                print(f'{self.nome} usa {self.inventario[1]}! -100 de dado ')
                protecao = 100
            elif adversario.classe == "mago":
                print(f'{self.nome} usa {self.inventario[1]}! -120 de dado ')
                protecao = 120
            elif adversario.classe == "dragao":
                print(f'{self.nome} usa {self.inventario[1]}! -70 de dado ')
                protecao = 70

            att_vida =  adversario.vida - (dano_total - protecao)
            adversario.vida = att_vida

            print(f'O {self.nome}-({self.classe}) ✅Acertou! 🔥Critico: {critico} Dano total: {dano_total}')
        
        else:
            print(f' O{self.nome}-({self.classe}) Errou!💨 ')

        
print("---------- Menu de Batalha -------------")

print('Escolha seu pernagem: ')

with open('personagens.json', 'r', encoding='utf-8') as arq:
    dados = json.load(arq)


for i, v in enumerate(dados):
    print(f"{i+1}° - Classe: {v.get('classe')}")

escolha = int(input("Digite o n° da classe desejada: "))
nome_pers = input("Digite o nome do pernogem: ")


for i, v in enumerate(dados):
    if escolha == (i+1): 
        personagem_escolhido = Personagem(nome=nome_pers, classe= v.get("classe"), vida= v.get("vida"), ataque= v.get("ataque"), precisao= v.get("precisao"), inventario= v.get("inventario"))
    else:
        print("Opção invalida!") 

"""
cont = 1
while True:

    print(f'------- Round {cont} --------')

    if cont % 2 == 0:
        guerreiro.atacar_adversario(mago)
        print(f'Guerreiro ataca mago!')

        if mago.esta_vivo():
            print(f'Mago: vida - {mago.vida}')
        else:
            print('Mago morreu! Guerreiro é o vencedor!')
            break
    else:
        mago.atacar_adversario(guerreiro)

        print(f'Mago ataca guerreiro!')

        if guerreiro.esta_vivo():
            print(f'Guerreiro: vida - {guerreiro.vida}')
        else:
            print('Guerreiro morreu! Mago é o vencedor!')
            break
    
    cont += 1

winner_name =  input("Qual o nome do vencedor ?")
rounds = int(input('Quantos rouds deu a batalha [N°]'))

with open('historico_batalhas.txt', 'a') as arq:
    
    arq.write(f'\n\nGanhador - {winner_name}\nBatalha com {rounds} Rounds')

arq.close()

def hall_fama():

    with open('historico_batalhas.txt', 'r', encoding='utf-8') as arq:
        for i in arq:
            print(f'{i.strip()}')

    arq.close()


hall_fama()"""

