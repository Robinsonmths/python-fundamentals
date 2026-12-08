"""
Faça um programa que peça uma data no formato dd/mm/aaaa 
e determine se a mesma é uma data válida.
"""
# 1.input
data = input('Digite uma data (dd/mm/aaaa): ')

# 2.separação e conversao
partes = data.split('/')# separando pela barra
dia = int(partes[0]) 
mes = int(partes[1]) 
ano = int(partes[2])

# 3. regras do calendario
meses_31 = [1, 3, 5, 7, 8, 10, 12]
meses_30 = [4, 6, 9, 11]
valid_m = mes >= 1 and mes <= 12 

# 4.calculo bissexto
cont_1 = ano % 4
cont_2 = ano % 100
cont_3 = ano % 400

# 5.descisao bissexto
if cont_3 == 0:
    bissexto = True 
elif cont_2 == 0:
    bissexto = False 
elif cont_1 == 0:
    bissexto = True 
else:
    bissexto = False 

# 6. decisao mês
if mes in meses_31:
    dia_mes = 31
elif mes in meses_30:
    dia_mes = 30
else:
    if bissexto == True:
        dia_mes = 29
    else:
        dia_mes = 28
valid_d = dia >= 1 and dia <= dia_mes

# 7. dias para mes
data_valida = valid_d and valid_m
print (data_valida)