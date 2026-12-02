from datetime import datetime
from item_venda import Item_Venda
from produto import Produto
from pagamento import Pagamento


class Venda:
    _total_vendas = 0


    def __init__(self, data_venda: datetime | None = None, pagamento: Pagamento | None = None):
        self._valor_total = 0.0
        self._data_venda = data_venda or datetime.now()
        self._pagamento = pagamento
        self._itens: list[Item_Venda] = []
        Venda._total_vendas += 1
        self._id = Venda._total_vendas


    @staticmethod
    def get_total_vendas():
        return Venda._total_vendas


    @property
    def id(self):
        return self._id


    @property
    def itens(self):
        return self._itens


    @property
    def data_venda(self):
        return self._data_venda


    @property
    def pagamento(self):
        return self._pagamento


    def adicionar_item(self, produto: Produto, quantidade: int):
        if not produto.decrementar_estoque(quantidade):
            return False
        novo_item = Item_Venda(produto, quantidade)
        self._itens.append(novo_item)
        self._valor_total += novo_item.valor
        return True


    def remover_item(self, produto: Produto):
        for item in self._itens:
            if item.produto == produto:
                self._itens.remove(item)
                self._valor_total -= item.valor
                produto.incrementar_estoque(item.quantidade)
                return True
        return False


    def calcular_valor_total(self):
        return self._valor_total


    def calcular_valor_final(self):
       
        if self._pagamento is None:
            return self._valor_total
        return self._pagamento.calcular_valor_final(self._valor_total)


    def _texto_pagamento(self):
        if self._pagamento is None:
            return ""
        return (
            f"\nPagamento: {self._pagamento.nome}"
            f"\nValor final: R$ {self.calcular_valor_final():.2f}"
        )


    def __str__(self):
        string = "\n========== COMPROVANTE =========="
        string += f"\nVenda: {self._id}"
        string += f"\nData: {self._data_venda.strftime('%d/%m/%Y %H:%M:%S')}"
        string += "\n---------------------------------"


        for item in self._itens:
            string += (
                f"\n{item.produto.codigo} - {item.produto.descricao} | "
                f"{item.quantidade}x | "
                f"R$ {item.produto.preco_unitario:.2f} | "
                f"Subtotal: R$ {item.valor:.2f}"
            )
        string += "\n---------------------------------"
        string += f"\nValor total: R$ {self.calcular_valor_total():.2f}"
        string += self._texto_pagamento()
        string += "\n================================="
        return string
