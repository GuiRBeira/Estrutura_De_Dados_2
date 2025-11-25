import random
import sys
import time
import os
from colorama import Fore, init

#Aluno: Guilherme Ricardo Beira
#RA: 2270080

#versão do python usada: 3.13.0
# Inicializa o colorama para funcionar corretamente em diferentes plataformas

def bubbleSort(arr, crescent=True):
    comparisons = 0
    trade = True
    while trade:
        trade = False
        for i in range(len(arr) - 1):
            comparisons += 1
            if crescent and (arr[i] > arr[i + 1]):
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                trade = True
    return arr, comparisons

def insertionSort(arr):
    comparisons = 0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
            comparisons += 1
        arr[j + 1] = key
    return arr, comparisons

def mergeSort(vetor, inicio=0, fim=None):
    if fim is None:
        fim = len(vetor) - 1
    comparisons = _mergeSort(vetor, inicio, fim)
    return vetor, comparisons

def _mergeSort(vetor, inicio, fim):
    comparisons = 0
    if inicio < fim:
        meio = (inicio + fim) // 2
        comparisons += _mergeSort(vetor, inicio, meio)
        comparisons += _mergeSort(vetor, meio + 1, fim)
        comparisons += merge(vetor, inicio, meio, fim)
    return comparisons

def merge(vetor, inicio, meio, fim):
    esquerda = vetor[inicio:meio + 1]
    direita = vetor[meio + 1:fim + 1]
    i = 0
    j = 0
    k = inicio
    comparisons = 0
    while i < len(esquerda) and j < len(direita):
        comparisons += 1
        if esquerda[i] <= direita[j]:
            vetor[k] = esquerda[i]
            i += 1
        else:
            vetor[k] = direita[j]
            j += 1
        k += 1
    while i < len(esquerda):
        vetor[k] = esquerda[i]
        i += 1
        k += 1
    while j < len(direita):
        vetor[k] = direita[j]
        j += 1
        k += 1
    return comparisons

def selectionSort(vetor):
    comparisons = 0
    for i in range(len(vetor)):
        menor = i
        for j in range(i + 1, len(vetor)):
            comparisons += 1
            if vetor[menor] > vetor[j]:
                menor = j
        vetor[i], vetor[menor] = vetor[menor], vetor[i]
    return vetor, comparisons

def quickSort(arr, start=0, end=None):
    if end is None:
        end = len(arr) - 1
    comparisons = _quickSort(arr, start, end)
    return arr, comparisons

def _quickSort(arr, start, end):
    comparisons = 0
    if start < end:
        pivot_index, comps = partition(arr, start, end)
        comparisons += comps
        comparisons += _quickSort(arr, start, pivot_index - 1)
        comparisons += _quickSort(arr, pivot_index + 1, end)
    return comparisons

def partition(arr, start, end):
    pivot = arr[end]
    i = start - 1
    comparisons = 0
    for j in range(start, end):
        comparisons += 1
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[end] = arr[end], arr[i + 1]
    return i + 1, comparisons

def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    comparisons = 0

    if left < n:
        comparisons += 1
        if arr[left] > arr[largest]:
            largest = left

    if right < n:
        comparisons += 1
        if arr[right] > arr[largest]:
            largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        additional_comparisons = heapify(arr, n, largest)
        comparisons += additional_comparisons

    return comparisons

def heapSort(arr):
    comparisons = 0
    n = len(arr)

    for i in range(n // 2 - 1, -1, -1):
        comparisons += heapify(arr, n, i)

    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]
        comparisons += heapify(arr, i, 0)

    return arr, comparisons

def shellSort(arr):
    comparisons = 0
    n = len(arr)
    gap = n // 2  # Define o intervalo inicial
    
    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            # Faz a inserção direta dos elementos com o intervalo atual
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
                comparisons += 1
            arr[j] = temp
        gap //= 2  # Reduz o intervalo
    return arr, comparisons


init(autoreset=True)

def is_file_empty(file_path):
    return os.path.getsize(file_path) == 0

def write_to_output_file(output_file, message):
    try:
        with open(output_file, "a") as outfile:
            outfile.write(message)
    except IOError as e:
        print(f"Erro de I/O ao acessar o arquivo de saída '{output_file}': {e}")
        sys.exit(1)

