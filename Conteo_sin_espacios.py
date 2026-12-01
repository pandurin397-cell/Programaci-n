def cont_caract_no_espacios(texto:str):
    
    return len(texto.replace(" ",""))

if __name__ == "__main__":
    print(len(cont_caract_no_espacios("Hello. Esto. No. es cierto? verdad?")))
