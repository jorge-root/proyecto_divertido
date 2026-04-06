numero = 1

while True:

    
    
  try:
    #codigo_que_puede_fallar
      contador = int(input("dame un numero para para contar"))
      if contador <0:
         print("da un numero positivo")
         
      else:
         contador -=1
         
      
      break

  except:
    #que_hacer_si_falla
    print("ese no es un numero")

while contador>=0:
   
   print (contador)
   contador-=1
    


    