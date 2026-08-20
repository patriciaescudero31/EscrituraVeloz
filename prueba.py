import tkinter as tk

ventana = tk.Tk()

ventana.title("Prueba de Escritura Veloz")

texto = tk.Label(ventana, text="Escribe esta frase lo más rápido posible")
#Una Label es simplemente un texto que aparece en la ventana.

texto.pack() #Esto coloca el elemento dentro de la ventana.

entrada = tk.Text(ventana, height=5, width=50) #Crea una caja de texto.
#height Altura (número de líneas). 
#Width Anchura aproximada de caracteres.
entrada.pack()

def comprobar():
    texto_escrito = entrada.get("1.0", tk.END)
    print(texto_escrito)


boton = tk.Button(ventana, text="Comprobar", command=comprobar)
boton.pack()

ventana.mainloop()

'''Elemento	Para qué sirve
Tk()	Crear la ventana principal
Label	Mostrar texto
Text	Escribir texto largo
Button	Crear botones
Entry	Entrada de una línea
Frame	Agrupar elementos'''