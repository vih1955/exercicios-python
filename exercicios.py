# Questão 1: Função com parâmetros opcionais
def calcular_preco(valor, desconto=0, taxa=0):
    valor_com_desconto = valor * (1 - desconto / 100)
    valor_final = valor_com_desconto * (1 + taxa / 100)
    return valor_final

# Questão 2: Função com número variável de argumentos
def media(*numeros):
    if not numeros:
        return 0
    return sum(numeros) / len(numeros)

# Questão 3: Função retornando múltiplos valores
def estatisticas(lista):
    if not lista:
        return None, None, None
    maior = max(lista)
    menor = min(lista)
    media_val = sum(lista) / len(lista)
    return maior, menor, media_val

# Questão 4: Função com escopo e variável global
contador = 0

def incrementar():
    global contador
    contador += 1

# Questão 5: Função como parâmetro (Alta Ordem)
def aplicar_operacao(lista, funcao):
    return [funcao(item) for item in lista]

# --- Testes das Funções ---

if __name__ == "__main__":
    print("Questão 1:", calcular_preco(100, desconto=10, taxa=5))

    print("Questão 2:", media(5, 10, 15))

    maior, menor, med = estatisticas()
    print(f"Questão 3: Maior: {maior}, Menor: {menor}, Média: {med}")

    for _ in range(5):
        incrementar()
    print("Questão 4: Contador após 5 chamadas:", contador)

    def dobro(x):
        return x * 2
    print("Questão 5:", aplicar_operacao(, dobro))