# def imprimir_nome ():
#     print('Gustavo')
# imprimir_nome()
#############################
# def maior_numero (a,b,c):
#     if a > b and a > c:
#         return a
#     elif b > a and b > c:
#         return b
#     else:
#         return c
# resultado = maior_numero(5,9,2)
# print(resultado)
#############################
# def criar_vetor ():
#     return [0] * 5
# vetor = criar_vetor()
# print(vetor)
#############################
# def media_numeros (lista):
#     return sum(lista / len(lista))
# resultado = media_numeros([10,20,30])
# print(resultado)
#############################
# def inverta (texto):
#     print(texto[::-1])
# inverta('Gustavo')
#############################
# def imprimir (matriz):
#     print(matriz[0][0])
#     print(matriz[1][1])
#     print(matriz[2][2])
# matriz = [
#         [1,2,3],
#         [4,5,6],
#         [7,8,9]
#     ]
# imprimir(matriz)
#############################
# def somar_elementos (lista):
#     return sum(lista)
# resultado = somar_elementos([2,4,6])
# print(resultado)
#############################
# def e_palindromo (texto):
#     return texto == texto[::-1]
# print(e_palindromo('ana'))
# print(e_palindromo('Python'))
############################
# def maior_elemento (lista):
#     return max(lista)
# print(maior_elemento([1,7,14,21]))
############################
# def contar_caracteres (palavra, caractere):
#     contador = 0
#     for letra in palavra:
#         if letra == caractere:
#             contador += 1
#     return contador
# print(contar_caracteres('banana', 'a'))
#############################
# def soma (a,b):
#     return a + b
# def subtração (a,b):
#     return a - b
# def multiplicação (a,b):
#     return a * b
# def divisao(a,b):
#     if b == 0:
#         return 'ERRO: Divisão por zero'
#     return a/b
# def menu():
#     print('\n--- Calculadora ---')
#     print('1 - Soma')
#     print('2 - Subtração')
#     print('3 - Multiplicação')
#     print('4 - Divisão')
#     print('5 - Sair')
#
# while True:
#     menu()
#     opcao = int(input('Escolha uma opção:'))
#     if opcao == 5:
#         print('Saindo...')
#         break
#     if opcao >= 1 and opcao <= 4:
#         a = float(input('Digite o primeiro numero:'))
#         b = float(input('Digite o segundo numero:'))
#
#         if opcao == 1:
#             print(f'Resultado:{soma(a,b)}')
#         elif opcao == 2:
#             print(f'Resultado:{subtração(a,b)}')
#         elif opcao == 3:
#             print(f'Resultado:{multiplicação(a,b)}')
#         elif opcao == 4:
#             print(f'Resultado:{divisao(a,b)}')
#     else:
#         print('Opção invalida')