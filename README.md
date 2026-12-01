# Programa de estadísticas básicas de un texto
Permite obtener estadísticas de lenguaje básicas de un archivo de tipo .txt. El programa habilita la selección de un archivo ubicado en el equipo local del usuario. Se divide el código en dos secciones: las distintas secciones de funciones y el panel principal, donde todas las funciones son llamadas.

# ¿Qué cuenta el programa?
Se mostrará la lista de las funciones y su utilidad en el programa:
* **Contador de palabras**
      :Cuenta cuántas palabras hay en el texto de entrada.
* **Contador de oraciones**
      :Conteo total de oraciones
* **Longitud promedio de palabras**
      :Calcula el promedio de caracteres que tiene una palabra
* **Longitud promedio de oraciones**
      :Calcula el promedio de palabras que tiene cada oración.
* **Limpieza y tokenización**
      :Normaliza el texto y lo divide en tokens.
* **Filtrado de stop words**
      :Elimina las palabras vacías o muy comunes que aportan poca carga semántica por sí solas
* **Cálculo de Diversidad Léxica**
      :Mide la variedad del vocabulario del texto relacionando las palabras únicas con el total de palabras
* **Análisis de frecuencia**
      :Cuenta cuántas veces aparece cada palabra relevante y obtiene las 5 con mayor frecuencia.
* **Diccionario de polaridad**
      :Analiza el sentimiento general de un texto. Le asigna un valor de 1 a las palabras marcadas como positivas, -1 a las marcadas como negativas y 0 a las marcadas como neutrales.

# Panel Principal
En el programa, el panel principal (con el nombre de 'main') es el lugar encargado de juntar la variedad de funciones del programa. Aquí es donde es regresado el resultado final. Las distintas funciones son importadas al panel principal.

# Usos posibles
## Reseñas y comentarios
Este código permite obtener información importante de un texto antes de leerlo. Más allá de la curiosidad de conocer estadísticas de un libro, ayuda a comparar distintas versiones de un libro y obtener conclusiones entre editoriales y versiones de un escrito.

# Limitaciones
La mayor limitación es la lengua en la que el código está dirigido. Las listas de palabras vacías y de polaridad solamente obtienen palabras en español. Si es elegido un texto en inglés se observa que las palabras más comunes son artículos y pronombres. Esta limitante facilmente puede ser sobrellevada, simplemente aumentando a las listas, las palabras correctas en el lenguaje deseado.

# Pruebas
El texto fue puesto a prueba con cuatro textos diversos entre sí. Pedro Páramo de Juan Rulfo; El Aleph de Jorge Luis Borges; La República de Platón y Hamlet de William Shakespeare. Los primeros tres textos se encuentran en español. Hamlet fue descargado en inglés para observar el resultado. Todos son archivos de tipo .txt.
