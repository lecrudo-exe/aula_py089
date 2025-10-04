def busca(lista, chave):
    for i in range(len(lista)):
        if chave == lista[i]:
            return i
    return -1

lista = [3, 5, 1, 20, 13]
chave = 5
resultado = busca(lista, chave)
print(f"Posição encontrada: {resultado}")
input("Pressione Enter para sair...")  # Mantém a janela aberta