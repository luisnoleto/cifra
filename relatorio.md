# Relatório — Cifra Composta: Vigenère + Transposição Colunar

## 1. Introdução

Este trabalho implementa um sistema de encriptação e decriptação baseado em uma **cifra composta (cifra produto)**, que combina duas técnicas clássicas de criptografia:

- **Cifra de Vigenère** — substituição polialfabética
- **Transposição Colunar** — rearranjo posicional dos caracteres

A combinação dessas duas técnicas em sequência cria um algoritmo significativamente mais resistente à criptoanálise do que qualquer uma das técnicas aplicada isoladamente.

---

## 2. Técnicas Utilizadas

### 2.1 Cifra de Vigenère (Substituição Polialfabética)

A cifra de Vigenère, criada por Blaise de Vigenère no século XVI, é uma evolução da cifra de César. Enquanto a cifra de César usa um único deslocamento fixo para todas as letras, a cifra de Vigenère usa uma **chave** que define deslocamentos diferentes para cada posição do texto.

**Exemplo:**

- Texto claro: `ATAQUE`
- Chave: `SEC` (repetida: `SECSE`)
- Cada letra do texto é deslocada pelo valor da letra correspondente da chave:
  - A + S(18) = S
  - T + E(4) = X
  - A + C(2) = C
  - Q + S(18) = I
  - U + E(4) = Y
  - E + C(2) = G
- Texto cifrado: `SXCIYG`

**Vantagem sobre César:** A análise de frequência simples não funciona, pois a mesma letra no texto claro pode ser cifrada para letras diferentes dependendo da posição.

### 2.2 Transposição Colunar

A transposição colunar reorganiza as posições dos caracteres sem alterá-los. O texto é escrito em linhas de uma grade cujo número de colunas é definido pela chave, e as colunas são lidas em uma ordem determinada pela ordenação alfabética dos caracteres da chave.

**Exemplo:**

- Texto: `SXCIYG`
- Chave de transposição: `RET`
- Ordem das colunas (alfabética): E=0, R=1, T=2 → leitura na ordem: coluna 1, coluna 0, coluna 2

Grade:

```
  R  E  T
  S  X  C
  I  Y  G
```

Leitura por colunas na ordem E, R, T:

- Coluna E: X, Y
- Coluna R: S, I
- Coluna T: C, G

Texto cifrado final: `XYSICG`

---

## 3. Esquema de Chaves

O sistema utiliza uma **chave-mestra única** que é dividida em duas sub-chaves:

```
Chave-mestra: SEGREDO  (mínimo 6 caracteres)
                 │
        ┌────────┴────────┐
        │                 │
  Chave Vigenère     Chave Transposição
      "SEG"              "REDO"
```

- **Primeira metade** → usada na cifra de Vigenère (substituição)
- **Segunda metade** → usada na transposição colunar

Isso simplifica a interface para o usuário (uma única chave) enquanto mantém a segurança de duas operações independentes com chaves distintas.

---

## 4. Processo de Encriptação

```
Texto Claro
     │
     ▼
┌─────────────────────────────┐
│  PASSO 1: Cifra de Vigenère │  ← Chave de Substituição
│  (substituição polialfab.)  │
└─────────────┬───────────────┘
              │
              ▼
┌─────────────────────────────┐
│  PASSO 2: Transposição      │  ← Chave de Transposição
│  Colunar                    │
└─────────────┬───────────────┘
              │
              ▼
        Texto Cifrado
```

1. O texto claro passa pela cifra de Vigenère, onde cada letra é substituída por outra de acordo com a chave de substituição.
2. O resultado da substituição passa pela transposição colunar, onde as posições das letras são reorganizadas de acordo com a chave de transposição.
3. O resultado final é o texto cifrado.

---

## 5. Processo de Decriptação

A decriptação realiza os passos na **ordem inversa**:

```
Texto Cifrado
     │
     ▼
┌─────────────────────────────┐
│  PASSO 1: Desfaz            │  ← Chave de Transposição
│  Transposição Colunar       │
└─────────────┬───────────────┘
              │
              ▼
┌─────────────────────────────┐
│  PASSO 2: Desfaz Vigenère   │  ← Chave de Substituição
│  (subtrai deslocamentos)    │
└─────────────┬───────────────┘
              │
              ▼
        Texto Claro
```

1. O texto cifrado tem a transposição colunar revertida, restaurando as posições originais dos caracteres.
2. A cifra de Vigenère é revertida subtraindo os deslocamentos da chave, restaurando as letras originais.

---

## 6. Análise de Segurança

### Pontos Fortes

- **Cifra produto:** A combinação de substituição + transposição é o mesmo princípio usado por cifras modernas como o AES (que utiliza múltiplas rodadas de substituição e permutação).
- **Resistência à análise de frequência:** A Vigenère distribui a frequência das letras, e a transposição adicional embaralha as posições, dificultando ainda mais a análise estatística.
- **Chaves independentes:** As duas operações usam sub-chaves diferentes, aumentando o espaço de chaves efetivo.

### Vulnerabilidades Conhecidas

- **Ataque de Kasiski:** Se a chave de Vigenère for curta, padrões repetidos podem revelar o tamanho da chave.
- **Força bruta:** Para chaves curtas, o espaço de busca é limitado.
- **Texto conhecido:** Se o atacante tiver pares de texto claro/cifrado, pode deduzir a chave.

### Complexidade

- **Espaço de chaves:** Para uma chave-mestra de comprimento `n`, existem 26^n combinações possíveis.
- Uma chave de 8 letras já oferece 26^8 ≈ 208 bilhões de combinações.

---

## 7. Como Executar

```bash
python cifrador.py
```

O programa apresenta um menu interativo com três opções:

1. **Encriptar** — transforma texto claro em texto cifrado
2. **Decriptar** — transforma texto cifrado de volta em texto claro
3. **Demonstração** — mostra o passo a passo completo do processo

---

## 8. Exemplo de Uso

```
Chave-mestra:       SEGURANCA
Chave substituição: SEGU
Chave transposição: RANCA

Texto original:      Auditoria e Seguranca de Sistemas
Após Vigenère:       Svjmliime w Yykspstuy vw Kwkliwsk
Após Transposição:   (texto embaralhado)

Desfaz Transposição: Svjmliime w Yykspstuy vw Kwkliwsk
Desfaz Vigenère:     Auditoria e Seguranca de Sistemas
```

---

## 9. Conclusão

A cifra composta implementada demonstra como a combinação de técnicas clássicas de criptografia — substituição e transposição — pode criar um sistema mais robusto que qualquer técnica isolada. Este é o mesmo princípio fundamental utilizado por algoritmos modernos de criptografia simétrica, onde múltiplas rodadas de substituição e permutação são aplicadas para garantir a segurança dos dados.
Quero criar um relatorio com um pequeno cabecalho com o nome da materia, dia e nome do aluno. O relatorio deve ser com base nesse arquivo .md já existente:
