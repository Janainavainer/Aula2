'''
Peça ao usuário para inserir o sexo (M ou F) e mostre a mensagem se m = masculino, f = feminino ou outros se nenhuma opção for M ou F;
'''
sexo = input("digite o sexo (M/F): ").upper()
if sexo == "M":
    print("Masculino")
elif sexo == "F":
    print ("Feminino")
else:
    print ("outros")
    
