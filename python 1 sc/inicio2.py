print("Cuantas horas trabajaste)")
horas = int(input(">"))

print("Cuantas ganas por hora?)")
ganancia = int(input(">"))

ganancia_total= ganancia * horas

print("Tu Ganancia Total es de:")
print(ganancia_total)

print(f"Teniendo en cuenta tus horas trabajadas: {horas}, y tu ganas por hora es: {ganancia}, tu ganancia total es de: {ganancia_total}")

print("Eres Millonario" if ganancia >= 100 else "ballerina capuccina mimimi"  )