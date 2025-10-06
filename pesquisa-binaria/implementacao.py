def exibir_tentativa(baixo, alto, meio, chute, num, item):
  print("Baixo:", baixo)
  print("Alto:", alto)
  print("Posição do Meio:", meio)
  print("Número Chute:", chute)
  if chute == item:
    print(f'O numero está na posição {meio} e foi encontrado na tentativa {num}')

def pesquisa_binaria(lista, item):
  baixo = 0
  alto = len(lista) - 1
  num = 1

  while baixo <= alto:
    print()
    print(f"Tentativa de número {num}")
    meio = (baixo + alto) // 2
    chute = lista[meio]
  
    if chute == item:
      return exibir_tentativa(baixo, alto, meio, chute, num, item)

    if chute > item:
      num += 1
      exibir_tentativa(baixo, alto, meio, chute, num, item)
      alto = meio - 1

    else:
      num += 1
      exibir_tentativa(baixo, alto, meio, chute, num, item)
      baixo = meio + 1
  return None

lista = [1, 3, 5, 7, 9]

print(pesquisa_binaria(lista, 9))