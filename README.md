# 🏦 Banco GC — Sistema Bancário em Terminal com Python e SQLite

Simulador de caixa eletrônico (CLI) desenvolvido em **Python** com persistência real de dados em **SQLite**. O projeto permite consultar saldo, realizar depósitos, efetuar saques com cálculo automático de cédulas e visualizar o histórico completo de transações com data e hora.

## ✨ Funcionalidades

- **Consulta de Saldo:** Cálculo dinâmico diretamente do banco de dados via SQL (`COALESCE(SUM(valor), 0)`).
- **Depósito:** Validação de valores positivos e registro automático no banco.
- **Saque com Distribuição de Cédulas:** Algoritmo guloso para entregar a menor quantidade de cédulas possível (`R$ 100, R$ 50, R$ 20, R$ 10, R$ 5, R$ 1`).
- **Extrato / Histórico:** Listagem cronológica de todas as movimentações com timestamp (`CURRENT_TIMESTAMP`).
- **Persistência de Dados:** Todas as operações ficam salvas localmente em `banco_gc.db`, criado automaticamente na primeira execução.
- **Segurança:** Uso de *queries parametrizadas* (`?`) para evitar SQL Injection.

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- **SQLite3** (biblioteca padrão do Python — sem necessidade de instalações externas)

## 🚀 Como Executar

1. Clone o repositório:
```bash
git clone [https://github.com/gcbieu/banco-gc.git](https://github.com/gcbieu/banco-gc.git)