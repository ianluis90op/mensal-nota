class Produto:
    __total_produtos = 0

    def __init__(self,  codigo: str, descricao: str, preco_unitario: float, estoque: int=0):
        self._descricao = descricao
        self._preco_unitario = preco_unitario
        self._estoque = estoque
        self._codigo = codigo
      
        Produto.__total_produto += 1

    @staticmethod
    def get_total_produtos():
        return Produto._total_produtos
    @property
    def codigo(self):
        return self._codigo

    @property
    def descricao(self):
        return self._descricao

    @property
    def quantidadep(self):
        return self._quantidadep

    @descricao.setter
    def descricao(self, descricao):
        if descricao:
            self._descricao = descricao

    @property
    def preco_unitario(self):
        return self._preco_unitario

    @preco_unitario.setter
    def preco_unitario(self, preco_unitario):
        if preco_unitario > 0:
            self._preco_unitario = preco_unitario

    @property
    def estoque(self):
        return self._estoque

    def incrementar_estoque(self, quantidade: int):
        if quantidade > 0:
            self._estoque += quantidade

    def decrementar_estoque(self, quantidade: int):
        if quantidade <= 0 or quantidade > self._estoque:
            return False
        self._estoque -= quantidade
        return True

    def __str__(self):
        return (
            f"{self._codigo} - {self._descricao} | "
            f"R$ {self._preco_unitario:.2f} | "
            f"Estoque: {self._estoque}"
        )
