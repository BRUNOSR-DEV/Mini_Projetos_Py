
class Livro:
    def __init__(self, titulo: str, autor: str):
        self.__titulo = titulo
        self.__autor = autor
        self.disponivel = True  # Atributo público para facilitar

    @property
    def titulo(self):
        return self.__titulo

    def __str__(self): # Método especial para imprimir o objeto bonitinho
        status = "Disponível" if self.disponivel else "Emprestado"
        return f"Título: {self.__titulo} | Autor: {self.__autor} | [{status}]"


class Biblioteca:
    def __init__(self):
        self.lista_livros = []

    def adicionar_livro(self, livro: Livro):
        self.lista_livros.append(livro)
        print("Livro adicionado com sucesso!")

    def listar_livros(self):
        if not self.lista_livros:
            print("A biblioteca está vazia.")
        for i, livro in enumerate(self.lista_livros, 1):
            print(f"{i}. {livro}")

    def emprestar(self, titulo_busca: str):
        for livro in self.lista_livros:
            if livro.titulo.lower() == titulo_busca.lower():
                if livro.disponivel:
                    livro.disponivel = False
                    print(f"Sucesso! Você pegou o livro '{livro.titulo}'.")
                else:
                    print(f"Poxa, o livro '{livro.titulo}' já está emprestado.")
                return # Sai da função após achar o livro
        print("Livro não encontrado no catálogo.")

# --- Interface ---
minha_biblioteca = Biblioteca()

def menu():
    while True: # Loop infinito em vez de recursão
        print('\n--- Biblioteca do Seu Zé ---')
        print('[1] Listar | [2] Emprestar | [3] Adicionar | [0] Sair')
        
        opcao = input('Escolha: ')
        
        if opcao == '1':
            minha_biblioteca.listar_livros()
        elif opcao == '2':
            t = input('Nome do livro: ')
            minha_biblioteca.emprestar(t)
        elif opcao == '3':
            tit = input('Título: ')
            aut = input('Autor: ')
            novo_livro = Livro(tit, aut)
            minha_biblioteca.adicionar_livro(novo_livro)
        elif opcao == '0':
            print("Até logo!")
            break
        else:
            print("Opção inválida.")

menu()