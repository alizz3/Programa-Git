"""Lista de servicios del Taller de Motos Doble Rueda."""

SERVICIOS = {
    "Cambio de aceite": 35000,
    "Ajuste de frenos": 25000,
    "Revision general": 45000,
    "Lavado de moto": 15000,
}


def mostrar_servicios():
    print("Servicios del Taller Doble Rueda")
    for nombre, precio in SERVICIOS.items():
        print(f"- {nombre}: ${precio:,}")


if __name__ == "__main__":
    mostrar_servicios()
