# Scripts Python — Resolucao Diferencial de Problemas

Repositorio de scripts Python para a disciplina **Resolucao Diferencial de Problemas** do curso de Ciencia da Computacao — CESUPA.

**Professor:** Fabio Araujo

---

## Como executar

Todos os scripts utilizam apenas a biblioteca padrao do Python (nenhuma instalacao adicional necessaria).

```bash
python3 caminho/do/script.py
```

---

## Estrutura

```
scripts/
├── README.md
├── conjuntos_numericos/
│   ├── conjuntos_numericos.py        # Teoria: N, Z, Q, Irracionais, R
│   └── exercicios/
│       ├── ex01_classificacao_de_numeros.py
│       ├── ex02_verdadeiro_ou_falso.py
│       ├── ex03_exemplo_racional.py
│       ├── ex04_reta_numerica.py
│       └── ex05_racionais_e_irracionais.py
├── radiciacao/
│   ├── radiciacao.py                 # Teoria: raizes e propriedades
│   └── exercicios/
│       ├── ex01_calcule.py
│       ├── ex02_simplifique.py
│       ├── ex03_potencia_fracionaria.py
│       ├── ex04_produto_de_radicais.py
│       └── ex05_desafio_raiz_de_raiz.py
├── potenciacao/
│   ├── potenciacao.py                # Teoria: potencias e propriedades
│   └── exercicios/
│       ├── ex01_calcule.py
│       ├── ex02_simplifique.py
│       ├── ex03_verdadeiro_ou_falso.py
│       ├── ex04_notacao_cientifica.py
│       └── ex05_desafio_simplifique.py
└── exercicios_python/                # Exercicios integradores (Python)
    ├── ex01_calcule_e_imprima.py
    ├── ex02_classifica_numero.py
    ├── ex03_verifique_propriedades.py
    ├── ex04_compare_sqrt.py
    └── ex05_desafio_classificador.py
```

---

## Conteudo por tema

### Conjuntos Numericos

| Arquivo | Descricao |
|---------|-----------|
| `conjuntos_numericos.py` | Naturais, Inteiros, Racionais, Irracionais, Reais — tipos Python, classificador, propriedades e hierarquia |
| `exercicios/ex01` | Classifique -7, 0, 3/4, √5, 2.5 nos conjuntos |
| `exercicios/ex02` | V ou F: "Todo natural e inteiro" |
| `exercicios/ex03` | Exemplo de racional que nao e inteiro |
| `exercicios/ex04` | Representacao na reta numerica |
| `exercicios/ex05` | Racional e irracional ao mesmo tempo? |

### Radiciacao

| Arquivo | Descricao |
|---------|-----------|
| `radiciacao.py` | Raiz quadrada, cubica, n-esima — definicao, propriedades e funcao generica |
| `exercicios/ex01` | Calcule √144, ³√125, ⁴√16, √(9/25) |
| `exercicios/ex02` | Simplifique √50, √72, √(3·√3) |
| `exercicios/ex03` | Reescreva como potencia fracionaria |
| `exercicios/ex04` | Determine se √8·√2 = √16 |
| `exercicios/ex05` | (Desafio) Calcule √(√81) |

### Potenciacao

| Arquivo | Descricao |
|---------|-----------|
| `potenciacao.py` | Expoentes positivos, zero, negativos, fracionarios — propriedades e complexidade |
| `exercicios/ex01` | Calcule 2^8, 3^4, 10^5, (-2)^3 |
| `exercicios/ex02` | Simplifique (5³·5²)/5⁴ e (2⁴)³/2⁶ |
| `exercicios/ex03` | V ou F: "(-3)² = -9" |
| `exercicios/ex04` | Notacao cientifica: 0,00045 e 3.200.000 |
| `exercicios/ex05` | (Desafio) Simplifique (a³·b²)²/(a²·b)³ |

### Exercicios Python (integradores)

| Arquivo | Descricao |
|---------|-----------|
| `ex01` | Calcule e imprima 2^10, √256, ³√343, 5^-2 |
| `ex02` | Funcao classifica_numero(n) |
| `ex03` | Verifique propriedades da potenciacao |
| `ex04` | Compare math.sqrt() vs expoente fracionario |
| `ex05` | (Desafio) Classificador interativo com input() |

---

## Estrutura futura

Este repositorio sera expandido com novos topicos ao longo da disciplina. Cada novo assunto tera sua propria pasta com o script de teoria e uma subpasta `exercicios/` para as resolucoes.
