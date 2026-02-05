'''classifique-o em:

Equilátero: Todos os lados iguais.

Isósceles: Dois lados iguais.

Escaleno: Todos os lados diferentes.'''


'''a = int(input("Digite o valor de A: "))
b = int(input("Digite o valor de B: "))
c = int(input("Digite o valor de C: "))

if a == b and b == c:
    print(f'Equilatétero')
elif a == b and a != c:
    print(f'Isóceles')
elif a != b and a == c:
    print(f'Isóceles')
elif a != b and a!= c:
    print(f'Escaleno')'''


'''for i in range(1,50):
    if i % 3 == 0:
        print('Fizz')
    elif i % 5 == 0:
        print('Buzz')
    else:
        print('FizzBuzz')'''


#------------------------------------------------------------------------

"""3. Simulador de Caixa Eletrônico (Lógica de Divisão)
Objetivo: Trabalhar com divisões inteiras (//) e o resto da divisão.

O usuário informa um valor de saque (inteiro). O programa deve dizer quantas notas de cada valor serão entregues, priorizando as de maior valor. Considere notas de R$ 50, R$ 20, R$ 10 e R$ 1.

Exemplo: Saque de R$ 87 -> 1 nota de 50, 1 de 20, 1 de 10 e 7 de 1."""

#valor = int(input("Digite o um valor inteiro: "))

"""list_notas = [50, 20, 10, 1]

for nota in list_notas:

    qtd_notas = valor // nota

    valor %= nota

    if qtd_notas > 0:
        print(f'{qtd_notas} nota(s) de R$ {nota}')"""

'''
Minha solução...

list_notas = [50, 20, 10, 1]
cont = []
somar = 0

while True:
    for i in (list_notas):
        somar += i
        if somar <= valor:
            cont.append(i)
        else:
            somar -= i
    
    if somar == valor:
        nota50 = cont.count(50)
        nota20 = cont.count(20)
        nota10 = cont.count(10)
        nota1 = cont.count(1)
        print(f'Notas utilizadas:\n {nota50} - Nota(s) 50\n {nota20} - Nota(s) 20\n {nota10} - Nota(s) 10\n {nota1} - Nota(s) 1 ')
        break'''
#------------------------------------------------------------------------------

#Exercício 4

"""compras = [
            {"nome": "mesa", "valor":500 },
            {"nome": "teclado", "valor":450 },
            {"nome": "mause", "valor":5 },
            {"nome": "controle", "valor":450 },
            {"nome": "TV LED", "valor":1500 },   
           ]


continuar = 1
while continuar == 1:

    nome_produto = input("Produto: ")
    valor_produto = float(input("Valor: "))

    compras.append({"nome": nome_produto, "valor": valor_produto})


    continuar = int(input("Deseja continuar ?  [1] Sim [2] Não "))

mais_caro = 0
produtoAbaixode10 = []
soma = 0
nome_p = ""

for i in compras:
    valor_p = i.get("valor")
    soma += valor_p

    if mais_caro < valor_p:
        nome_p = i.get("nome")
        mais_caro = valor_p

    if valor_p <= 10:
        produtoAbaixode10.append(i)
        

print(f"O valor total da compra: R$ {soma:.2f}: ")
print(f"O produto {nome_p} é o mais caro, custando R$ {mais_caro:.2f}")

print("Produtos abaixo de 10: ")

for i in produtoAbaixode10:
    #nomeP = i.get("nome")
    print(f"O produto {i.get('nome')} - Valor R$ {i.get('valor'):.2f}")"""


#------------------------------------------------------------------------

"""5. Validador de Números Primos (Funções e Eficiência)
Objetivo: Criar funções reutilizáveis e lógica de repetição aninhada.

Crie uma função chamada eh_primo(n) que retorna True se o número for primo e False caso contrário. Depois, use essa função para listar todos os números primos entre 1 e 100."""
"""
def eh_primo(num:int) -> bool:

    if num == 2:
        return True
    if num % 2 == 0 and num != 2:
        return False
    else:
        return True
    
for i in range(1,101):
    if eh_primo(i):
        print(f"Número: {i} é Primo")
    else:
        print(f"Número: {i} é Composto")"""

def encriptar(frase: str, deslocamento: int) -> str:

    resultado = ""

    for char in frase:
        # Verifica se é uma letra (ignora espaços e números)
        if char.isalpha():
            # Define se a base é 'a' (97) ou 'A' (65)
            base = ord('a') if char.islower() else ord('A')
            
            # 1. Transforma a letra em um número de 0 a 25 (char_atual - base)
            # 2. Soma o deslocamento
            # 3. Usa o % 26 para "dar a volta" no alfabeto (ex: Z + 1 vira A)
            novo_codigo = (ord(char) - base + deslocamento) % 26
            
            # Transforma de volta em letra
            resultado += chr(novo_codigo + base)
        else:
            # Se não for letra (espaço, !, @), mantém como está
            resultado += char
            
    return resultado

# Testando
original = "Python e incrivel!"
cifrada = encriptar(original, 3)

print(f"Original: {original}")
print(f"Cifrada:  {cifrada}")