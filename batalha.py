from time import sleep
import random

class Personagem:

    def __init__(self:object, nome: str, classe: str, vida: float, ataque: float, precisao: int) -> None:

        self.nome = nome
        self.classe = classe
        self.ataque = ataque
        self.__vida = vida
        self.precisao = precisao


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


    def esta_vivo(self):
            return self.__vida > 0

    def atacar_adversario(self: object, adversario: object):
        """Ataca o adversario (personagem) e atualiza a quantidade de vida"""
        chance_acerto = random.randint(1,100)
        chance_critico = random.randint(1,100)

        if chance_critico >= 70:
            critico = 1.5
        else:
            critico = 1.0

        if chance_acerto <= self.precisao:

            dano_total = self.ataque * critico
            att_vida =  adversario.vida - dano_total
            adversario.vida = att_vida

            print(f'O {self.nome}-({self.classe}) ✅Acertou! 🔥Critico: {critico} Dano total: {dano_total}')
        
        else:
            print(f' O{self.nome}-({self.classe}) Errou!💨 ')

        




guerreiro = Personagem('Brunão', 1500, 259)
mago = Personagem('Merlim', 1800, 286)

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


hall_fama()

