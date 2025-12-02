'''
Peça a temperatura em ºC e diga se esta frio (<18),
agradável (18 - 30) ou quente (>30)
'''
t = int(input("temperatura: "))
if t < 18:
    print (f"{t}° frio") 
elif t <=30:  
    print(f"{t}º esta agradavel")
else:  
     print (f" {t}º está quente") 
