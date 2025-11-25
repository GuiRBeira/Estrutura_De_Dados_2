import pandas as pd

# Método 1: Escrita de registros de tamanho fixo com campos variados (|)
def escritaMetodo01(input_csv, output_txt):
    # Ler o arquivo CSV
    data = pd.read_csv(input_csv, header=None)
    
    # Descobrir o maior registro
    maior_tamanho = max(data.apply(lambda x: len('|'.join(x.astype(str))), axis=1))
    
    # Abrir o arquivo para escrita com codificação UTF-8
    with open(output_txt, 'w', encoding='utf-8') as output_file:
        for _, row in data.iterrows():
            linha = '|'.join(row.astype(str))
            preenchimento = maior_tamanho - len(linha)
            linha += '*' * preenchimento  # Caracter especial para preenchimento
            output_file.write(linha + '\n')

def leituraMetodo01(input_txt):
    with open(input_txt, 'r', encoding='utf-8') as input_file:
        for linha in input_file:
            print(linha.strip())  # Exibe a linha sem espaços extras

# Método 2: Quantidade fixa de campos
def escritaMetodo02(input_csv, output_txt):
    data = pd.read_csv(input_csv, header=None)
    with open(output_txt, 'w', encoding='utf-8') as output_file:
        linha_unica = '|'.join(data.astype(str).values.flatten())
        output_file.write(linha_unica)

def leituraMetodo02(input_txt, id_registro):
    if id_registro is None:
        id_registro = 1  # Valor padrão
    with open(input_txt, 'r', encoding='utf-8') as input_file:
        conteudo = input_file.read()
        campos = conteudo.split('|')  # Divide o conteúdo em campos
        # Calcula os índices para o registro solicitado
        num_campos = 41  # Quantidade fixa de campos
        inicio = (id_registro - 1) * num_campos
        fim = id_registro * num_campos
        # Extrai o registro
        registro = campos[inicio:fim]
        print(registro)  # Exibe o registro solicitado


# Método 3: Prefixando o tamanho do registro
def escritaMetodo03(input_csv, output_txt):
    data = pd.read_csv(input_csv, header=None)
    with open(output_txt, 'w', encoding='utf-8') as output_file:
        for _, row in data.iterrows():
            linha = '|'.join(row.astype(str))
            tamanho = len(linha)
            output_file.write(f"{tamanho:03}{linha}")

def leituraMetodo03(input_txt):
    with open(input_txt, 'r', encoding='utf-8') as input_file:
        while True:
            prefixo = input_file.read(3)
            if not prefixo:
                break
            tamanho = int(prefixo)
            registro = input_file.read(tamanho)
            print(registro.split('|'))

# Método 4: Uso de índices
def escritaMetodo04(input_csv, output_txt, indice_txt):
    with open(input_csv, 'r', encoding='utf-8') as input_file, \
         open(output_txt, 'w', encoding='utf-8') as output_file, \
         open(indice_txt, 'w', encoding='utf-8') as indice_file:
        
        # Variável para rastrear o índice inicial de cada linha
        indice_atual = 0
        
        for linha in input_file:
            linha = linha.strip()  # Remove espaços extras e quebras de linha
            tamanho_linha = len(linha) + 1  # Inclui o separador '#' no tamanho
            
            # Escreve a linha no arquivo de saída com separador '#'
            output_file.write(linha + '#')
            
            # Escreve o índice no arquivo de índices
            indice_file.write(f"{indice_atual:03d}\n")  # Formata com 3 dígitos
            
            # Atualiza o índice para o próximo registro
            indice_atual += tamanho_linha

def leituraMetodo04(output_txt, indice_txt, id_registro):
    with open(indice_txt, 'r', encoding='utf-8') as indice_file:
        indices = list(map(int, indice_file.readlines()))
    with open(output_txt, 'r', encoding='utf-8') as output_file:
        inicio = 0 if id_registro == 1 else indices[id_registro - 2]
        fim = indices[id_registro - 1]
        output_file.seek(inicio)
        print(output_file.read(fim - inicio).strip('#'))

# Função main
if __name__ == "__main__":
    input_csv = "animes.csv"
    escritaMetodo01(input_csv, "metodo1.txt")
    leituraMetodo01("metodo1.txt")

    escritaMetodo02(input_csv, "metodo2.txt")
    leituraMetodo02("metodo2.txt", id_registro=2)

    escritaMetodo03(input_csv, "metodo3.txt")
    leituraMetodo03("metodo3.txt")

    escritaMetodo04(input_csv, "metodo4.txt", "indice.txt")
    leituraMetodo04("metodo4.txt", "indice.txt", id_registro=2)
