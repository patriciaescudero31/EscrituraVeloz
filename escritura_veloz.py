'''Prueba de Escritura Veloz
La idea de este proyecto es crear un programa que evalúe cuan rápido puedes escribir
una oración de manera precisa. Este programa puede requerir crear una interfaz gráfica
de usuario (GUI) mediante el módulo tkinter. Si eres nuevo en las GUI,
este ejemplo es una buena introducción, ya que tan solo necesitas crear una serie
de etiquetas simples, botones y campos de entrada para crear una ventana.
Puedes usar el módulo timeit de Python para manejar el aspecto de temporización de
nuestra prueba de escritura, y el módulo random para seleccionar aleatoriamente una
frase de prueba.
'''

import tkinter as tk
import random
import time

class TypingTest:

    def __init__(self):

        self.frases = [
            "Python es un lenguaje de programación",
            "Estoy aprendiendo programación orientada a objetos",
            "Las interfaces gráficas son interesantes"
        ]

        self.frase_actual = ""       # Guarda la frase seleccionada
        self.tiempo_inicio = None    # Guarda el inicio del tiempo
        self.tiempo_fin = None       # Guarda el final del tiempo

    def elegir_frase(self):

        self.frase_actual = random.choice(self.frases)  # Elige frase aleatoria

    def iniciar(self):

        self.tiempo_inicio = time.time()  # Guarda el momento de inicio

    def terminar(self):

        self.tiempo_fin = time.time()  # Guarda el momento final

    def comprobar_texto(self, texto_usuario):

        if texto_usuario.strip() == self.frase_actual:  # Compara textos
            return "Correcto"
        else:
            return "Incorrecto"

    def calcular_resultados(self):

        if self.tiempo_inicio is None:  # Comprueba si se inició la prueba
            return 0

        tiempo_total = self.tiempo_fin - self.tiempo_inicio  # Segundos totales

        numero_palabras = len(self.frase_actual.split())  # Cuenta palabras

        minutos = tiempo_total / 60  # Convierte segundos a minutos

        velocidad = numero_palabras / minutos  # Palabras por minuto

        return {
            "tiempo": tiempo_total,
            "velocidad": velocidad
        }


class App:

    def __init__(self, prueba):

        self.prueba = prueba  # Guarda el objeto TypingTest

        self.ventana = tk.Tk()  # Crea ventana
        self.ventana.title("Prueba de Escritura Veloz")

        self.crear_ventana()

    def crear_ventana(self):

        self.texto = tk.Label(
            self.ventana,
            text=self.prueba.frase_actual
        )  # Muestra la frase
        self.texto.pack()

        self.entrada = tk.Text(
            self.ventana,
            height=5,
            width=50
        )  # Zona donde escribe el usuario
        self.entrada.pack()

        boton_inicio = tk.Button(
            self.ventana,
            text="Empezar",
            command=self.iniciar_prueba
        )  # Inicia cronómetro
        boton_inicio.pack()

        boton_comprobar = tk.Button(
            self.ventana,
            text="Comprobar",
            command=self.comprobar
        )  # Comprueba resultado
        boton_comprobar.pack()

        self.resultado = tk.Label(
            self.ventana,
            text=""
        )  # Muestra resultados
        self.resultado.pack()

    def iniciar_prueba(self):

        self.prueba.iniciar()  # Llama al inicio del tiempo

    def comprobar(self):

        self.prueba.terminar()  # Para el tiempo

        texto_usuario = self.entrada.get("1.0", tk.END)  # Obtiene texto escrito

        resultado_comprobacion = self.prueba.comprobar_texto(texto_usuario)

        resultado = self.prueba.calcular_resultados()

        self.resultado.config(
            text=f"{resultado_comprobacion}\n"
                 f"Tiempo: {resultado['tiempo']:.2f} segundos\n"
                 f"Velocidad: {resultado['velocidad']:.2f} palabras/minuto"
        )


def main():

    prueba = TypingTest()  # Crea la lógica de la prueba

    prueba.elegir_frase()  # Selecciona frase aleatoria

    app = App(prueba)  # Conecta App con TypingTest

    app.ventana.mainloop()  # Mantiene abierta la ventana



if __name__ == "__main__":
    main()


'''
self → pertenece al objeto.

Pasar prueba a App → conecta objetos entre clases.

Flujo:
1. TypingTest guarda frases y calcula resultados.
2. App crea la ventana y recoge lo que escribe el usuario.
3. App llama a TypingTest para comprobar y calcular.
4. App muestra el resultado.

TypingTest → lógica de la prueba.
App → interfaz gráfica.
'''