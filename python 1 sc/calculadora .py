print("primer Numero")
a = float(input("> "))
b = float(input("> "))

suma = a + b
resta = a - b
multiplicasion = a * b
if b == 0:
    division = "esta indefinido"
else:
    division = a / b
potencia = a**b
modulo = a%b

print(f"""
      suma {suma}
      resta {resta}
      multiplicasion {multiplicasion}
      division {division}
      potencia {potencia}
      modulo {modulo}
      """)