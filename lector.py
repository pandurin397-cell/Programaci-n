import tkinter as tk
from tkinter import filedialog

def selec_arch(titulos="Selecciona un archivo", tipos=None):

    if tipos is None:
        tipos=[("Todos los archivos", "*.*")]
    
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    
    ruta = filedialog.askopenfilename(title=titulos, filetypes=tipos)
    
    root.destroy()
    return ruta if ruta else None

if __name__=="__main__":
    ruta=selec_arch()
    print("Ruta seleccionada:", ruta)
        