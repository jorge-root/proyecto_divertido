
a=0
b=0
c=0
d=0

def funcionSUMA():
   subdato1=int(input("dame el primer numero:  "))
   subdato2=int(input("dame el segundo numero:  "))
   SUMAresultado= subdato1 + subdato2
   print(f"la suma de los datos es:  {SUMAresultado}")
   return subdato1,subdato2

def funcionRESTA():
   subdato1=int(input("dame el primer numero:  "))
   subdato2=int(input("dame el segundo numero:  "))
   RESTAresultado= subdato1 - subdato2
   print(f"la suma de los datos es:  {RESTAresultado}")





def menu(opcion):

    #numero = input("da un numero para contar:  ")
    opcion = str(input("dame una opcion a) suma b) resta c) contador \n"))
    

    if opcion  =="a":
       funcionSUMA()
    elif opcion=="b":
       funcionRESTA()
    elif opcion=="c":
       while True:
          numero=input("dame el numero que quieres contar: ")
          try:
             
             numero=int(numero)
                     #llamar a una funcion donde contine el ciclo
             funcionCONTADOR(numero)
             break
          except:
             print("no es un numero")
       
           
       
    

    else:
       print("la iformacion que me das no es opcion")

    return  opcion
    




def funcionCONTADOR (numero):

    if numero>0:
      while numero >0:
        numero -=1
        print(numero)

    else:
      while numero <0:
          numero +=1
          print(numero)

menu (b)
funcionCONTADOR(a)







        
        

    
         
         
        

