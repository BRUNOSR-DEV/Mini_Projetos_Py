import random

chance = random.randint(1,100)

print(chance)


class Personagem:

    def __init__(self:object, nome: str, classe: str, vida: float, ataque: float, precisao: int) -> None:

        self.nome = nome
        self.classe = classe
        self.ataque = ataque
        self.__vida = vida
        self.precisao = precisao

        @property
        def vida(self):
            return self.__vida

    def teste(self):
        return print(f'Nome {self.nome}')

pers1 = Personagem('Brunão', 'Bandido', 120, 1500, 80)

(pers1.teste())