def grep(arquivo, string):
    """
    Procura por uma string em um arquivo delimitado por vírgulas e retorna os registros onde ela aparece.

    :param arquivo: Caminho do arquivo texto.
    :param string: String a ser buscada.
    :return: Conjunto com os registros que contêm a string.
    """
    resultados = set()
    try:
        with open(arquivo, 'r', encoding='utf-8') as file:
            for linha in file:
                if string in linha:
                    resultados.add(linha.strip())  # Linha completa
    except FileNotFoundError:
        print(f"Erro: Arquivo '{arquivo}' não encontrado.")
    except Exception as e:
        print(f"Erro inesperado: {e}")
    return resultados

def grep_com_indices(arquivo, string):
    """
    Procura por uma string em um arquivo delimitado e retorna os registros e seus índices (linhas).

    :param arquivo: Caminho do arquivo texto.
    :param string: String a ser buscada.
    :return: Lista de tuplas (índice, registro).
    """
    resultados = []
    try:
        with open(arquivo, 'r', encoding='utf-8') as file:
            for index, linha in enumerate(file):
                if string in linha:
                    resultados.append((index, linha.strip()))
    except FileNotFoundError:
        print(f"Erro: Arquivo '{arquivo}' não encontrado.")
    except Exception as e:
        print(f"Erro inesperado: {e}")
    return resultados

def readRecordByRRN(file, RRN):
    """
    Lê um registro específico usando o RRN (Relative Record Number).

    :param file: Caminho do arquivo texto.
    :param RRN: Número relativo do registro (0 para o primeiro).
    :return: Registro correspondente ao RRN fornecido.
    """
    if RRN < 0:
        raise ValueError("O RRN deve ser um número inteiro não negativo.")
    try:
        with open(file, 'r', encoding='utf-8') as f:
            for current_rrn, linha in enumerate(f):
                if current_rrn == RRN:
                    return linha.strip().split(',')  # Retorna como uma lista de campos
        print(f"Registro com RRN {RRN} não encontrado.")
    except FileNotFoundError:
        print(f"Erro: Arquivo '{file}' não encontrado.")
    except Exception as e:
        print(f"Erro inesperado: {e}")
    return None

if __name__ == "__main__":
    # Teste para grep
    print("Testando grep:")
    registros = grep("animes.csv", "Naruto")
    if registros:
        for reg in registros:
            print(f"Registro encontrado: {reg}")
    else:
        print("Nenhum registro encontrado.")

    # Teste para grep_com_indices
    print("\nTestando grep_com_indices:")
    registros_indices = grep_com_indices("animes.csv", "One Piece")
    if registros_indices:
        for idx, reg in registros_indices:
            print(f"Linha {idx}: {reg}")
    else:
        print("Nenhum registro encontrado.")

    # Teste para readRecordByRRN
    print("\nTestando readRecordByRRN:")
    registro = readRecordByRRN("animes.csv", 1)
    if registro:
        print(f"Registro encontrado: {registro}")
    else:
        print("Nenhum registro encontrado.")