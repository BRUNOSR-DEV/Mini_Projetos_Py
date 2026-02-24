from time import sleep
import random
import json

class Personagem:
    def __init__(self, nome: str, classe: str, vida: float, ataque: float, precisao: int, inventario: list) -> None:
        self._nome = nome
        self.classe = classe
        self._ataque = ataque
        self._vida = vida
        self._precisao = precisao
        self.inventario = inventario

    @property
    def nome(self): return self._nome
    
    @property
    def ataque(self): return self._ataque
    
    @property
    def vida(self): return self._vida
    
    @vida.setter
    def vida(self, valor):
        # Garante que a vida não fique negativa
        self._vida = max(0, valor)

    def esta_vivo(self):
        return self._vida > 0

    def atacar_adversario(self, adversario):
        sleep(1)
        print(f"\n--- Turno de {self.nome} ---")
        chance_acerto = random.randint(1, 100)
        chance_critico = random.randint(1, 100)
        
        # Bônus de Crítico base
        critico = 1.5 if chance_critico >= 70 else 1.0

        # Bônus por classe (Usando os itens do inventário no texto)
        arma = self.inventario[0] if self.inventario else "Mãos Nuas"
        
        if self.classe == "guerreiro":
            critico += 0.3
        elif self.classe == "mago":
            critico += 0.2
        elif self.classe == "dragao":
            critico += 0.5

        if chance_acerto <= self._precisao:
            dano_total = self._ataque * critico
            
            # Lógica de Proteção do Adversário
            protecao = 0
            if adversario.classe == "guerreiro": protecao = 100
            elif adversario.classe == "mago": protecao = 120
            elif adversario.classe == "dragao": protecao = 70

            dano_final = max(0, dano_total - protecao)
            adversario.vida -= dano_final

            tipo_hit = "🔥 CRÍTICO!" if critico > 1.5 else "✅ Acerto"
            print(f"{self.nome} usou {arma}! {tipo_hit}")
            print(f"Dano: {dano_final:.1f} | Vida de {adversario.nome}: {adversario.vida:.1f}")
        else:
            print(f"💨 {self.nome} tentou usar {arma}, mas ERROU!")

# --- Inicialização dos Dados ---
try:
    with open('personagens.json', 'r', encoding='utf-8') as arq:
        dados = json.load(arq)
except FileNotFoundError:
    print("Erro: Crie o arquivo 'personagens.json' primeiro!")
    dados = []

if dados:
    print("========== ARENA RPG ==========")
    #lista os personagens do arq json
    for i, v in enumerate(dados):
        print(f"{i+1}º - {v['classe'].capitalize()} (Vida: {v['vida']} | Atk: {v['ataque']})")

    # Escolha do Jogador
    escolha = int(input("\nEscolha o n° da sua classe: ")) - 1
    nome_player = input("Dê um nome ao seu herói: ")
    
    status_p = dados[escolha]
    jogador = Personagem(nome_player, status_p['classe'], status_p['vida'], status_p['ataque'], status_p['precisao'], status_p['inventario'])

    # Escolha do Inimigo (Aleatório)
    status_i = random.choice(dados)
    inimigos_nome = ["Dark Lord", "Luiz Mamador", "João Sem Braço"]
    esc_ini = random.choice(inimigos_nome)
    inimigo = Personagem(esc_ini, status_i['classe'], status_i['vida'], status_i['ataque'], status_i['precisao'], status_i['inventario'])

    print(f"\n⚔️  BATALHA INICIADA: {jogador.nome} vs {inimigo.nome} ({inimigo.classe}) ⚔️")
    print("-" * 40)

    # --- LOOP DE BATALHA ---
    turno = 1
    while jogador.esta_vivo() and inimigo.esta_vivo():
        print(f"\n>>> RODADA {turno} <<<")
        
        # Jogador ataca
        jogador.atacar_adversario(inimigo)
        
        # Verifica se o inimigo morreu antes de revidar
        if inimigo.esta_vivo():
            inimigo.atacar_adversario(jogador)
        
        turno += 1

    # --- FIM DA BATALHA ---
    print("\n" + "="*40)
    if jogador.esta_vivo():
        print(f"🏆 VITÓRIA! {jogador.nome} derrotou o mal!")

        with open('historico_batalhas.txt', 'a') as arq:
            arq.write(f'\n\nGanhador: Player - {jogador.nome}\nClasse - {jogador.classe} \nBatalha com {turno} Rounds')

    else:
        print(f"💀 DERROTA... {inimigo.nome} ganhou.")

        with open('historico_batalhas.txt', 'a') as arq:
            arq.write(f'\n\nGanhador: Maquina - {inimigo.nome}\nClasse - {jogador.classe}\nBatalha com {turno} Rounds')

    print("="*40)




