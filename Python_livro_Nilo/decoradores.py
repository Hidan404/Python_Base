import time

def medir_tempo(func):
    def wrapper(*args, **kwargs):
        inicio = time.time()
        resultado = func(*args, **kwargs)
        fim = time.time()
        print(f"Tempo de execução: {fim - inicio:.6f} segundos")
        return resultado
    return wrapper


@medir_tempo
def somar(a, b):
    time.sleep(1)  # Simula uma operação demorada
    return a + b



print(somar(5, 10))  # Chama a função decorada



def operacao(func):
    def wrapper(*args, **kwargs):
        print("Operacoes de calculadora")
        operacoes = ["Soma", "Subtração", "Multiplicação", "Divisão"]
        for op in operacoes:
            if op == "Soma":
                resultado = func(*args, **kwargs)
                print(f"{op}: {resultado}")
                break
            elif op == "Subtração":
                resultado = func(*args, **kwargs)
                print(f"{op}: {resultado}")
                break
            elif op == "Multiplicação":
                resultado = func(*args, **kwargs)
                print(f"{op}: {resultado}")
                break
            elif op == "Divisão":
                resultado = func(*args, **kwargs)
                print(f"{op}: {resultado}")
                break
        return resultado
    return wrapper

@operacao
def calcular(operacao, a, b):
    if operacao == "Soma":
        return a + b
    elif operacao == "Subtração":
        return a - b
    elif operacao == "Multiplicação":
        return a * b
    elif operacao == "Divisão":
        return a / b
op = input("Digite a operação (Soma, Subtração, Multiplicação, Divisão): ")
print(calcular(op, 10, 5))