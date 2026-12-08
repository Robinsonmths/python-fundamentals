"""
Faça um programa que peça um número correspondente a um determinado ano e em seguida informe se este ano é ou não bissexto.
4 anos = 1 bissexto
quando termina em 00 como 1900 são excessões
1. Divisível por 4: pode ser bissexto.
2. Se também for divisível por 100: não é bissexto.
3. Mas se for divisível por 400: volta a ser bissexto.
"""

#input
ano = int(input('Digite um ano para saber se e bissexto: '))


#conta
cont_1 = ano % 4
cont_2 = ano % 100
cont_3 = ano % 400

# decição
if cont_3 == 0:
    print(f'O ano {ano} é bissexto')
elif cont_2 == 0:
    print(f'O ano {ano} não e bissexto')
elif cont_1 == 0:
    print(f'O ano {ano} e bissexto')
else:
    print(f'O ano {ano} não e bissexto')