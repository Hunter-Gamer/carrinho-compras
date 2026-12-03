# Carrinho de Compras — Padrões de Projeto

Prova de conceito em Python 3.9+ de um módulo de carrinho de compras, com cálculo de frete e cupom de desconto.

## Como executar

```bash
python carrinho.py
python -m unittest -v
```

Não há dependências externas. No Windows, se necessário, substitua `python` por `py`.

## Regras
- Frete econômico: R$ 15,00; grátis a partir de R$ 200,00 de subtotal antes do desconto.
- Frete expresso: R$ 30,00.
- Cupom DESC10: desconto de 10% sobre os produtos, sem acumulação.
- Carrinho vazio: total e frete iguais a zero.
- Valores monetários calculados com Decimal e arredondamento para duas casas.

## Padrões
- **Strategy (comportamental):** `Frete`, `FreteEconomico` e `FreteExpresso` permitem trocar o algoritmo de frete em tempo de execução.
- **Factory Method (criacional):** `CriadorFrete` declara o método `criar`; suas subclasses criam as estratégias concretas.

## Saída da demonstração

```text
Subtotal: R$ 160.00
Desconto: R$ 16.00
Frete econômico: R$ 15.00
Total econômico: R$ 159.00
Frete expresso: R$ 30.00
Total expresso: R$ 174.00
```

Projeto acadêmico — Análise e Projeto de Sistemas, Aulas 9 a 15.
