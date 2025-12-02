"""
O usuário digita o nome e a media:
O algoritio mostra se:
Média >= 7 = Aprovado
Média >= 5 = "Recuperação"
Média < 5 = "Reprovado"
'''
Nome = input("nome: ")
media = float(input("Média: ))
if média >= 7:
    print(f"{nome} tem média {media} e esta aprovado)
elif média >= 5: 
    print(f"{nome} tem média {media} e esta em recuperação)
else: < 5:
    print(f"{nome} não tem média {media} e esta reprovado)

