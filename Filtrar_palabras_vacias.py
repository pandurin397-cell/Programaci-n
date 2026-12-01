#Empty words
import re
from collections import Counter

stopwords_es = [
    "a", "al", "algo", "algunas", "algunos", "ante", "antes", "como", "con", "contra",
    "cual", "cuando", "de", "del", "desde", "donde", "durante", "e", "el", "ella",
    "ellas", "ellos", "en", "entre", "era", "erais", "eran", "eras", "eres", "es",
    "esa", "esas", "ese", "eso", "esos", "esta", "estaba", "estaban", "estado", "estamos",
    "estar", "estas", "este", "esto", "estos", "estoy", "fue", "fueron", "fui", "ha",
    "había", "han", "hasta", "hay", "la", "las", "le", "les", "lo", "los",
    "me", "mi", "mis", "mucho", "muchos", "muy", "más", "nada", "ni", "no",
    "nos", "nosotros", "nuestra", "nuestro", "o", "os", "otra", "otro", "otros", "para",
    "pero", "poco", "por", "porque", "que", "quien", "quienes", "qué", "se", "ser",
    "si", "sin", "sobre", "sois", "somos", "son", "soy", "su", "sus", "también",
    "te", "tengo", "ti", "tiene", "tienen", "todo", "todos", "tu", "tus", "un",
    "una", "uno", "unos", "vosotros", "y", "ya", "yo", "él"
]

stopwords_set = set(stopwords_es)


def palabrasVacias(texto):
    resultado = []
    for palabra in re.findall(r"\w+", texto.lower()):
        if palabra not in stopwords_set:
            resultado.append(palabra)
    return resultado


def top_palabras(texto, n=5):
    return Counter(palabrasVacias(texto)).most_common(n)


if __name__ == "__main__":
    prueba = "Me llamo Luis y tengo 20 años. Luis estudia, Luis programa y Luis pinta."
    print(palabrasVacias(prueba))
    print(top_palabras(prueba, 3))