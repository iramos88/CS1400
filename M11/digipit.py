
#Isaac Ramos

class Digipit:
    def __init__(self, nombre: str) ->None:
        self.nombre = nombre
        self.felicidad = 100
        self.hambre = 100
        self.salud = 100
        self.edad = 0
        self.vivo= True

    def alimentar(self) -> None:
        self.hambre += 20
        self.salud += 5
        print(f"{self.nombre} ha sido alimentado.")

    def jugar(self) -> None:
        self.felicidad += 15
        self.hambre -= 10
        print(f"{self.nombre} ha jugado y está más feliz.")

    def pasear(self) -> None:
        self.salud += 15
        self.felicidad += 10
        self.hambre -= 5
        print(f"{self.nombre} ha salido a pasear.")   

    def pasar_tiempo(self) -> None:
        self.edad += 1
        self.hambre -= 5
        self.felicidad -= 5
        self.salud -= 5
        print(f"{self.nombre} ha pasado un tiempo y ahora tiene {self.edad} años.")     

     def verificar_estado(self) -> None:
        if self.hambre <= 0:
            self.vivo = False
            print("Tu DigiPet ha muerto de hambre.")
        elif self.salud <= 0:
            self.vivo = False
            print("Tu DigiPet ha muerto por enfermedad.")
        elif self.felicidad <= 0:
            self.vivo = False
            print("Tu DigiPet ha muerto de soledad/tristeza.")

    def mostrar_estado(self) -> None:
        print(
            f"\nEstado de {self.nombre} | Edad: {self.edad} | "
            f"Felicidad: {self.felicidad} | Comida: {self.hambre} | "
            f"Salud: {self.salud}"
        )
     