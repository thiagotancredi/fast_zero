# Fast Zero (2026)

API REST em Python desenvolvida em 2026 acompanhando o curso
[FastAPI do Zero](https://fastapidozero.dunossauro.com/estavel/), do Eduardo Mendes (dunossauro),
edição estável.

O projeto é uma API de gerenciamento de tarefas (to-do list), construída aula a aula,
com foco em boas práticas: testes automatizados, lint, migrações de banco,
autenticação e deploy.

## Stack

- Python 3.15
- FastAPI
- Poetry (dependências e ambiente virtual)
- Pytest + pytest-cov (testes e cobertura)
- Ruff (lint e formatação)
- Poe the Poet (atalhos de tarefas)

## Como rodar

```bash
poetry install
poetry serve    # sobe a API em modo desenvolvimento
poetry test     # lint + testes + relatório de cobertura
```