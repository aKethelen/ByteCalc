# ByteCalc — Calculadora de Bits, Bytes e Download

Projeto educacional em **Python** para praticar conversões de unidades de informação, estimativas de tempo de download, organização de módulos e tratamento de erros.

## Funcionalidades

- Conversões entre **b, B, kB, MB, GB, KiB, MiB e GiB**.
- Estimativa de tempo de download com velocidade em **Mbps**.
- Validação de números negativos, entradas não numéricas e unidades desconhecidas.
- Menu interativo e testes automatizados.

## Estrutura

```text
ByteCalc/
├── main.py            # Menu de terminal
├── conversor.py       # Fatores e conversões
├── download.py        # Estimativa de download
├── validacoes.py      # Leitura e validação
├── test_bytecalc.py   # Testes unittest
├── README.md          # Documentação
└── .gitignore         # Arquivos ignorados pelo Git
```

## Requisitos

Python 3.10 ou superior. Nenhuma biblioteca externa é necessária.

## Como executar

Abra a pasta ByteCalc no VS Code. No terminal, execute:

```bash
python main.py
```

No Windows, se `python` não for reconhecido, experimente `py main.py`.

## Testes

```bash
python -m unittest -v
```

## Exemplos

- `1 B = 8 b`
- `1 MB = 1.000.000 B`
- `1 MiB = 1.048.576 B`
- Arquivo de `100 MB` a `100 Mbps`: **8 segundos** (estimativa teórica).

## Conceitos importantes

- **b** (minúsculo) é bit; **B** (maiúsculo) é byte.
- `1 B = 8 b`.
- Unidades decimais usam potências de 1.000 (`kB`, `MB`, `GB`).
- Unidades binárias usam potências de 1.024 (`KiB`, `MiB`, `GiB`).
- Mbps representa **megabits por segundo**; para estimar download, convertemos o arquivo para bits e dividimos pela taxa em bits/s.
- A estimativa desconsidera overhead, congestionamento, limitações do servidor e oscilações de velocidade.

## Próximas melhorias

- Interface gráfica.
- Conversão de velocidades de rede.
- Histórico das operações.
- Mais testes e documentação.

## Objetivo educacional

Praticar funções, condicionais, laços, dicionários, módulos, exceções, testes e conceitos fundamentais de computação.
