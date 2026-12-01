from datetime import datetime

from produto import Produto
from venda import Venda

from Pagamento_Pix import PagamentoPix
from Pagamento_Dinheiro import PagamentoDinheiro
from Pagamento_Cartao import PagamentoCartao
from Pagamento_debito import PagamentoDebito


class SistemaVendas:

    def __init__(self):
        # Os produtos ficam num dicionário: a chave é o id e o valor é o produto.
        self.produtos = {
            1: Produto(1, "Mouse", 100.00, "Mouse Gamer", 10),
            2: Produto(2, "Teclado", 180.00, "Teclado Mecânico", 7),
            3: Produto(3, "Monitor", 1000.00, "Monitor 24 polegadas", 4),
        }
        self.vendas = []

    # =====================================================
    # MÉTODOS QUE RETORNAM FUNÇÕES (no lugar de if/else)
    # =====================================================

    def mensagem(self, texto):
        # Retorna uma função que, quando for chamada, mostra o texto.
        def mostrar(*argumentos):
            print(texto)
        return mostrar

    def escolher(self, resultado, se_verdadeiro, se_falso):
        # Retorna a função certa para o resultado True ou False.
        funcoes = {True: se_verdadeiro, False: se_falso}
        return funcoes[resultado]

    def escolher_opcao(self, opcao):
        # Retorna a função da opção do menu.
        opcoes = {
            "1": self.cadastrar_produto,
            "2": self.alterar_produto,
            "3": self.listar_produtos,
            "4": self.realizar_venda,
            "5": self.relatorio_vendas,
            "0": self.mensagem("Sistema encerrado."),
        }
        return opcoes.get(opcao, self.mensagem("Opção inválida."))

    def escolher_pagamento(self, opcao):
        # Retorna a função que faz a venda com a forma de pagamento escolhida.
        pagamentos = {
            "1": self.venda_com(PagamentoPix),
            "2": self.venda_com(PagamentoDinheiro),
            "3": self.venda_com(PagamentoCartao),
            "4": self.venda_com(PagamentoDebito),
        }
        return pagamentos.get(opcao, self.mensagem("Pagamento inválido."))

    def venda_com(self, classe_pagamento):
        # Retorna uma função que monta a venda com esse tipo de pagamento.
        def vender():
            self.montar_venda(classe_pagamento())
        return vender

    def alteracao(self, metodo, pergunta, converter, texto_sucesso, texto_erro):
        # Retorna uma função que pergunta o novo valor e altera o produto.
        def alterar():
            novo_valor = converter(input(pergunta))
            sucesso = metodo(novo_valor)
            self.escolher(
                sucesso,
                self.mensagem(texto_sucesso),
                self.mensagem(texto_erro),
            )()
        return alterar

    def adicionar_na_venda(self, venda):
        # Retorna uma função que adiciona um produto nessa venda.
        def adicionar(produto):
            quantidade = int(input("Quantidade: "))
            # A própria Venda confere a quantidade e o estoque.
            self.escolher(
                venda.adicionar_item(produto, quantidade),
                self.mensagem("Produto adicionado!"),
                self.mensagem("Quantidade inválida ou estoque insuficiente."),
            )()
        return adicionar

    # =====================================================
    # CADASTRAR PRODUTO
    # =====================================================

    def cadastrar_produto(self):
        print("\n===== CADASTRAR PRODUTO =====")

        novo_id = max(self.produtos, default=0) + 1

        nome = input("Nome: ")
        preco = float(input("Preço: R$ "))
        descricao = input("Descrição: ")
        estoque = int(input("Estoque: "))

        produto = Produto(novo_id, nome, preco, descricao, estoque)
        dados_validos = nome.strip() != "" and preco > 0 and estoque >= 0

        self.escolher(
            dados_validos,
            self.salvar_produto,
            self.mensagem("Dados inválidos."),
        )(produto)

    def salvar_produto(self, produto):
        self.produtos[produto.id] = produto
        print("Produto cadastrado!")

    # =====================================================
    # ALTERAR PRODUTO
    # =====================================================

    def alterar_produto(self):
        print("\n===== ALTERAR PRODUTO =====")

        id_produto = int(input("ID do produto: "))
        produto = self.produtos.get(id_produto)

        self.escolher(
            produto is not None,
            self.menu_alteracao,
            self.mensagem("Produto não encontrado."),
        )(produto)

    def menu_alteracao(self, produto):
        print("1 - Alterar nome")
        print("2 - Alterar preço")
        print("3 - Alterar descrição")

        alteracoes = {
            "1": self.alteracao(produto.alterar_nome, "Novo nome: ", str,
                                "Nome alterado!", "Nome inválido."),
            "2": self.alteracao(produto.alterar_preco, "Novo preço: R$ ", float,
                                "Preço alterado!", "Preço inválido."),
            "3": self.alteracao(produto.alterar_descricao, "Nova descrição: ", str,
                                "Descrição alterada!", "Descrição inválida."),
        }

        opcao = input("Escolha: ")
        alteracoes.get(opcao, self.mensagem("Opção inválida."))()

    # =====================================================
    # LISTAR PRODUTOS
    # =====================================================

    def listar_produtos(self):
        print("\n===== PRODUTOS CADASTRADOS =====")

        for produto in self.produtos.values():
            print("-----------------------------")
            print("ID:", produto.id)
            print("Nome:", produto.nome)
            print("Preço: R$", produto.preco_unitario)
            print("Descrição:", produto.descricao)
            print("Estoque:", produto.verificarEstoque())

        print("-----------------------------")
        print("Total de produtos:", len(self.produtos))

    # =====================================================
    # REALIZAR VENDA
    # =====================================================

    def realizar_venda(self):
        print("\n===== REALIZAR VENDA =====")

        self.listar_produtos()

        print("\n===== PAGAMENTO =====")
        print("1 - Pix")
        print("2 - Dinheiro")
        print("3 - Cartão")
        print("4 - Débito")

        opcao = input("Forma de pagamento: ")
        self.escolher_pagamento(opcao)()

    def montar_venda(self, pagamento):
        venda = Venda(len(self.vendas) + 1, datetime.now(), pagamento)
        adicionar = self.adicionar_na_venda(venda)

        id_produto = int(input("ID do produto (0 para terminar): "))

        while id_produto != 0:
            produto = self.produtos.get(id_produto)

            self.escolher(
                produto is not None,
                adicionar,
                self.mensagem("Produto não encontrado."),
            )(produto)

            id_produto = int(input("ID do produto (0 para terminar): "))

        # finalizar_venda() devolve False quando a venda não tem itens.
        self.escolher(
            venda.finalizar_venda(),
            self.registrar_venda,
            self.mensagem("Venda cancelada: nenhum produto foi adicionado."),
        )(venda)

    def registrar_venda(self, venda):
        venda.exibirComprovante()
        self.vendas.append(venda)
        print("Venda registrada com sucesso!")

    # =====================================================
    # RELATÓRIO DE VENDAS
    # =====================================================

    def relatorio_vendas(self):
        print("\n===== RELATÓRIO DE VENDAS =====")

        for venda in self.vendas:
            print("-----------------------------")
            print("Venda:", venda.id)
            print("Data:", venda.data.strftime("%d/%m/%Y %H:%M"))
            print("Pagamento:", venda.pagamento.nome)

            for item in venda.itens:
                print(item.produto.nome, "-", item.quantidade, "unidades")

            print("Valor total: R$", venda.valor_total)
            print("Valor final: R$", venda.calcular_valor_final())

        print("-----------------------------")
        print("Total de vendas:", Venda.get_total_vendas())

    # =====================================================
    # MENU
    # =====================================================

    def executar(self):
        opcao = ""

        while opcao != "0":
            print("\n========== SISTEMA DE VENDAS ==========")
            print("1 - Cadastrar produto")
            print("2 - Alterar produto")
            print("3 - Listar produtos")
            print("4 - Realizar venda")
            print("5 - Relatório de vendas")
            print("0 - Sair")

            opcao = input("Escolha uma opção: ")

            # escolher_opcao() retorna uma função; os () no final a executam.
            self.escolher_opcao(opcao)()


# INICIAR PROGRAMA

sistema = SistemaVendas()
sistema.executar()
