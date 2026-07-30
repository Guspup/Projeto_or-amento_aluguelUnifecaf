# Orçamento de Aluguel - Imobiliária R.M

[![Python Version](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](https://opensource.org/licenses/MIT)

Sistema de terminal (CLI) em Python para cálculo de orçamento de aluguel de imóveis para a imobiliária fictícia "R.M", aplicando conceitos de Programação Orientada a Objetos (OOP). Desenvolvido como trabalho acadêmico da disciplina de Algorithmic Thinking / Introduction to Object-Oriented Programming (UniFECAF).

## Funcionalidades
- **Cálculo de aluguel mensal** customizado para três tipos de imóvel:
  - **Apartamento:** Base de R$ 700,00, com acréscimo de R$ 200,00 para 2 quartos, R$ 300,00 para vaga de garagem, e 5% de desconto para clientes sem crianças.
  - **Casa:** Base de R$ 900,00, com acréscimo de R$ 250,00 para 2 quartos, e R$ 300,00 para vaga de garagem.
  - **Estúdio:** Base de R$ 1200,00 (quarto único), com taxa de R$ 250,00 para 2 vagas de estacionamento e R$ 60,00 por vaga adicional a partir da 3ª.
- **Parcelamento de contrato imobiliário:** Taxa fixa de R$ 2.000,00 parcelável em até 5 vezes.
- **Exportação para CSV:** Geração de simulação de 12 meses de orçamento em arquivo CSV.
- **Interface CLI robusta:** Menu interativo com validação de entrada de dados e tratamento de erros.

## Estrutura de Pastas
```
orcamento-aluguel/
├── README.md
├── .gitignore
├── src/
│   └── orcamento_aluguel/
│       ├── __init__.py
│       ├── imoveis/
│       │   ├── __init__.py
│       │   ├── imovel.py          # classe base abstrata Imovel (ABC)
│       │   ├── apartamento.py     # classe Apartamento(Imovel)
│       │   ├── casa.py            # classe Casa(Imovel)
│       │   └── estudio.py         # classe Estudio(Imovel)
│       ├── contrato.py            # classe Contrato (parcelamento)
│       ├── exportador_csv.py      # função/classe para gerar o CSV das 12 parcelas
│       ├── cli.py                 # telas e menus do terminal
│       └── main.py                # ponto de entrada
├── tests/
│   ├── __init__.py
│   ├── test_imoveis.py
│   └── test_contrato.py
└── output/
    └── .gitkeep
```

## Como Instalar e Rodar
Como o projeto utiliza apenas a biblioteca padrão do Python, não há dependências externas para instalar.

### Requisitos
- Python 3.11 ou superior

### Executar a aplicação
Para executar a aplicação a partir do diretório raiz `orcamento-aluguel`:
```bash
python -m src.orcamento_aluguel.main
```

## Como Rodar os Testes
Para executar os testes unitários utilizando a biblioteca padrão `unittest`, execute na raiz `orcamento-aluguel`:
```bash
python -m unittest discover tests
```

## Exemplo de Uso
*(Um exemplo do terminal e do CSV gerado será adicionado ao final da implementação).*

## Premissas Assumidas
- Não há opção para 3 ou mais quartos (conforme o edital, que define apenas 1 ou 2 quartos).
- As "12 parcelas" do CSV representam 12 meses de aluguel simulado: nos primeiros N meses (onde N é a quantidade de parcelas escolhida para o contrato, de 1 a 5), o valor total mensal é o Aluguel + Parcela do Contrato; nos meses subsequentes até o 12º mês, o valor do contrato é 0.00 e o total mensal corresponde apenas ao aluguel.

## Autor
- **Gustavo Gasparini Pupo** — RA 26447 — UniFECAF
