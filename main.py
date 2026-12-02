from produto import Produto
from venda import Venda

from Pagamento_Pix import PagamentoPix
from Pagamento_Dinheiro import PagamentoDinheiro
from Pagamento_Cartao import PagamentoCartao
from Pagamento_debito import PagamentoDebito


class SistemaVendas:

    def __init__(self):
        # Produtos num dicionário: a chave é o código do produto e o valor é o objeto Produto
        iniciais = [
            Produto("P001", "Mouse Gamer", 100.00, 10),
            Produto("P002", "Teclado Mecânico", 180.00, 7),
            Produto("P003", "Monitor 24 polegadas", 1000.00, 4),
        ]
        self.produtos = {produto.codigo: produto for produto in iniciais}
        # Vendas numa lista de objetos Venda
        self.vendas = []
        # Cada opção aponta para uma classe de pagamento
        self.pagamentos = {
            "1": PagamentoPix,
            "2": PagamentoDinheiro,
            "3": PagamentoCartao,
            "4": PagamentoDebito,
        }

    # =====================================================
    # FUNÇÕES DE APOIO (no lugar de if/else)
    # =====================================================

    def escolher(self, condicao, se_verdadeiro, se_falso):
        # Retorna uma das duas funções, conforme a condição seja True ou False
        return {True: se_verdadeiro, False: se_falso}[condicao]

    def mensagem(self, texto):
        # Retorna uma função que, quando chamada, devolve o texto
        def devolver(*argumentos):
            return texto
        return devolver

    def resultado(self, sucesso, texto_sucesso, texto_erro):
        # Retorna o texto certo para o resultado True ou False
        return {True: texto_sucesso, False: texto_erro}[sucesso]

    # =====================================================
    # LEITURA DE NÚMEROS (pergunta de novo se não for número)
    # =====================================================

    def ler_inteiro(self, pergunta):
        texto = input(pergunta).strip()
        return self.escolher(
            texto.isdigit(),
            self.converter_inteiro,
            self.repetir_inteiro,
        )(texto, pergunta)

    def converter_inteiro(self, texto, pergunta):
        return int(texto)

    def repetir_inteiro(self, texto, pergunta):
        print("Digite um número inteiro.")
        return self.ler_inteiro(pergunta)

    def ler_decimal(self, pergunta):
        texto = input(pergunta).strip().replace(",", ".")
        return self.escolher(
            texto.replace(".", "", 1).isdigit(),
            self.converter_decimal,
            self.repetir_decimal,
        )(texto, pergunta)

    def converter_decimal(self, texto, pergunta):
        return float(texto)

    def repetir_decimal(self, texto, pergunta):
        print("Digite um valor numérico, por exemplo 49.90.")
        return self.ler_decimal(pergunta)

    def ler_codigo(self, pergunta):
        # Código em maiúsculas e sem espaços nas pontas: "p001 " e "P001" são o mesmo produto
        return input(pergunta).strip().upper()

    # =====================================================
    # MENU
    # =====================================================

    def texto_menu(self):
        return (
            "\n========== SISTEMA DE VENDAS =========="
            "\n1 - Cadastrar produto"
            "\n2 - Alterar produto"
            "\n3 - Listar produtos"
            "\n4 - Realizar venda"
            "\n5 - Relatório de vendas"
            "\n0 - Sair"
        )

    def opcoes(self):
        return {
            "1": self.cadastrar_produto,
            "2": self.alterar_produto,
            "3": self.listar_produtos,
            "4": self.realizar_venda,
            "5": self.relatorio_vendas,
        }

    def menu(self):
        print(self.texto_menu())
        opcao = input("Escolha uma opção: ").strip()
        return self.escolher(opcao == "0", self.sair, self.executar_opcao)(opcao)

    def executar_opcao(self, opcao):
        acao = self.opcoes().get(opcao, self.mensagem("Opção inválida."))
        print(acao())
        # Espera o Enter: sem isso o menu reaparece na hora e empurra o resultado para fora da tela
        input("\nPressione Enter para voltar ao menu...")
        # No lugar do while: o menu chama a si mesmo de novo
        return self.menu()

    def sair(self, opcao):
        return "Sistema encerrado."

    # =====================================================
    # 1 - CADASTRAR PRODUTO
    # =====================================================

    def cadastrar_produto(self):
        print("\n===== CADASTRAR PRODUTO =====")
        codigo = self.ler_codigo("Código (ex.: P004): ")

        # "0" fica reservado para finalizar a venda, e o código não pode repetir
        codigo_valido = codigo not in ("", "0") and codigo not in self.produtos

        return self.escolher(
            codigo_valido,
            self.pedir_dados_produto,
            self.mensagem("Código inválido: informe um código novo (não pode ser vazio, 0 ou repetido)."),
        )(codigo)

    def pedir_dados_produto(self, codigo):
        descricao = input("Descrição: ").strip()
        preco = self.ler_decimal("Preço: R$ ")
        estoque = self.ler_inteiro("Estoque: ")

        dados_validos = descricao != "" and preco > 0

        return self.escolher(
            dados_validos,
            self.salvar_produto,
            self.mensagem("Dados inválidos: informe a descrição e um preço maior que zero."),
        )(codigo, descricao, preco, estoque)

    def salvar_produto(self, codigo, descricao, preco, estoque):
        produto = Produto(codigo, descricao, preco, estoque)
        self.produtos[produto.codigo] = produto
        return f"Produto cadastrado com o código {produto.codigo}."

    # =====================================================
    # 2 - ALTERAR PRODUTO
    # =====================================================

    def alterar_produto(self):
        print("\n===== ALTERAR PRODUTO =====")
        print(self.listar_produtos())
        codigo = self.ler_codigo("Código do produto: ")
        produto = self.produtos.get(codigo)

        return self.escolher(
            produto is not None,
            self.menu_alteracao,
            self.mensagem("Produto não encontrado."),
        )(produto)

    def menu_alteracao(self, produto):
        print("1 - Alterar descrição")
        print("2 - Alterar preço")
        print("3 - Repor estoque")

        alteracoes = {
            "1": self.alterar_descricao,
            "2": self.alterar_preco,
            "3": self.repor_estoque,
        }
        opcao = input("Escolha: ").strip()
        return alteracoes.get(opcao, self.mensagem("Opção inválida."))(produto)

    def alterar_descricao(self, produto):
        nova_descricao = input("Nova descrição: ").strip()
        produto.descricao = nova_descricao
        return self.resultado(
            produto.descricao == nova_descricao,
            "Descrição alterada!",
            "Descrição inválida.",
        )

    def alterar_preco(self, produto):
        novo_preco = self.ler_decimal("Novo preço: R$ ")
        produto.preco_unitario = novo_preco
        return self.resultado(
            produto.preco_unitario == novo_preco,
            "Preço alterado!",
            "Preço inválido: precisa ser maior que zero.",
        )

    def repor_estoque(self, produto):
        estoque_antes = produto.estoque
        quantidade = self.ler_inteiro("Quantidade a adicionar: ")
        produto.incrementar_estoque(quantidade)
        return self.resultado(
            produto.estoque > estoque_antes,
            f"Estoque atualizado: {produto.estoque}",
            "Quantidade inválida.",
        )

    # =====================================================
    # 3 - LISTAR PRODUTOS
    # =====================================================
    def listar_produtos(self):
      
        linhas = "\n".join(str(produto) for produto in self.produtos.values())
        return (
            "\n===== PRODUTOS =====\n"
            + (linhas or "Nenhum produto cadastrado.")
            + f"\nTotal de produtos: {Produto.get_total_produtos()}"
            
        )

   
    # =====================================================
    # 4 - REALIZAR VENDA
    # =====================================================

    def texto_pagamentos(self):
        return (
            "\n===== PAGAMENTO ====="
            "\n1 - Pix (5% de desconto)"
            "\n2 - Dinheiro (3% de desconto)"
            "\n3 - Cartão (5% de acréscimo)"
            "\n4 - Débito"
        )

    def realizar_venda(self):
        print("\n===== REALIZAR VENDA =====")
        print(self.listar_produtos())
        print(self.texto_pagamentos())

        classe_pagamento = self.pagamentos.get(input("Forma de pagamento: ").strip())

        return self.escolher(
            classe_pagamento is not None,
            self.montar_venda,
            self.mensagem("Pagamento inválido."),
        )(classe_pagamento)

    def montar_venda(self, classe_pagamento):
        venda = Venda(pagamento=classe_pagamento())
        self.adicionar_itens(venda)

        return self.escolher(
            len(venda.itens) > 0,
            self.registrar_venda,
            self.mensagem("Venda cancelada: nenhum produto foi adicionado."),
        )(venda)

    def adicionar_itens(self, venda):
        codigo = self.ler_codigo("Código do produto (0 para finalizar): ")
        return self.escolher(
            codigo == "0",
            self.mensagem("Itens finalizados."),
            self.adicionar_item,
        )(venda, codigo)

    def adicionar_item(self, venda, codigo):
        produto = self.produtos.get(codigo)
        print(self.escolher(
            produto is not None,
            self.pedir_quantidade,
            self.mensagem("Produto não encontrado."),
        )(venda, produto))
        # No lugar do while: pergunta o próximo produto chamando a função de novo
        return self.adicionar_itens(venda)

    def pedir_quantidade(self, venda, produto):
        quantidade = self.ler_inteiro("Quantidade: ")
        return self.resultado(
            venda.adicionar_item(produto, quantidade),
            "Produto adicionado!",
            "Quantidade inválida ou estoque insuficiente.",
        )

    def registrar_venda(self, venda):
        self.vendas.append(venda)
        return str(venda) + "\nVenda registrada com sucesso!"

    # =====================================================
    # 5 - RELATÓRIO DE VENDAS
    # =====================================================

    def relatorio_vendas(self):
        # Cada comprovante já mostra o número da venda
        comprovantes = "\n".join(str(venda) for venda in self.vendas)
        faturamento = sum(venda.calcular_valor_final() for venda in self.vendas)

        return (
            "\n===== RELATÓRIO DE VENDAS ====="
            + (comprovantes or "\nNenhuma venda realizada.")
            + f"\nQuantidade de vendas: {len(self.vendas)}"
            + f"\nFaturamento: R$ {faturamento:.2f}"
        )


sistema = SistemaVendas()
print(sistema.menu())
