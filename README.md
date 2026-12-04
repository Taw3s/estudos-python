# Estudos em Python — Engenharia de Software

Exercícios de lógica de programação em Python, feitos durante a graduação em
Engenharia de Software. Cada arquivo resolve um problema pequeno e isolado, com
comentários explicando o raciocínio linha a linha.

## Por que este repositório existe

Trabalhei com operação de ERP (Omie) na área de estoque, ordens de produção e
emissão fiscal. Boa parte do que eu fazia no dia a dia era conferência: somar valores,
localizar o maior item de uma lista, filtrar registros por critério, calcular médias
e validar se um lançamento fecha. São exatamente as operações que estes exercícios
treinam de forma isolada.

O objetivo do repositório é registrar essa base de lógica em código legível — o
passo anterior a automatizar em Python as rotinas que eu fazia manualmente no ERP.

Os comentários são propositalmente detalhados: o repositório serve também como
material de revisão.

## Conteúdo

| Arquivo | Conceito exercitado |
|---|---|
| `alunos.py` | Percorrer lista, acumular soma e contador, calcular média e decidir por condição |
| `somaDnotas.py` | Laço `while` com contador de parada e média aritmética |
| `supermercado.py` | Laço com valor-sentinela para encerrar a entrada (`-1` para parar) |
| `emissoras.py` | Pesquisa com múltiplos acumuladores, contagem condicional e busca do maior valor |
| `estoque.py` | Dicionário como tabela de preços e consulta por chave |
| `localizador.py` | Encontrar o maior valor de uma lista percorrendo item a item |
| `filtroNMRpares.py` | Filtrar itens de uma lista por condição e montar uma nova lista |
| `inversao.py` | Três formas de inverter uma lista: slicing, `reverse()` e laço manual |
| `testes.py` | Uso de `range()` com início, fim e passo |

## Stack

- **Python 3** — biblioteca padrão apenas, sem dependências externas

## Como rodar

É necessário ter o Python 3 instalado. Clone o repositório e execute o arquivo desejado:

```bash
git clone https://github.com/Taw3s/estudos-python.git
cd estudos-python
python alunos.py
```

No Windows, dependendo da instalação, use `py` no lugar de `python`:

```bash
py alunos.py
```

Vários scripts leem dados pelo teclado com `input()` e vão pedir valores no terminal.
Os que rodam sem nenhuma entrada são `alunos.py`, `filtroNMRpares.py`, `inversao.py`,
`localizador.py` e `testes.py`.

## Próximos passos

- Consumir a API do Omie em Python para conferir saldo de estoque automaticamente
- Ler relatórios exportados em CSV e cruzar com os lançamentos do ERP
- Organizar os exercícios em pastas por tema, conforme o volume crescer

## Autor

Davi Dantas — [github.com/Taw3s](https://github.com/Taw3s)
