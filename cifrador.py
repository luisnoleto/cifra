"""
Cifra Composta: Vigenère (Substituição Polialfabética) + Transposição Colunar
Disciplina: Auditoria e Segurança de Sistemas
"""

import math


# ==============================================================================
# CIFRA DE VIGENÈRE (Substituição Polialfabética)
# ==============================================================================

def vigenere_encriptar(texto, chave):
    """Encripta usando cifra de Vigenère. Preserva caracteres não-alfabéticos."""
    resultado = []
    chave = chave.upper()
    j = 0  # índice da chave (avança só para letras)
    for char in texto:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            deslocamento = ord(chave[j % len(chave)]) - ord('A')
            novo_char = chr((ord(char) - base + deslocamento) % 26 + base)
            resultado.append(novo_char)
            j += 1
        else:
            resultado.append(char)
    return ''.join(resultado)


def vigenere_decriptar(texto, chave):
    """Decripta usando cifra de Vigenère."""
    resultado = []
    chave = chave.upper()
    j = 0
    for char in texto:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            deslocamento = ord(chave[j % len(chave)]) - ord('A')
            novo_char = chr((ord(char) - base - deslocamento) % 26 + base)
            resultado.append(novo_char)
            j += 1
        else:
            resultado.append(char)
    return ''.join(resultado)


# ==============================================================================
# TRANSPOSIÇÃO COLUNAR
# ==============================================================================

def obter_ordem_colunas(chave):
    """
    Determina a ordem de leitura das colunas baseada na ordem alfabética da chave.
    Ex: chave 'CHAVE' -> C=0, H=3, A=1, V=4, E=2 (pela ordem alfabética: A,C,E,H,V)
    Retorna lista de índices na ordem de leitura.
    """
    pares = sorted(enumerate(chave), key=lambda x: (x[1], x[0]))
    ordem = [0] * len(chave)
    for rank, (indice_original, _) in enumerate(pares):
        ordem[indice_original] = rank
    return ordem


def transposicao_encriptar(texto, chave):
    """Encripta usando transposição colunar."""
    chave = chave.upper()
    num_colunas = len(chave)
    # Preenche com '~' para completar a última linha se necessário
    padding = (num_colunas - len(texto) % num_colunas) % num_colunas
    texto_padded = texto + '~' * padding
    num_linhas = len(texto_padded) // num_colunas

    # Monta a grade (linha por linha)
    grade = []
    for i in range(num_linhas):
        linha = texto_padded[i * num_colunas:(i + 1) * num_colunas]
        grade.append(linha)

    # Lê as colunas na ordem determinada pela chave
    ordem = obter_ordem_colunas(chave)
    # Cria mapeamento: rank -> índice original da coluna
    rank_para_coluna = [0] * num_colunas
    for indice_original, rank in enumerate(ordem):
        rank_para_coluna[rank] = indice_original

    resultado = []
    for rank in range(num_colunas):
        coluna = rank_para_coluna[rank]
        for linha in grade:
            resultado.append(linha[coluna])

    return ''.join(resultado)


def transposicao_decriptar(texto, chave):
    """Decripta a transposição colunar."""
    chave = chave.upper()
    num_colunas = len(chave)
    num_linhas = math.ceil(len(texto) / num_colunas)

    ordem = obter_ordem_colunas(chave)
    rank_para_coluna = [0] * num_colunas
    for indice_original, rank in enumerate(ordem):
        rank_para_coluna[rank] = indice_original

    # Reconstrói as colunas a partir do texto cifrado
    colunas = [''] * num_colunas
    pos = 0
    for rank in range(num_colunas):
        coluna = rank_para_coluna[rank]
        colunas[coluna] = texto[pos:pos + num_linhas]
        pos += num_linhas

    # Lê linha por linha para reconstruir o texto
    resultado = []
    for i in range(num_linhas):
        for j in range(num_colunas):
            if i < len(colunas[j]):
                resultado.append(colunas[j][i])

    # Remove padding
    return ''.join(resultado).rstrip('~')


# ==============================================================================
# CIFRA COMPOSTA (Produto: Substituição + Transposição)
# ==============================================================================

def derivar_chaves(chave_mestra):
    """
    Deriva duas sub-chaves a partir da chave-mestra.
    - Primeira metade: chave de substituição (Vigenère)
    - Segunda metade: chave de transposição
    Chave mínima: 6 caracteres (3 + 3)
    """
    chave_mestra = chave_mestra.upper()
    meio = len(chave_mestra) // 2
    chave_sub = chave_mestra[:meio]
    chave_trans = chave_mestra[meio:]
    return chave_sub, chave_trans


