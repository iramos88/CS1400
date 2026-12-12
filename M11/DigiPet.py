class DigiPet:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        self.felicidad = 100
        self.hambre = 100
        self.salud = 100
        self.edad = 0
        self.vivo = True

    def jugar(self) -> None:
        self.felicidad += 15
        self.hambre -= 5
        print(f"{self.nombre} jugó y está más feliz.")

    def alimentar(self) -> None:
        self.hambre += 20
        self.salud += 5
        print(f"{self.nombre} comió.")

    def pasear(self) -> None:
        self.salud += 15
        self.felicidad += 10
        self.hambre -= 10
        print(f"{self.nombre} salió a pasear.")

    def pasar_tiempo(self) -> None:
        self.edad += 1
        self.felicidad -= 5
        self.hambre -= 7
        self.salud -= 4
        self.felicidad = min(self.felicidad, 120)
        self.hambre = min(self.hambre, 120)
        self.salud = min(self.salud, 120)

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


def main() -> None:
    nombre = input("¿Cómo se llama tu DigiPet? ").strip()
    if not nombre:
        nombre = "DigiPet"

    mascota = DigiPet(nombre)

    while mascota.vivo:
        mascota.mostrar_estado()
        print("\n1. Jugar\n2. Alimentar\n3. Pasear\n4. Salir")
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            mascota.jugar()
        elif opcion == "2":
            mascota.alimentar()
        elif opcion == "3":
            mascota.pasear()
        elif opcion == "4":
            print("¡Gracias por cuidar a tu DigiPet!")
            break
        else:
            print("Opción no válida.")
            continue

        mascota.pasar_tiempo()
        mascota.verificar_estado()


if __name__ == "__main__":
    main()

c:\Users\elder\OneDrive\Documents\DIGIPIT.pdf
