"""
CampusNet - Red Social Académica
Punto de entrada principal de la aplicación
"""

from controllers.campus_controller import CampusController


def main():
    """Función principal que invoca al controlador"""
    controller = CampusController()
    controller.run()


if __name__ == "__main__":
    main()
