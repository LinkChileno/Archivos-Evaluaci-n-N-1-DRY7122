import json

# 1. Abrir el archivo
with open('/home/devasc/labs/devnet-src/parsing/myfile.json', 'r') as file:
    # 2. Cargar JSON en una variable llamada ourjson
    ourjson = json.load(file)

# 3. Imprimir el token y el tiempo que queda
print("Token:", ourjson["token"])
print("Tiempo antes de expirar (segundos):", ourjson["expires_in"])