######################################################################################
# Esse trecho é apenas para a estilizacao de uma barra de progresso
def print_progress_bar(iteration, total, prefix='', suffix='', length=50, fill='█'):
    """Exibe uma barra de progresso colorida no terminal"""
    percent = f"{100 * (iteration / float(total)):.1f}"
    filled_length = int(length * iteration // total)
    bar = fill * filled_length + '-' * (length - filled_length)

    # Colorir a barra
    filled_bar = Fore.GREEN + fill * filled_length  # Barra preenchida em verde
    empty_bar = Fore.YELLOW + '-' * (length - filled_length)  # Barra vazia em amarelo
    bar = filled_bar + empty_bar
    prefix = Fore.CYAN + prefix
    if iteration == 7:
        percent = Fore.GREEN + percent
        suffix = "Completo "
        suffix = Fore.CYAN + suffix
    # Exibe a barra com a porcentagem
    print(f'\r{prefix} {bar} {percent}%: {suffix}', end='\r')
    if iteration == total: 
        print()
######################################################################################

# Mapeamento dos nomes dos algoritmos de ordenação
algorithms = {
    1: "Insertion Sort",
    2: "Selection Sort",
    3: "Bubble Sort",
    4: "Merge Sort",
    5: "Quick Sort",
    6: "Heap Sort",
    7: "Shell Sort"
}

def generateArray(num, method):
    """ Gera um vetor de acordo com o método especificado """
    if method == 'c':
        return list(range(1, num + 1))  # Crescente
    elif method == 'd':
        return list(range(num, 0, -1))  # Decrescente
    elif method == 'r':
        return [random.randint(0, 32000) for _ in range(num)]  # Aleatório

def run_sorting_algorithm(algorithm, array):
    """ Executa o algoritmo de ordenação e mede o tempo """
    start_time = time.time()
    if algorithm == 1:
        sorted_array, comparisons = insertionSort(array)
    elif algorithm == 2:
        sorted_array, comparisons = selectionSort(array)
    elif algorithm == 3:
        sorted_array, comparisons = bubbleSort(array)
    elif algorithm == 4:
        sorted_array, comparisons = mergeSort(array)
    elif algorithm == 5:
        sorted_array, comparisons = quickSort(array)
    elif algorithm == 6:
        sorted_array, comparisons = heapSort(array)
    elif algorithm == 7:
        sorted_array, comparisons = shellSort(array)
    else:
        raise ValueError("Método de ordenação inválido.")
    end_time = time.time()
    duration_ms = (end_time - start_time) * 1000  # Converte para milissegundos
    return sorted_array, comparisons, duration_ms

def main():
    if len(sys.argv) != 3:
        print("Uso correto: python main.py <entrada.txt> <saida.txt>")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    try:
        open(output_file, "w").close()  # Limpa o arquivo de saída

        # Verifica se o arquivo de entrada está vazio
        if is_file_empty(input_file):
            write_to_output_file(output_file, "Arquivo vazio!\n")
            sys.exit(1)

        with open(input_file, "r") as file:
            lines = file.readlines()

            # Verifica e lê as primeiras linhas do arquivo
            try:
                num = int(lines[0].strip())  # Número de elementos do array
                method = lines[1].strip()  # Método de geração do array
                if num < 0:
                    write_to_output_file(output_file, "Tamanho do vetor negativo detectado!\n")
                    sys.exit(1)
                if method not in ['c', 'd', 'r']:
                    write_to_output_file(output_file, "Método inválido. Usando o valor padrão 'r' para randômico.\n")
                    method = 'r'

                # Gera o array
                array = generateArray(num, method)
                if array is None:
                    sys.exit(1)

                # Executa os algoritmos de ordenação
                total_algorithms = 7
                for a in range(7):
                    try:
                        # Gera uma cópia do array para o algoritmo atual
                        copy_array = array.copy()

                        # Executa o algoritmo de ordenação
                        sorted_array, comparisons, duration_ms = run_sorting_algorithm(a + 1, copy_array)
                        algorithm_name = algorithms[a + 1]  # Obtém o nome do algoritmo

                        # Escreve os resultados no arquivo de saída
                        write_to_output_file(
                            output_file, 
                            f"{algorithm_name}: {sorted_array} {comparisons} comp, {duration_ms:.4f} ms\n"
                        )

                        # Atualiza a barra de progresso com cores
                        print_progress_bar(a + 1, total_algorithms, prefix='Progresso', suffix='Incompleto', length=30)

                    except Exception as e:
                        write_to_output_file(output_file, f"Erro ao executar o algoritmo {a+1}: {e}\n")

            except (ValueError, IndexError) as e:
                write_to_output_file(output_file, "Arquivo invalido!\n")

    except FileNotFoundError:
        write_to_output_file(output_file, f"Arquivo {input_file} nao encontrado.\n")

if __name__ == "__main__":
    main()
