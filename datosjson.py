import json

with open('myfile.json', 'r') as json_file:
    
    ourjson = json.load(json_file)

token_val = ourjson.get("access_token", "No encontrado")
expires_val = ourjson.get("expires_in", "No encontrado")

print(f"El valor del token es: {token_val}")
print(f"Tiempo restante para que caduque (segundos): {expires_val}")

