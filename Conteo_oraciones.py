import re

def conteo_oraciones(texto: str):
    return len(re.split(r'(?<=[.!?])\s+', texto.strip()))

if __name__ == "__main__":
    print(len(conteo_oraciones("Hello. Esto. No. es cierto? verdad?")))
    