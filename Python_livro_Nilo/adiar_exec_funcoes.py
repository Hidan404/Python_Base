import requests


def chamar_api_publica(url):
    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            dados = response.json()

            print(f"CEP: {dados['cep']}")
            print(dados)

            return dados

        else:
            print(f"Erro {response.status_code}: CEP não encontrado ou inválido.")
            return None

    except requests.RequestException as erro:
        print(f"Erro ao consultar a API: {erro}")
        return None


def executar_funcoes(funcao, *args):
    resultado = funcao(*args)
    return resultado


cep = input("Digite o CEP: ").strip().replace("-", "")

url = f"https://brasilapi.com.br/api/cep/v2/{cep}"

resultado = executar_funcoes(chamar_api_publica, url)
