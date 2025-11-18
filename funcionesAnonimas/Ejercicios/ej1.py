peliculas = {}

ordenacion_valoracion = sorted(peliculas, key=lambda pelic: pelic["valoracion"])
print(ordenacion_valoracion)

ordenacion_alfabetica = sorted(peliculas, key=lambda pelic: pelic["nombre"])
print(ordenacion_alfabetica)

lista_nombres = list(map(lambda dic: dic["nombre"], peliculas))
print(lista_nombres)