import sys

class Heroi:
    """Representa um herói com atributos baseados no dataset."""
    def __init__(self, linha_dados, atributos):
        valores = linha_dados.split('|')
        for atributo, valor in zip(atributos, valores):
            setattr(self, atributo, valor)
    
    def obter_chave(self):
        """Retorna o valor da chave como inteiro para ordenação."""
        return int(self.key)

    def to_string(self):
        """Retorna o registro como uma string sem preenchimento de espaços extras."""
        values = [str(getattr(self, attr, '')) for attr in self.__dict__.keys()]
        return '|'.join(values)

#########################################################################################################################

class Sorter:
    """Classe para encapsular os métodos de ordenação."""
    
    @staticmethod
    def quick_sort(registros, crescente):
        """Ordena os registros usando Quick Sort."""
        if len(registros) <= 1:
            return registros
        pivo = registros[0]
        menores = [r for r in registros[1:] if (r.obter_chave() <= pivo.obter_chave()) == crescente]
        maiores = [r for r in registros[1:] if (r.obter_chave() > pivo.obter_chave()) == crescente]
        return Sorter.quick_sort(menores, crescente) + [pivo] + Sorter.quick_sort(maiores, crescente)

    @staticmethod
    def insertion_sort(registros, crescente):
        """Ordena os registros usando Insertion Sort."""
        for i in range(1, len(registros)):
            registro_chave = registros[i]
            j = i - 1
            while j >= 0 and (registro_chave.obter_chave() < registros[j].obter_chave()) == crescente:
                registros[j + 1] = registros[j]
                j -= 1
            registros[j + 1] = registro_chave
        return registros

    @staticmethod
    def merge_sort(registros, crescente):
        """Ordena os registros usando Merge Sort."""
        if len(registros) <= 1:
            return registros
        meio = len(registros) // 2
        esquerda = Sorter.merge_sort(registros[:meio], crescente)
        direita = Sorter.merge_sort(registros[meio:], crescente)
        return Sorter._merge(esquerda, direita, crescente)

    @staticmethod
    def _merge(esquerda, direita, crescente):
        resultado = []
        while esquerda and direita:
            if (esquerda[0].obter_chave() <= direita[0].obter_chave()) == crescente:
                resultado.append(esquerda.pop(0))
            else:
                resultado.append(direita.pop(0))
        resultado.extend(esquerda or direita)
        return resultado

    @staticmethod
    def heap_sort(registros, crescente):
        """Ordena os registros usando Heap Sort."""
        import heapq
        heap = [registro.obter_chave() for registro in registros]
        heapq.heapify(heap)
        chaves_ordenadas = [heapq.heappop(heap) for _ in range(len(heap))]
        if not crescente:
            chaves_ordenadas.reverse()
        registros_ordenados = [r for chave in chaves_ordenadas for r in registros if r.obter_chave() == chave]
        return registros_ordenados

#########################################################################################################################

class ConfigInterpreter:
    """Classe para interpretar opções de configuração do cabeçalho."""

    @staticmethod
    def interpretar_cabecalho(linha_cabecalho):
        """Interpreta as opções de ordenação do cabeçalho."""
        opcoes = dict(opcao.split('=') for opcao in linha_cabecalho.split(','))
        metodo_ordenacao = opcoes.get('SORT', '')
        ordem = opcoes.get('ORDER', 'C').upper()
        if metodo_ordenacao not in {'Q', 'M', 'H', 'I'} or ordem not in {'C', 'D'}:
            raise ValueError("Opções de SORT ou ORDER inválidas.")
        return metodo_ordenacao, ordem
    
#########################################################################################################################

class FileHandler:
    """Classe para manipular leitura e escrita de arquivos."""

    @staticmethod
    def carregar_arquivo(arquivo_entrada):
        """Lê o arquivo e retorna o cabeçalho, os atributos e os registros."""
        try:
            with open(arquivo_entrada, 'r', encoding='utf-8') as arquivo:
                linhas = arquivo.readlines()
        except FileNotFoundError:
            raise ValueError(f"Arquivo '{arquivo_entrada}' não encontrado.")
        
        if len(linhas) < 2:
            raise ValueError("O arquivo deve conter pelo menos duas linhas: cabeçalho e atributos.")
        
        # Extrair cabeçalho, atributos e registros
        cabecalho = linhas[0].strip()  # Primeira linha é o cabeçalho
        atributos = linhas[1].strip().split(',')  # Segunda linha é a lista de atributos
        registros = [linha.strip() for linha in linhas[2:]]  # Demais linhas são os registros
        
        if not atributos:
            raise ValueError("A linha de atributos está vazia ou mal formatada.")
        
        if not registros:
            raise ValueError("O arquivo não contém registros para ordenar.")
        
        # Validar cada registro
        for i, registro in enumerate(registros, start=3):
            valores = registro.split('|')
            if len(valores) != len(atributos):
                raise ValueError(f"Erro no registro da linha {i}: número de valores incompatível com os atributos.")

        return cabecalho, atributos, registros

    @staticmethod
    def salvar_arquivo(arquivo_saida, atributos, registros):
        try:
            with open(arquivo_saida, 'w', encoding='utf-8') as arquivo:
                arquivo.write(','.join(atributos) + '\n')
                for registro in registros:
                    arquivo.write(registro.to_string() + '\n')
        except IOError:
            raise ValueError(f"Erro ao tentar salvar o arquivo '{arquivo_saida}'. Verifique as permissões.")
                
#########################################################################################################################

class SortingApp:
    """Classe principal para a aplicação de ordenação."""

    @staticmethod
    def processar_ordenacao(arquivo_entrada, arquivo_saida):
        try:
            # Carregar dados do arquivo
            cabecalho, atributos, registros = FileHandler.carregar_arquivo(arquivo_entrada)
            
            # Converter os registros em objetos Heroi
            registros = [Heroi(linha, atributos) for linha in registros]
            
            # Interpretar o cabeçalho
            metodo_ordenacao, ordem = ConfigInterpreter.interpretar_cabecalho(cabecalho)
            crescente = ordem == 'C'

            # Escolher o método de ordenação
            if metodo_ordenacao == 'Q':
                registros_ordenados = Sorter.quick_sort(registros, crescente)
            elif metodo_ordenacao == 'I':
                registros_ordenados = Sorter.insertion_sort(registros, crescente)
            elif metodo_ordenacao == 'M':
                registros_ordenados = Sorter.merge_sort(registros, crescente)
            elif metodo_ordenacao == 'H':
                registros_ordenados = Sorter.heap_sort(registros, crescente)
            else:
                raise ValueError("Método de ordenação inválido.")

            # Salvar os registros ordenados
            FileHandler.salvar_arquivo(arquivo_saida, atributos, registros_ordenados)
        
        except ValueError as e:
            mensagem_erro = f"Erro: {e}"
            # Registrar o erro diretamente no arquivo de saída
            with open(arquivo_saida, 'a', encoding='utf-8') as arquivo:
                arquivo.write(mensagem_erro + '\n')
            sys.exit(1)
        except Exception as e:
            mensagem_erro = f"Erro inesperado: {e}"
            # Registrar o erro diretamente no arquivo de saída
            with open(arquivo_saida, 'a', encoding='utf-8') as arquivo:
                arquivo.write(mensagem_erro + '\n')
            sys.exit(1)

#########################################################################################################################

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python ordenacao_por_chaves.py <arquivo_entrada> <arquivo_saida>")
        sys.exit(1)
        
    arquivo_entrada = sys.argv[1]
    arquivo_saida = sys.argv[2]
    SortingApp.processar_ordenacao(arquivo_entrada, arquivo_saida)
