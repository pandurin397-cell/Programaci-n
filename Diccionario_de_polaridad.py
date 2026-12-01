import re

polaridad = {
    "bueno": 1, "buena": 1, "excelente": 1, "genial": 1, "feliz": 1,
    "alegre": 1, "amor": 1, "encanta": 1, "gusta": 1, "hermoso": 1,
    "hermosa": 1, "mejor": 1, "increíble": 1, "maravilloso": 1,
    "fascinante": 1, "agradable": 1, "éxito": 1, "justo": 1,
    "malo": -1, "mala": -1, "terrible": -1, "horrible": -1, "triste": -1,
    "odio": -1, "peor": -1, "feo": -1, "fea": -1, "aburrido": -1,
    "miedo": -1, "dolor": -1, "fracaso": -1, "injusto": -1, "molesto": -1,
    "libro": 0, "casa": 0, "día": 0, "texto": 0,
}

negaciones = {"no", "nunca", "jamás", "tampoco", "ni"}


def sentimiento(texto):
    palabras = re.findall(r"\w+", texto.lower())
    positivas = 0
    negativas = 0

    for i, palabra in enumerate(palabras):
        valor = polaridad.get(palabra, 0)
        if valor == 0:
            continue
        elif valor > 0:
            positivas += 1
        else:
            negativas += 1

    puntaje = positivas - negativas
    if puntaje > 0:
        etiqueta = "positivo"
    elif puntaje < 0:
        etiqueta = "negativo"
    else:
        etiqueta = "neutro"

    return etiqueta, positivas, negativas


if __name__ == "__main__":
    print(sentimiento("Me gusta este libro, es bueno pero el final fue triste"))
    print(sentimiento("No me gusta, es una historia aburrida"))
    print(sentimiento("Hoy fui a la casa"))