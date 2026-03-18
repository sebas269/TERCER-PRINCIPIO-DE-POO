class Animal:
    def __init__(self, nombre, especie):
        self.nombre = nombre
        self.especie = especie

    def describir(self):
        print(f"Animal: {self.nombre}, Especie: {self.especie}")

class Perro(Animal):
    def __init__(self, nombre, especie, raza):
        super().__init__(nombre, especie)
        self.raza = raza

    def mostrar_raza(self):
        print(f"Raza: {self.raza}")

# ========================================
# ENTORNO DE PRUEBA - CLÍNICA VETERINARIA
# ========================================

print("\n" + "="*50)
print("🐾 CLÍNICA VETERINARIA - SISTEMA DE GESTIÓN 🐾".center(50))
print("="*50 + "\n")

mi_perro = Perro("Max", "Canino", "Labrador")

print("▶ Información del Paciente:")
print("-" * 50)
mi_perro.describir()
mi_perro.mostrar_raza()
print("-" * 50)

print("\n✅ Prueba completada exitosamente\n")