def calculadora (num1,num2,op):
    print("bienvenido a mi calculadora")
    if op == 1:
        print(f"el resultado de la suma es: {num1 + num2}")
    elif op == 2:
        print(f"el resultado de la resta es: {num1 - num2}")
    elif op == 3:
        print(f"el resultado de la multiplicacion es igual: {num1 * num2}")
    elif op == 4:
            print(f"el resultado de la division es igual: {num1 / num2}")
    else:
         print("operacion no valida")


numero1 = float(input("ingrese el primer numero: "))
numero2 = float(input("ingrese el segundo numero: "))
opc = int(input("ingrese la operacion \n 1. suma \n 2. resta\n 3. multiplicacion\n 4. division\n opcion:"))

calculadora(numero1,numero2,opc)
            