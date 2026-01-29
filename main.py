# This is a sample Python script.

# Press Ctrl+F5 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


import os
import subprocess

class Dashboard:
    # Clase principal del programa
    def __init__(self):
        # Ruta donde está el archivo Dashboard.py
        self.ruta_base = os.path.dirname(__file__)

        # Unidades del curso
        self.unidades = {
            '1': 'Unidad 1',
            '2': 'Unidad 2'
        }

    def mostrar_codigo(self, ruta_script):
        # Muestra el código del archivo seleccionado
        try:
            with open(ruta_script, 'r') as archivo:
                codigo = archivo.read()
                print("\n--- Código del archivo ---\n")
                print(codigo)
                return codigo
        except:
            print("No se pudo abrir el archivo.")
            return None

    def ejecutar_codigo(self, ruta_script):
        # Ejecuta el script seleccionado
        try:
            if os.name == 'nt':
                subprocess.Popen(['cmd', '/k', 'python', ruta_script])
            else:
                subprocess.Popen(['xterm', '-hold', '-e', 'python3', ruta_script])
        except:
            print("Error al ejecutar el archivo.")

    def menu_principal(self):
        # Menú principal del dashboard
        while True:
            print("\nMenú Principal")
            for key in self.unidades:
                print(f"{key} - {self.unidades[key]}")
            print("0 - Salir")

            opcion = input("Seleccione una opción: ")

            if opcion == '0':
                print("Programa finalizado.")
                break
            elif opcion in self.unidades:
                ruta = os.path.join(self.ruta_base, self.unidades[opcion])
                self.menu_unidad(ruta)
            else:
                print("Opción incorrecta.")

    def menu_unidad(self, ruta_unidad):
        # Muestra las carpetas de una unidad
        carpetas = [f.name for f in os.scandir(ruta_unidad) if f.is_dir()]

        while True:
            print("\nSubmenú")
            for i, carpeta in enumerate(carpetas, start=1):
                print(f"{i} - {carpeta}")
            print("0 - Regresar")

            opcion = input("Seleccione una carpeta: ")

            if opcion == '0':
                break
            try:
                indice = int(opcion) - 1
                if 0 <= indice < len(carpetas):
                    ruta = os.path.join(ruta_unidad, carpetas[indice])
                    self.menu_scripts(ruta)
                else:
                    print("Opción incorrecta.")
            except:
                print("Opción incorrecta.")

    def menu_scripts(self, ruta_carpeta):
        # Muestra los scripts disponibles
        scripts = [f.name for f in os.scandir(ruta_carpeta) if f.name.endswith('.py')]

        while True:
            print("\nScripts disponibles")
            for i, script in enumerate(scripts, start=1):
                print(f"{i} - {script}")
            print("0 - Regresar")

            opcion = input("Seleccione un script: ")

            if opcion == '0':
                break
            try:
                indice = int(opcion) - 1
                if 0 <= indice < len(scripts):
                    ruta_script = os.path.join(ruta_carpeta, scripts[indice])
                    codigo = self.mostrar_codigo(ruta_script)

                    if codigo:
                        ejecutar = input("¿Desea ejecutar el script? (1: Sí / 0: No): ")
                        if ejecutar == '1':
                            self.ejecutar_codigo(ruta_script)
                        input("\nPresione Enter para continuar...")
                else:
                    print("Opción incorrecta.")
            except:
                print("Opción incorrecta.")


# Inicio del programa
if __name__ == "__main__":
    app = Dashboard()
    app.menu_principal()

