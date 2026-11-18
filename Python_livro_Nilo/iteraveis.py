lista = ["hidan", "konan", "kakashi", "naruto", "sasuke"]

iterar = lista.__iter__()

for i in range(len(lista)):
    try:
        print(next(iterar))
    except StopIteration:
        print("Fim da iteração")   


def generator():
    for i in range(10):
        yield i
                   

print(list(generator()))        


from pathlib import Path

caminho = Path(__file__).parent / "entrada.txt"
def abrir_arquivo() -> str:
    with open(caminho, "r") as arquivo:
        for linha in arquivo:
            yield linha.strip()

print(list(abrir_arquivo()))            

def gen1():
    yield 1
    yield 2
    yield 3

def gen2():
    yield from gen1()
    yield 4
    yield 5    

for i in gen2():
    print(i)    



def dividir(dividendo, divisor)-> float:
    try:
        yield dividendo / divisor
    except ZeroDivisionError:
        yield "Divisão não pode ser por zero"   
    except Exception as e:
        yield  f"Erro: {e}"     


print(list(dividir(10,0)))


def multiplicar(n1, n2):
    try:
        yield n1 * 2
    except Exception as e:
        yield f"Erro: {e}"    

print(list(multiplicar(2, 8)))
