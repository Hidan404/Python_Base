from classe_json import ler_json, pessoa


pessoas2 = pessoa(**ler_json())
print("\n",pessoas2)