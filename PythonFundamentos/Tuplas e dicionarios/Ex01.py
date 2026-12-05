    #1. Crie uma tupla com as coordenadas (latitude, longitude) de uma cidade, desempacote em duas variáveis e mostre cada uma. Depois tente mudar um valor e explique o erro que aparece.

cordenadas = (40.7128, -74.0060)  # Exemplo: coordenadas de Santa Catarina
latitude, longitude = cordenadas
print("Latitude:", latitude)
print("Longitude:", longitude)


cordenadas.remove(40.7128)  
print(cordenadas)
cordenadas.pop(0)

