nombre = 10
print("nombre =", nombre, "id =", id(nombre))

nombre = nombre + 5
print("nombre après réaffectation =", nombre, "id =", id(nombre))

liste = [1, 2, 3]
id_avant = id(liste)
liste.append(4)
print("liste =", liste, "même id ?", id_avant == id(liste))

# Conversions & vérifications
print(float("7.5"), bool("False"), str(1234))
age: int = 20
print("isinstance int ?", isinstance(age, int))
