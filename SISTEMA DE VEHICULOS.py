class Vehiculo:
    def __init__(self, marca, año):
        self.marca = marca
        self.año = año

    def mostrar_vehiculo(self):
        print(f"Marca: {self.marca}, Año: {self.año}")

class Coche(Vehiculo):
    def __init__(self, marca, año, modelo):
        # Reutilizamos el constructor de Vehiculo
        super().__init__(marca, año)
        self.modelo = modelo

    def mostrar_modelo(self):
        print(f"Modelo: {self.modelo}")

# ========================================
# ENTORNO DE PRUEBA - SISTEMA DE VEHÍCULOS
# ========================================

print("\n" + "="*50)
print("🚗 SISTEMA DE GESTIÓN DE VEHÍCULOS 🚗".center(50))
print("="*50 + "\n")

mi_coche = Coche("Chevrolet", 2011, "Optra")

print("▶ Información del Vehículo:")
print("-" * 50)
mi_coche.mostrar_vehiculo()
mi_coche.mostrar_modelo()
print("-" * 50)

print("\n✅ Prueba completada exitosamente\n")