

import turtle
import random

pantalla = turtle.Screen()
pantalla.title("juegoParOImpar")
pantalla.bgcolor("lightblue")
pantalla.setup(width=800, height=600)

escritor = turtle.Turtle()
escritor.hideturtle()
escritor.color("black")
escritor.penup()
escritor.goto(0, 50)

jugador = turtle.Turtle()
jugador.hideturtle()
jugador.color("blue")
jugador.penup()
jugador.goto(0,-20)

puntos_jugador = 0
puntos_pc = 0

def mostrar_puntos():
    pantalla.clear()
    pantalla.bgcolor("lightblue")
    
    escritor.goto(0, 80)
    escritor.write("JUEGO PAR O IMPAR", align="center", font=("Arial", 24, "bold"))
    
    escritor.goto(0, 40)
    escritor.write(f"Puntos Jugador: {puntos_jugador}  Puntos PC: {puntos_pc}", align="center", font=("Arial", 18, "normal"))
    
    escritor.goto(0, 0)
    escritor.write("Elige Par o Impar", align="center", font=("Arial", 18, "bold"))

while True:
    mostrar_puntos()
    
    eleccion = pantalla.textinput("Par o Impar", "¿Eliges Par o Impar?").upper()
    if eleccion is None or eleccion.lower() == "salir":
        break
    eleccion = eleccion.lower()
    if eleccion not in ["par", "impar"]:    
        jugador.goto(0, -60)
        jugador.write("Elección inválida. Intenta de nuevo.", align="center", font=("Arial", 16, "normal"))
        pantalla.update()
        pantalla.ontimer(mostrar_puntos,1500) 
        continue
    num_jugador = pantalla.numinput("tu numero", "Elige un número del 1 al 5", 1,1,5)
    if num_jugador is None:
        break
    num_jugador = int(num_jugador)
    num_pc = random.randint(1, 5)   
    suma = num_jugador + num_pc
    resultado = "par" if suma % 2 == 0 else "impar"
    
    pantalla.clear()
    pantalla.bgcolor("lightblue")   
    escritor.goto(0, 60)
    escritor.write(f"Tu número: {num_jugador}  Número PC: {num_pc}", align="center", font=("Arial", 18, "normal"))
    escritor.goto(0, 30)
    escritor.write(f"PC sacó {num_pc}. La suma es {suma} ({resultado})", align="center", font=("Arial", 18, "normal "))  
    escritor.goto(0, 0)
    if eleccion == resultado:
        puntos_jugador += 1
        escritor.write("¡Ganaste esta ronda!", align="center", font=("Arial", 18, "normal"))
    else:
        puntos_pc += 1
        jugador.goto(0, -40)
        escritor.write("¡Perdiste esta ronda!", align="center", font=("Arial", 18, "normal"))

    pantalla.update()
    pantalla.ontimer(lambda: None, 2000)
    pantalla.delay(2000)
    
    seguir_jugando = pantalla.textinput("Continuar", "¿Quieres seguir jugando? (S/N)").upper()
    if seguir_jugando is None or seguir_jugando.lower() != "s":
        break
pantalla.clear()
pantalla.bgcolor("lightblue")
escritor.goto(0, 50)
escritor.write("Juego Terminado", align="center", font=("Arial", 24, "bold"))
escritor.goto(0, 0) 
escritor.write(f"Puntos Finales - Jugador: {puntos_jugador}  PC: {puntos_pc}", align="center", font=("Arial", 18, "normal"))
pantalla.update()
pantalla.mainloop()

pantalla.bye()