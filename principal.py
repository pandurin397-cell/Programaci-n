from lector import selec_arch
from Conteo_palabras import conteo_palabras
from Conteo_sin_espacios import cont_caract_no_espacios
from Conteo_caracteres import conteo_caracteres
from Conteo_oraciones import conteo_oraciones
from Filtrado_palabras_vacías import top_palabras
from TTR import TTR
from Diccionario_de_polaridad import sentimiento
ruta = selec_arch()
with open(ruta, "r", encoding="utf-8") as archivo:
    texto = archivo.read()
    print(f"Número total de palabras: {conteo_palabras(texto)}")
    print(f"Número total de oraciones: {conteo_oraciones(texto)}")
    print(f"Número total de caracteres: {conteo_caracteres(texto)}")
    print(f"Número total de caracteres sin espacios: {cont_caract_no_espacios(texto)}")
    print(f"Relación palabras únicas entre totales: {TTR(texto)}")
    print("\nLas 5 palabras más repetidas:")
    for palabra, veces in top_palabras(texto, 5):
        print(f"  {palabra}: {veces}")
    print(f"Sentimiento general del texto: {sentimiento(texto)}")