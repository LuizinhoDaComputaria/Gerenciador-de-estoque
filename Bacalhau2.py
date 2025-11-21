# ====================== Sistema de Estoque Completo ======================

# ---------------------- MODEL ----------------------
class Gerente:
    def __init__(self, nome, email):
        self.nome = nome
        self.email = email


class Produto:
    def __init__(self, nome, quantidade, categoria):
        self.nome = nome
        self.quantidade = quantidade
        self.categoria = categoria
        self.observers = []

    def adicionar_unidade(self, valor):
        self.quantidade += int(valor)
        self.notificar_observadores()

    def retirar_unidade(self, valor):
        valor = int(valor)
        if self.quantidade >= valor:
            self.quantidade -= valor
            self.notificar_observadores()
            return True
        else:
            return False

    # ---------------- Observer Pattern ----------------
    def registrar_observador(self, observer):
        self.observers.append(observer)

    def notificar_observadores(self):
        for observer in self.observers:
            observer.atualizar(self)


class Estoque:
    def __init__(self):
        self.produtos = {}

    def adicionar_produto(self, produto):
        if produto.nome in self.produtos:
            return False
        self.produtos[produto.nome] = produto
        return True

    def remover_produto(self, nome):
        if nome in self.produtos:
            del self.produtos[nome]
            return True
        return False

    def buscar_produto(self, nome):
        return self.produtos.get(nome, None)

    def listar_produtos(self):
        return list(self.produtos.values())


# ---------------------- VIEW ----------------------
def mostrar_menu_geral():
    print("\n-==============================-")
    print("-=========|Menu Geral|=========-")
    print("-==============================-")
    print("> |1. Cadastro de gerente.      |")
    print("> |2. Ver dados de gerente.     |")
    print("> |3. Menu de estoque.          |")
    print("> |0. Sair.                     |")
    print("-==============================-")


def mostrar_menu_estoque():
    print("\n-===================================-")
    print("-=========|Menu de Estoque|=========-")
    print("-===================================-")
    print("> |4. Adicionar novo produto.       |")
    print("> |5. Deletar produto de estoque.   |")
    print("> |6. Adicionar unidades a produto. |")
    print("> |7. Retirar unidades de produto.  |")
    print("> |8. Listar produtos em estoque.   |")
    print("> |0. Sair.                         |")


def mostrar_estoque(produtos):
    if not produtos:
        print("Estoque vazio.")
    else:
        print(f"{'Nome':<20} {'Quantidade':<10} {'Categoria':<15}")
        print("-"*50)
        for p in produtos:
            print(f"{p.nome:<20} {p.quantidade:<10} {p.categoria:<15}")
        print("-"*50)


# ---------------------- CONTROLLER ----------------------
class Sistema:
    def __init__(self):
        self.gerente = None
        self.estoque = Estoque()
        self.escolha = None

    def rodar(self):
        while self.escolha != 0:
            mostrar_menu_geral()
            try:
                self.escolha = int(input("> Escolha uma das opções acima: "))
            except ValueError:
                print("Valor inválido, por favor, inserir um valor inteiro.")
                continue

            if self.escolha == 1:
                self.cadastrar_gerente()
            elif self.escolha == 2:
                self.ver_dados_gerente()
            elif self.escolha == 3:
                self.menu_estoque()
            elif self.escolha == 0:
                print("Saindo do sistema...")
            else:
                print("Opção inválida!")

    def cadastrar_gerente(self):
        if self.gerente:
            print("Erro: Gerente já cadastrado!")
            return
        nome = input("Nome do gerente: ")
        email = input("E-mail do gerente: ")
        self.gerente = Gerente(nome, email)
        print("Gerente cadastrado com sucesso!")

    def ver_dados_gerente(self):
        if not self.gerente:
            print("Nenhum gerente cadastrado!")
        else:
            print(f"Nome: {self.gerente.nome}")
            print(f"E-mail: {self.gerente.email}")

    def menu_estoque(self):
        escolha_estoque = None
        while escolha_estoque != 0:
            mostrar_menu_estoque()
            try:
                escolha_estoque = int(input("> Escolha uma das opções acima: "))
            except ValueError:
                print("Valor inválido, por favor digite um inteiro.")
                continue

            if escolha_estoque == 4:
                nome = input("Nome do produto: ")
                categoria = input("Categoria: ")
                try:
                    quantidade = int(input("Quantidade inicial: "))
                except ValueError:
                    print("Quantidade inválida")
                    continue
                novo_produto = ProdutoFactory.criar_produto(nome, quantidade, categoria)
                # Observer: alerta quando estoque baixo (<5)
                novo_produto.registrar_observador(AlertaEstoque())
                if self.estoque.adicionar_produto(novo_produto):
                    print("Produto adicionado!")
                else:
                    print("Produto já existe.")

            elif escolha_estoque == 5:
                nome = input("Nome do produto a deletar: ")
                if self.estoque.remover_produto(nome):
                    print("Produto removido!")
                else:
                    print("Produto não encontrado.")

            elif escolha_estoque == 6:
                nome = input("Nome do produto: ")
                prod = self.estoque.buscar_produto(nome)
                if not prod:
                    print("Produto não encontrado.")
                    continue
                try:
                    valor = int(input("Unidades a adicionar: "))
                except ValueError:
                    print("Valor inválido")
                    continue
                prod.adicionar_unidade(valor)
                print("Unidades adicionadas!")

            elif escolha_estoque == 7:
                nome = input("Nome do produto: ")
                prod = self.estoque.buscar_produto(nome)
                if not prod:
                    print("Produto não encontrado.")
                    continue
                try:
                    valor = int(input("Unidades a retirar: "))
                except ValueError:
                    print("Valor inválido")
                    continue
                if prod.retirar_unidade(valor):
                    print("Unidades retiradas!")
                else:
                    print("Não há unidades suficientes.")

            elif escolha_estoque == 8:
                mostrar_estoque(self.estoque.listar_produtos())

            elif escolha_estoque == 0:
                print("Retornando ao menu geral...")
            else:
                print("Opção inválida")


# ---------------------- PATTERNS ----------------------
# Factory Pattern para produtos
class ProdutoFactory:
    @staticmethod
    def criar_produto(nome, quantidade, categoria):
        return Produto(nome, quantidade, categoria)


# Observer Pattern para alerta de estoque baixo
class AlertaEstoque:
    def atualizar(self, produto):
        if produto.quantidade < 5:
            print(f"Alerta: Estoque do produto '{produto.nome}' está baixo ({produto.quantidade} unidades).")


# ---------------------- TESTES UNITÁRIOS ----------------------
def testes_unitarios():
    print("\nRodando testes unitários...")
    e = Estoque()
    p = Produto("Caneta", 10, "Material Escolar")
    assert e.adicionar_produto(p) == True
    assert e.adicionar_produto(p) == False
    assert e.buscar_produto("Caneta") == p
    assert p.retirar_unidade(5) == True
    assert p.retirar_unidade(100) == False
    assert e.remover_produto("Caneta") == True
    assert e.remover_produto("Caneta") == False
    print("Todos os testes passaram!")


# ---------------------- EXECUÇÃO ----------------------
if __name__ == "__main__":
    testes_unitarios()
    sistema = Sistema()
    sistema.rodar()