def encriptar(texto_claro, chave_mestra):
    """
    Encripta o texto usando cifra composta:
    1º) Substituição polialfabética (Vigenère)
    2º) Transposição colunar
    """
    chave_sub, chave_trans = derivar_chaves(chave_mestra)
    # Passo 1: Substituição
    texto_substituido = vigenere_encriptar(texto_claro, chave_sub)
    # Passo 2: Transposição
    texto_cifrado = transposicao_encriptar(texto_substituido, chave_trans)
    return texto_cifrado


def decriptar(texto_cifrado, chave_mestra):
    """
    Decripta o texto revertendo a cifra composta:
    1º) Desfaz transposição colunar
    2º) Desfaz substituição polialfabética (Vigenère)
    """
    chave_sub, chave_trans = derivar_chaves(chave_mestra)
    # Passo 1: Desfaz transposição
    texto_substituido = transposicao_decriptar(texto_cifrado, chave_trans)
    # Passo 2: Desfaz substituição
    texto_claro = vigenere_decriptar(texto_substituido, chave_sub)
    return texto_claro


# ==============================================================================
# INTERFACE INTERATIVA
# ==============================================================================

def validar_chave(chave):
    """Valida que a chave tem pelo menos 6 caracteres alfabéticos."""
    chave_limpa = ''.join(c for c in chave if c.isalpha())
    if len(chave_limpa) < 6:
        return False, "A chave deve ter pelo menos 6 caracteres alfabeticos."
    return True, chave_limpa


def menu():
    print("=" * 60)
    print("   CIFRA COMPOSTA: VIGENERE + TRANSPOSICAO COLUNAR")
    print("=" * 60)
    print()
    print("  [1] Encriptar texto")
    print("  [2] Decriptar texto")
    print("  [3] Demonstracao (encriptar e decriptar)")
    print("  [0] Sair")
    print()
    return input("Escolha uma opcao: ").strip()


def main():
    while True:
        opcao = menu()

        if opcao == '1':
            print("\n--- ENCRIPTADOR ---")
            texto = input("Digite o texto claro: ")
            chave = input("Digite a chave (minimo 6 letras): ")
            valida, chave_limpa = validar_chave(chave)
            if not valida:
                print(f"ERRO: {chave_limpa}")
                continue
            cifrado = encriptar(texto, chave_limpa)
            print(f"\nTexto cifrado:\n{cifrado}")
            print()

        elif opcao == '2':
            print("\n--- DECRIPTADOR ---")
            texto = input("Cole o texto cifrado: ")
            chave = input("Digite a chave (mesma usada na encriptacao): ")
            valida, chave_limpa = validar_chave(chave)
            if not valida:
                print(f"ERRO: {chave_limpa}")
                continue
            claro = decriptar(texto, chave_limpa)
            print(f"\nTexto decriptado:\n{claro}")
            print()

        elif opcao == '3':
            print("\n--- DEMONSTRACAO ---")
            texto = input("Digite o texto claro: ")
            chave = input("Digite a chave (minimo 6 letras): ")
            valida, chave_limpa = validar_chave(chave)
            if not valida:
                print(f"ERRO: {chave_limpa}")
                continue

            chave_sub, chave_trans = derivar_chaves(chave_limpa)
            print(f"\nChave mestra:       {chave_limpa}")
            print(f"Chave substituicao: {chave_sub}")
            print(f"Chave transposicao: {chave_trans}")

            # Passo a passo
            print(f"\nTexto original:     {texto}")
            apos_vigenere = vigenere_encriptar(texto, chave_sub)
            print(f"Apos Vigenere:      {apos_vigenere}")
            cifrado = transposicao_encriptar(apos_vigenere, chave_trans)
            print(f"Apos Transposicao:  {cifrado}")

            # Decriptação
            apos_destransp = transposicao_decriptar(cifrado, chave_trans)
            print(f"\nDesfaz Transposicao: {apos_destransp}")
            claro = vigenere_decriptar(apos_destransp, chave_sub)
            print(f"Desfaz Vigenere:     {claro}")

            if texto == claro:
                print("\n[OK] Texto recuperado com sucesso!")
            else:
                print("\n[FALHA] O texto recuperado nao corresponde ao original.")
            print()

        elif opcao == '0':
            print("Encerrando.")
            break
        else:
            print("Opcao invalida.\n")


if __name__ == '__main__':
    main()
