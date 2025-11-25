def removeRegistro(arquivo, chave):
    # Lê o conteúdo do arquivo
    with open(arquivo, 'r', encoding='utf-8') as f:
        linhas = f.readlines()

    # Procurar e remover o registro com a chave especificada
    for i, linha in enumerate(linhas):
        if chave in linha and not linha.startswith('*'):  # Verifica se o registro não foi marcado como removido
            # Marca o registro como removido
            linhas[i] = '*' + linha
            return True  # Sucesso na remoção
    
    return False  # Caso a chave não seja encontrada ou já removida

def compactacaoDados(arquivo):
    # Lê o conteúdo do arquivo
    with open(arquivo, 'r', encoding='utf-8') as f:
        linhas = f.readlines()

    # Remove registros marcados com '*' (marcados como deletados)
    linhas_compactadas = [linha for linha in linhas if not linha.startswith('*')]

    # Salva o arquivo compactado (sem registros removidos)
    with open("anime-compacted.txt", 'w', encoding='utf-8') as f_saida:
        for linha in linhas_compactadas:
            f_saida.write(linha)

    print("Compactação concluída com sucesso!")

def main():
    arquivo = "anime-barra.txt"
    
    # Teste de remoção
    chave_para_remover = "Naruto Shippuuden"
    if removeRegistro(arquivo, chave_para_remover):
        print(f"Registro com chave '{chave_para_remover}' removido com sucesso.")
    else:
        print(f"Registro com chave '{chave_para_remover}' não encontrado ou já removido.")
    
    # Compactação após a remoção
    compactacaoDados(arquivo)

    # Verificar conteúdo após a compactação
    verificarConteudo('anime-compacted.txt')

def verificarConteudo(arquivo):
    with open(arquivo, 'r', encoding='utf-8') as f:
        for linha in f:
            print(linha.strip().encode('utf-8', errors='replace').decode('utf-8'))

if __name__ == "__main__":
    main()
