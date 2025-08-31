#EJERCICIO1
def obtenerEdad():
    while True:
        edad=int(input("Ingrese su edad "))
        if 0<edad<=125:
            return edad
        else:
            print("Ingrese una edad válida ")

def ObtenerPromedio():
    while True:
        promedio= float(input("Ingrese su promedio (0-10) "))
        if 0<=promedio<=10:
            return promedio
        else:
            print("Ingrese un promedio en el rango de 1 y 10 ")

def ObtenerIngresos():
    while True:
        ingresos=float(input("Ingrese sus ingresos familiares mensuales "))
        if ingresos>0:
            return ingresos
        else:
            print("Ingrese un número mayor de ingresos ")

nombre=input("Ingrese su nombre y apellido ")
edad=obtenerEdad()
promedio=ObtenerPromedio()
ingresos=ObtenerIngresos()

print(nombre, f",{edad} años")
print(f"Promedio: {promedio}")
print(f"Ingresos: {ingresos}")

if promedio<6:
    print("Resultado: Rechazado")
elif ingresos < 300000:
    print("Resultado: Beca Completa")
elif ingresos <= 600000:
    print("Resultado: Media Beca ")
else:
    print("Resultado: Rechazado")

#EJERCICIO2

def ObtenerDni():
    while True:
        dni=input("Ingrese su DNI ")
        if 0<len(dni)==8 and dni.isdigit():
            return dni
        else:
            print("Ingrese un número de DNI de 8 dígitos")

nombre=input("Ingrese su nombre y apellido ")
dni=ObtenerDni()
edad=int(input("Ingrese su edad "))
ObraSocial=input("¿Posee Obra social?[si/no] ").lower()
prioridad=int(input("Ingrese su prioridad médica (1). Emergencia (2). Urgente (3). Control "))

if prioridad ==1:
    print("Asignar inmediatamente a guardia")
elif prioridad ==2:
    if ObraSocial == "si":
        print("Turno en menos de 24h")
    elif ObraSocial == "no":
        print("Turno en menos de 48h")
elif prioridad == 3:
    if edad>65:
        print("Turno preferencial en 72h")
    else:
        print("Turno normal en 7 días")

#Ejercicio3 

def ObtenerCuit():
    while True:
        cuit=input("Ingrese su CUIT Ej: 20-12345678-2 ") 
        if len(cuit)==13:
            return cuit
        else:
            print("Ingrese un CUIT en números de 11 dígitos")

nombre = input("Ingrese su nombre y apellido ")
cuit=ObtenerCuit()
ingresos=float(input("Coloque sus ingresos mensuales "))
antiguedad=int(input("Ingrese su antiguedad laboral (en años) "))
historial=input("Ingrese su historial crediticio[bueno/regular/malo] ").lower()
monto=''

print(f"Cliente: {nombre}")
print(f"CUIT: {cuit}")
print(f"Ingresos: ${ingresos}")
print(f"Antiguedad: {antiguedad}")
print(f"Historial: {historial} ")


if historial == "malo":
    print("Monto aprobado: rechazo inmediato")
else: 
    if ingresos<200000:
        print("Monto aprobado: rechazado")
    elif ingresos >=200000 and antiguedad<2:
        print(f"Monto aprobado: $500000")
    elif ingresos >=200000 and antiguedad >= 2:
        if historial== "regular":
            print("Monto aprobado: $1000000")
        elif historial == "bueno":
            print(f"Monto aprobado: $3000000")

#Ejercicio4

nombre_completo=input("Ingrese su nombre completo ")
edad=int(input("Ingrese su edad "))
ingresos=float(input("Coloque sus ingresos anuales "))

menor_imp=10
medio_imp=20
mayor_imp=35

print(f"Nombre: {nombre_completo}")
print(f"Ingresos:$ {ingresos}")
print(f"Edad: {edad}")

if ingresos<500000:
    print("Impuesto final: No paga impuestos")
elif 500000<=ingresos<2000000:
    if edad > 65:
        print("Impuesto final: ", (ingresos*menor_imp/100)/2)
    else:
        print("Impuesto final: ", ingresos*menor_imp/100)
