def TTR(texto: str):
    todo = len(texto.split())
    unico = len(set(texto.split()))
    return unico / todo


if __name__ == "__main__":
    print(TTR("Hola que tal, me encanta comer pastel, hashtag me encanta comer pastel. Es muy rico y delicioso ñamñam"))