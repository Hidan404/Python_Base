frase = "Eu sou  um imortal"

dict_ = {}

for letra in frase:
    dict_[letra] = dict_.get(letra, 0) + 1
    print(dict_[letra])

print(dict_)    