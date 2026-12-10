
# Programa: Gestion de Motocicletas de Emergencia
# Asignatura: Programacion Orientada a Objetos

# Definicion de la clase
class MotocicletaEmergencia:

    # Constructor y atributos
    def __init__(self, marca, modelo, codigo, estado):
        self.marca = marca
        self.modelo = modelo
        self.codigo = codigo
        self.estado = estado

    # Metodo para mostrar la informacion
    def mostrar_informacion(self):
        print("\n--- INFORMACION DE LA MOTOCICLETA ---")
        print("Marca:", self.marca)
        print("Modelo:", self.modelo)
        print("Codigo:", self.codigo)
        print("Estado:", self.estado)

    # Metodo para cambiar el estado operativo
    def cambiar_estado(self, nuevo_estado):
        self.estado = nuevo_estado
        print("El estado de la motocicleta",
              self.codigo, "cambio a:", self.estado)


# Creacion de dos objetos de la clase
moto1 = MotocicletaEmergencia(
    "Kawasaki", "kl 650", "DELTA-001", "Operativa"
)

moto2 = MotocicletaEmergencia(
    "Susuki", "vstrom 650", "MTR-002", "En mantenimiento"
)


# Ejecucion del programa
print("SISTEMA DE GESTION DE MOTOCICLETAS DE EMERGENCIA")

# Mostrar informacion de los objetos
moto1.mostrar_informacion()
moto2.mostrar_informacion()

# Cambiar el estado de una motocicleta
moto2.cambiar_estado("Operativa")

# Mostrar nuevamente la informacion
moto2.mostrar_informacion()
