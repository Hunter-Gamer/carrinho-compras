from abc import ABC, abstractmethod
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP

D = Decimal


def dinheiro(valor: Decimal) -> Decimal:
    return valor.quantize(D('0.01'), rounding=ROUND_HALF_UP)


@dataclass(frozen=True)
class Produto:
    nome: str
    preco: Decimal

    def __post_init__(self) -> None:
        if not self.preco.is_finite() or self.preco < 0:
            raise ValueError('Preço inválido')


@dataclass(frozen=True)
class ItemCarrinho:
    produto: Produto
    quantidade: int

    def __post_init__(self) -> None:
        if self.quantidade <= 0:
            raise ValueError('Quantidade deve ser positiva')

    def subtotal(self) -> Decimal:
        return dinheiro(self.produto.preco * self.quantidade)


class Frete(ABC):
    @abstractmethod
    def calcular(self, subtotal: Decimal) -> Decimal:
        pass


class FreteEconomico(Frete):
    def calcular(self, subtotal: Decimal) -> Decimal:
        return D('0.00') if subtotal >= D('200.00') else D('15.00')


class FreteExpresso(Frete):
    def calcular(self, subtotal: Decimal) -> Decimal:
        return D('30.00')


class CriadorFrete(ABC):
    @abstractmethod
    def criar(self) -> Frete:
        pass


class CriadorEconomico(CriadorFrete):
    def criar(self) -> Frete:
        return FreteEconomico()


class CriadorExpresso(CriadorFrete):
    def criar(self) -> Frete:
        return FreteExpresso()


class Carrinho:
    def __init__(self, frete: Frete) -> None:
        self._itens: list[ItemCarrinho] = []
        self._frete = frete
        self._taxa_desconto = D('0')

    def adicionar(self, produto: Produto, quantidade: int) -> None:
        self._itens.append(ItemCarrinho(produto, quantidade))

    def definir_frete(self, frete: Frete) -> None:
        self._frete = frete

    def aplicar_cupom(self, codigo: str) -> None:
        if codigo.strip().upper() != 'DESC10':
            raise ValueError('Cupom inválido')
        self._taxa_desconto = D('0.10')

    def subtotal(self) -> Decimal:
        return sum((i.subtotal() for i in self._itens), D('0.00'))

    def desconto(self) -> Decimal:
        return dinheiro(self.subtotal() * self._taxa_desconto)

    def valor_frete(self) -> Decimal:
        if not self._itens:
            return D('0.00')
        return self._frete.calcular(self.subtotal())

    def total(self) -> Decimal:
        return dinheiro(self.subtotal() - self.desconto() + self.valor_frete())


def main() -> None:
    carrinho = Carrinho(CriadorEconomico().criar())
    carrinho.adicionar(Produto('Camiseta', D('80.00')), 2)
    carrinho.aplicar_cupom('DESC10')
    print(f'Subtotal: R$ {carrinho.subtotal():.2f}')
    print(f'Desconto: R$ {carrinho.desconto():.2f}')
    print(f'Frete econômico: R$ {carrinho.valor_frete():.2f}')
    print(f'Total econômico: R$ {carrinho.total():.2f}')
    carrinho.definir_frete(CriadorExpresso().criar())
    print(f'Frete expresso: R$ {carrinho.valor_frete():.2f}')
    print(f'Total expresso: R$ {carrinho.total():.2f}')


if __name__ == '__main__':
    main()