elif 2000000<=ingresos<5000000:
    if edad > 65:
        print("Impuesto final: ", (ingresos*medio_imp/100)/2)
    else:
        print("Impuesto final: ", ingresos*medio_imp/100)
elif 5000000<=ingresos:
    if edad > 65:
        print("Impuesto final: ", (ingresos*mayor_imp/100)/2)
    else:
        print("Impuesto final: ", ingresos*mayor_imp/100)

#Ejercicio5

def validar_nota():
    while True:
        nota=int(input("Ingrese la nota "))
        if 1<=nota<=10:
            print("nota válida")
            return nota
        else:
            print("Ingrese nota entre 1 y 10")

nota1=validar_nota()
nota2=validar_nota()
nota3=validar_nota()
promedio= nota1+nota2+nota3
promedio= promedio/3

if nota1<4 or nota2< 4 or nota3<4:
    print("Estado final:Desaprobado directo")
elif promedio < 6:
    print("Estado final: Desaprobado")
elif 6<=promedio<=7:
    print("Estado final: Aprobado con final")
elif promedio >=8:
    print("Estado final: Promocionado")

#Ejercicio6
saldo_inicial=50000
nombre=input("Ingrese su nombre completo ")
pin_correcto="123"

for i in range(3):
    pin=input("Ingrese un pin de 3 dígitos ")
    if pin == pin_correcto:
        print("Acceso concedido ")
        break
    else:
        print("Incorrecto, intente con otro pin")
else:
    print("Demasiados intentos ")
    exit()

while True:
    monto=input("ingrese un monto a retirar o escriba cancelar para cancelar la operación ")

    if monto.lower() == "cancelar":
        print("Operación calcelada. Adios ")
        break

    if not monto.isdigit():
        print("Ingrese un monto numérico ")
        continue

    monto=float(monto)

    if monto % 1000 != 0:
        print("Ingrese un monto múltipl0 de 1000")
        continue

    comision=0

    if monto>20000:
        print("Se aplicará una comision del 2%")
        comision=monto*0.02

    total=monto+comision
    saldo_inicial-=total

    if total > saldo_inicial:
        print("Fondos insuficientes para realizar la operación")
        continue

    print(f"Total de saldo: {saldo_inicial}")
    print(f"Comision: {comision}")
    print(f"Total retirado: {total}")

#Ejercicio7

nombre=input("Ingrese su nombre completo " )
edad=int(input("Ingrese su edad "))
experiencia=int(input("Ingrese sus años de experiencia "))

if edad<18:
    print("No puede conducir")
elif (edad>=18) and (experiencia<1):
    print("Principiante")
elif (edad>=21) and (1<=experiencia<=5):
    print("Conductor intermedio")
elif (edad>=30) and (experiencia>10):
    print("Conductor profesional")

#Ejercicio8
cliente=input("Ingrese su nombre completo ")
while True:
    cantidad=input("Ingrese la cantidad de productos. Escriba cancelar para finalizar ")
    
    if cantidad.lower() == "cancelar":
        print("Operacion cancelada")
        break
    
    if not cantidad.isdigit():
        print("Ingrese un número de productos ")
        continue
    
    cantidad=float(cantidad)
    
    if cantidad < 0:
        print("Ingrese una cantidad positiva de productos ")
        continue
    
    monto=input("Ingrese el monto de la compra ")

    if not monto.isdigit():
        print("Ingrese un monto numérico positivo")
        continue

    monto=float(monto)
    monto5=monto*0.05

    if monto < 0:
        print("Ingrese un monto positivo ")
        continue
    medio_pago=input("Ingrese un medio de pago [Efectivo, Debito, Credito, Mercado Pago] ").lower()

    if medio_pago == "efectivo":
        print("15% Dto")
        monto=monto-monto*0.15
    elif medio_pago == "debito":
        print("10% Dto")
        monto=monto-monto*0.10
    elif medio_pago == "credito":
        print("5% Recargo")
        monto=monto+monto*0.05
    elif medio_pago == "mercado pago":
        if monto > 10000:
            print("20% Dto mercado superó los 10000")
            monto=monto-monto*0.20
        else:
            pass

    if cantidad > 10:
        print("Dto 5%, llevando más de 10 productos")
        monto=monto-monto5
        
    
    
    print(f"Importe final: {monto}")































