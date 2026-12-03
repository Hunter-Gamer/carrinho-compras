import unittest
from carrinho import (Carrinho, CriadorEconomico, CriadorExpresso,
                      Produto, FreteEconomico, FreteExpresso, D)


class TestCarrinho(unittest.TestCase):
    def setUp(self):
        self.c = Carrinho(CriadorEconomico().criar())
        self.p = Produto('Camiseta', D('80.00'))

    def test_subtotal(self):
        self.c.adicionar(self.p, 2)
        self.assertEqual(self.c.subtotal(), D('160.00'))

    def test_cupom_e_troca_de_frete(self):
        self.c.adicionar(self.p, 2)
        self.c.aplicar_cupom('DESC10')
        self.assertEqual(self.c.desconto(), D('16.00'))
        self.assertEqual(self.c.total(), D('159.00'))
        self.c.definir_frete(CriadorExpresso().criar())
        self.assertEqual(self.c.total(), D('174.00'))

    def test_frete_gratis_no_limite(self):
        self.c.adicionar(Produto('Tênis', D('200.00')), 1)
        self.assertEqual(self.c.valor_frete(), D('0.00'))

    def test_carrinho_vazio(self):
        self.assertEqual(self.c.total(), D('0.00'))

    def test_quantidade_invalida(self):
        with self.assertRaises(ValueError):
            self.c.adicionar(self.p, 0)

    def test_cupom_invalido(self):
        with self.assertRaises(ValueError):
            self.c.aplicar_cupom('INVALIDO')

    def test_preco_invalido(self):
        with self.assertRaises(ValueError):
            Produto('Teste', D('-1'))

    def test_factory_method(self):
        self.assertIsInstance(CriadorEconomico().criar(), FreteEconomico)
        self.assertIsInstance(CriadorExpresso().criar(), FreteExpresso)


if __name__ == '__main__':
    unittest.main()
