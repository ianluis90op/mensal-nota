from item_venda import ItemVenda


class Venda:
    _total_vendas = 0

    @staticmethod
    def get_total_vendas():
        return Venda._total_vendas

    def __init__(self, id, data, pagamento=None):
        self.__id = id
        self.__data = data
        self.__pagamento = pagamento
        self.__itens = []
        self.__valor_total = 0.0
        self.__finalizada = False

    @property
    def id(self):
        return self.__id

    @property
    def data(self):
        return self.__data

    @property
    def pagamento(self):
        return self.__pagamento

    @property
    def itens(self):
        return self.__itens.copy()

    @property
    def finalizada(self):
        return self.__finalizada

    @property
    def valor_total(self):
        return self.__valor_total

    def calcular_valor_final(self):
        # Valor com o desconto ou acréscimo da forma de pagamento
        if self.__pagamento is None:
            return self.__valor_total
        return self.__pagamento.calcular_valor_final(self.__valor_total)

    @property
    def valor_final(self):
        return self.calcular_valor_final()

    def adicionar_item(self, produto, quantidade):
        if self.__finalizada or quantidade <= 0:
            return False

        if produto.decrementar_estoque(quantidade):
            self.__itens.append(ItemVenda(quantidade, produto))
            self.calcular_total()
            return True

        return False

    def remover_item(self, produto):
        if self.__finalizada:
            return False

        removeu = False

        for item in self.__itens.copy():
            if item.produto is produto:
                produto.incrementarEstoque(item.quantidade)
                self.__itens.remove(item)
                removeu = True

        self.calcular_total()
        return removeu

    def calcular_total(self):
        self.__valor_total = 0.0

        for item in self.__itens:
            self.__valor_total += item.calcular_subtotal()

        return self.__valor_total

    def calcularQtdTotal(self):
        quantidade_total = 0

        for item in self.__itens:
            quantidade_total += item.quantidade

        return quantidade_total

    def finalizar_venda(self):
        if self.__finalizada or not self.__itens or self.__pagamento is None:
            return False

        self.__finalizada = True
        Venda._total_vendas += 1
        return True

    def exibirComprovante(self):
        print("\n========== COMPROVANTE ==========")
        print(f"Venda: {self.__id}")
        print(f"Data: {self.__data.strftime('%d/%m/%Y %H:%M')}")
        print("---------------------------------")

        for item in self.__itens:
            print(
                f"{item.produto.nome} | "
                f"{item.quantidade}x | "
                f"R$ {item.valor_item:.2f} | "
                f"Subtotal: R$ {item.calcular_subtotal():.2f}"
            )

        print("---------------------------------")
        print(f"Quantidade total: {self.calcularQtdTotal()}")
        print(f"Valor total: R$ {self.calcular_total():.2f}")

        if self.__pagamento is not None:
            print(f"Pagamento: {self.__pagamento.nome}")
            print(f"Valor final: R$ {self.valor_final:.2f}")

        print("=================================")
