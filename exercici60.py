#60.- Demanem a l'usuari una cadena de números separats per comes.
# Emmagatzemarem cada número en una llista i mostrarem per pantalla la posició i el valor del mínim,
# la posició i el valor del màxim, i la mitjana aritmètica de tots ells.

nums = []
num = input("Introdueix una serie de números: ")
numss = num.split(",")
for num in numss:
    nums.append(int(num))
pminim = nums.index(min(nums))
pmax = nums.index(max(nums))
minim = min(nums)
maxim = max(nums)
media = sum(nums) / len(nums)
print(f"La posició i el valor del minim és: {pminim} i el valor és: {minim}")
print(f"La posició i el valor del maxim és: {pmax} i el valor és: {maxim}")
print(f"La mitjana aritmètica de tots els números és: {media}")

