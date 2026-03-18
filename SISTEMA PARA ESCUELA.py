class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def mostrar_datos(self):
        print(f"Nombre: {self.nombre}, Edad: {self.edad}")

class Estudiante(Persona):
    def __init__(self, nombre, edad, grado):
        # Usamos super() para heredar los atributos del padre
        super().__init__(nombre, edad)
        self.grado = grado

    def mostrar_grado(self):
        print(f"Grado: {self.grado}")

# ========================================
# ENTORNO DE PRUEBA - SISTEMA DE ESCUELA
# ========================================

print("\n" + "="*50)
print("🎓 SISTEMA DE GESTIÓN DE ESTUDIANTES 🎓".center(50))
print("="*50 + "\n")

estudiante1 = Estudiante("Sebastian", 33, "Tercer Semestre")

print("▶ Datos del Estudiante:")
print("-" * 50)
estudiante1.mostrar_datos()  # Método heredado
estudiante1.mostrar_grado()  # Método propio
print("-" * 50)

print("\n✅ Prueba completada exitosamente\n")