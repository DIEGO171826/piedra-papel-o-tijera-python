import random
import json
from datetime import datetime


class Participante:
    def __init__(self, nombre):
        self.__nombre = nombre
        self.__puntos = 0

    def obtener_nombre(self):
        return self.__nombre

    def obtener_puntos(self):
        return self.__puntos

    def agregar_punto(self):
        self.__puntos += 1

    def seleccionar_jugada(self):
        while True:
            try:
                opcion = input(
                    "\nSelecciona Piedra, Papel o Tijera: "
                ).capitalize()

                if opcion not in ("Piedra", "Papel", "Tijera"):
                    raise ValueError

                return opcion

            except ValueError:
                print("❌ Entrada incorrecta. Intenta nuevamente.")


class Computadora(Participante):

    def seleccionar_jugada(self):
        opciones = ["Piedra", "Papel", "Tijera"]
        return random.choice(opciones)


class Juego:

    def __init__(self, usuario, cpu):
        self.usuario = usuario
        self.cpu = cpu
        self.registro = []

    def evaluar_ronda(self, jugada_usuario, jugada_cpu):

        if jugada_usuario == jugada_cpu:
            return "Empate"

        combinaciones = {
            "Piedra": "Tijera",
            "Papel": "Piedra",
            "Tijera": "Papel"
        }

        if combinaciones[jugada_usuario] == jugada_cpu:
            self.usuario.agregar_punto()
            return self.usuario.obtener_nombre()

        self.cpu.agregar_punto()
        return self.cpu.obtener_nombre()

    def iniciar(self, total_rondas):

        contador = 1

        while contador <= total_rondas:

            print(f"\n========== RONDA {contador} ==========")

            jugada_usuario = self.usuario.seleccionar_jugada()
            jugada_cpu = self.cpu.seleccionar_jugada()

            ganador = self.evaluar_ronda(
                jugada_usuario,
                jugada_cpu
            )

            print(f"{self.usuario.obtener_nombre()}: {jugada_usuario}")
            print(f"CPU: {jugada_cpu}")
            print(f"Ganador: {ganador}")

            self.registro.append({
                "ronda": contador,
                "nombre_jugador": self.usuario.obtener_nombre(),
                "jugada_jugador": jugada_usuario,
                "jugada_cpu": jugada_cpu,
                "ganador": ganador
            })

            contador += 1

        self.guardar_datos()
        self.resumen_final()

    def guardar_datos(self):

        informacion = {
            "fecha": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
            "partidas": self.registro
        }

        try:
            with open("partidas.json", "w", encoding="utf-8") as archivo:
                json.dump(
                    informacion,
                    archivo,
                    indent=4,
                    ensure_ascii=False
                )

            print("\n💾 Historial almacenado correctamente en partidas.json")

        except Exception as error:
            print("❌ No fue posible guardar el archivo.")
            print(error)

    def resumen_final(self):

        victorias_jugador = self.usuario.obtener_puntos()
        victorias_cpu = self.cpu.obtener_puntos()

        empates = sum(
            1 for ronda in self.registro
            if ronda["ganador"] == "Empate"
        )

        print("\n========== RESULTADOS ==========")
        print(f"Victorias jugador: {victorias_jugador}")
        print(f"Victorias CPU: {victorias_cpu}")
        print(f"Empates: {empates}")

        if victorias_jugador > victorias_cpu:
            print(
                f"\n🏆 Campeón: {self.usuario.obtener_nombre()}"
            )

        elif victorias_cpu > victorias_jugador:
            print("\n🏆 Campeón: CPU")

        else:
            print("\n🤝 El torneo terminó empatado.")


def ejecutar():

    print("===== PIEDRA, PAPEL O TIJERA =====")

    nombre = input("Ingresa tu nombre: ")

    while True:
        try:
            rondas = int(
                input("Número de rondas a jugar: ")
            )

            if rondas <= 0:
                raise ValueError

            break

        except ValueError:
            print(
                "❌ Debes ingresar un número entero positivo."
            )

    jugador = Participante(nombre)
    cpu = Computadora("CPU")

    partida = Juego(jugador, cpu)
    partida.iniciar(rondas)


if __name__ == "__main__":
    ejecutar()