# def busca(lista, chave):
#     for i in range(len(lista)):
#         if chave == lista[i]:
#             return i
#     return -1
#
# lista = [3, 5, 1, 20, 13]
# chave = 5
# resultado = busca(lista, chave)
# print(f"Posição encontrada: {resultado}")
#
# def busca_binaria(lista, chave):
#     inicio = 0
#     fim = len(lista) - 1
#
#     while inicio <= fim:
#         meio = (inicio + fim) // 2
#         if chave == lista[meio]:
#             return meio
#         elif chave < lista[meio]:
#             fim = meio - 1
#         else:
#             inicio = meio + 1
#     return -1
#
# lista_ordenada = [4, 5, 12, 14, 15, 47, 68]
# chave = 7
#
# print(lista_ordenada)
# print("Buscando:", chave)
# print()
#
# resultado = busca_binaria(lista_ordenada, chave)
#
# if resultado != -1:
#     print(f" Elemento {chave} encontrado na posição {resultado}")
# else:
# #     print(f"-1")
# import matplotlib.pyplot as plt
#
# x = [0,1,2,3,4]
# y = [0,1,2,3,4]
#
# plt.plot(x,y, marker="o", linestyle='--')
# plt.title("titulo de grafico")  
# plt.xlabel("eixo x")
# plt.ylabel("eixo y")
# plt.grid(True)
# plt.show()
import matplotlib.pyplot as plt
import numpy as np

matriz_rgb = [
    [[0, 0, 0], [255, 255, 255], [0, 0, 0]],
    [[255, 255, 255], [0, 0, 0], [255, 255, 255]],
    [[0, 0, 0], [255, 255, 255], [0, 0, 0]]
]

# Converter para array numpy e normalizar para 0-1
matriz_normalizada = np.array(matriz_rgb) / 255.0

plt.imshow(matriz_normalizada)
plt.axis("off")
plt.show()