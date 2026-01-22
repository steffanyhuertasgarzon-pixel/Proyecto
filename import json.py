import json
from datetime import datetime, date


# =========================
# CLASE TAREA
# =========================
class Tarea:
    def __init__(self, titulo, fecha_limite):
        self.titulo = titulo
        self.fecha_limite = datetime.strptime(fecha_limite, "%Y-%m-%d").date()
        self.completada = False
        self.prioridad = self.calcular_prioridad()

    def calcular_prioridad(self):
        dias_restantes = (self.fecha_limite - date.today()).days

        if dias_restantes < 0:
            return "URGENTE (ATRASADA)"
        elif dias_restantes <= 2:
            return "ALTA"
        elif dias_restantes <= 5:
            return "MEDIA"
        else:
            return "BAJA"

    def actualizar_prioridad(self):
        self.prioridad = self.calcular_prioridad()

    def to_dict(self):
        return {
            "titulo": self.titulo,
            "fecha_limite": self.fecha_limite.strftime("%Y-%m-%d"),
            "completada": self.completada
        }


# =========================
# GESTOR DE TAREAS
# =========================
class GestorTareas:
    def __init__(self):
        self.tareas = []
        self.cargar_datos()

    # ---------- Persistencia ----------
    def cargar_datos(self):
        try:
            with open("tareas.json", "r") as archivo:
                datos = json.load(archivo)
                for t in datos:
                    tarea = Tarea(t["titulo"], t["fecha_limite"])
                    tarea.completada = t["completada"]
                    self.tareas.append(tarea)
        except FileNotFoundError:
            pass

    def guardar_datos(self):
        with open("tareas.json", "w") as archivo:
            json.dump([t.to_dict() for t in self.tareas], archivo, indent=4)

    # ---------- CRUD ----------
    def agregar_tarea(self):
        titulo = input("Título de la tarea: ")
        fecha = input("Fecha límite (YYYY-MM-DD): ")
        tarea = Tarea(titulo, fecha)
        self.tareas.append(tarea)
        self.guardar_datos()
        print("✅ Tarea agregada")

    def mostrar_tareas(self):
        if not self.tareas:
            print("No hay tareas.")
            return

        for i, tarea in enumerate(self.tareas):
            tarea.actualizar_prioridad()
            estado = "✔️" if tarea.completada else "❌"
            print(f"{i+1}. {tarea.titulo} | {tarea.fecha_limite} | {tarea.prioridad} | {estado}")

    def completar_tarea(self):
        self.mostrar_tareas()
        idx = int(input("Número de tarea completada: ")) - 1
        self.tareas[idx].completada = True
        self.guardar_datos()
        print("🎉 Tarea completada")

    def eliminar_tarea(self):
        self.mostrar_tareas()
        idx = int(input("Número de tarea a eliminar: ")) - 1
        self.tareas.pop(idx)
        self.guardar_datos()
        print("🗑️ Tarea eliminada")

    # ---------- Inteligencia ----------
    def sugerir_tarea_hoy(self):
        hoy = date.today()
        pendientes = [t for t in self.tareas if not t.completada]

        if not pendientes:
            print("🎉 No tienes tareas pendientes")
            return

        pendientes.sort(key=lambda t: t.fecha_limite)
        tarea = pendientes[0]

        print("👉 TAREA RECOMENDADA PARA HOY:")
        print(f"{tarea.titulo} | Fecha límite: {tarea.fecha_limite} | Prioridad: {tarea.prioridad}")

    def tareas_atrasadas(self):
        atrasadas = [
            t for t in self.tareas
            if t.fecha_limite < date.today() and not t.completada
        ]

        if not atrasadas:
            print("✅ No hay tareas atrasadas")
            return

        print("⚠️ TAREAS ATRASADAS:")
        for t in atrasadas:
            print(f"- {t.titulo} (venció el {t.fecha_limite})")

    def estadisticas_semanales(self):
        total = len(self.tareas)
        completadas = len([t for t in self.tareas if t.completada])
        pendientes = total - completadas

        print("📊 ESTADÍSTICAS:")
        print(f"Total: {total}")
        print(f"Completadas: {completadas}")
        print(f"Pendientes: {pendientes}")


# =========================
# MENÚ PRINCIPAL
# =========================
def menu():
    gestor = GestorTareas()

    while True:
        print("\n--- GESTOR DE TAREAS ---")
        print("1. Agregar tarea")
        print("2. Ver tareas")
        print("3. Completar tarea")
        print("4. Eliminar tarea")
        print("5. Sugerir tarea para hoy")
        print("6. Ver tareas atrasadas")
        print("7. Estadísticas")
        print("0. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            gestor.agregar_tarea()
        elif opcion == "2":
            gestor.mostrar_tareas()
        elif opcion == "3":
            gestor.completar_tarea()
        elif opcion == "4":
            gestor.eliminar_tarea()
        elif opcion == "5":
            gestor.sugerir_tarea_hoy()
        elif opcion == "6":
            gestor.tareas_atrasadas()
        elif opcion == "7":
            gestor.estadisticas_semanales()
        elif opcion == "0":
            print("👋 Hasta luego")
            break
        else:
            print("❌ Opción inválida")


menu()
