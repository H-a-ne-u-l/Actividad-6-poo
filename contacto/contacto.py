class Contacto:
    def __init__(self, nombre: str, numero: int):
        """Inicializa un contacto con nombre y número telefónico."""
        self.nombre = nombre.strip()
        self.numero = int(numero)

    def a_linea(self) -> str:
        """Convierte el contacto al formato 'nombre!numero' para el archivo."""
        return f"{self.nombre}!{self.numero}"

    @staticmethod
    def desde_linea(linea: str):
        """Crea un objeto Contacto a partir de una línea 'nombre!numero'."""
        partes = linea.strip().split("!")
        if len(partes) == 2:
            try:
                return Contacto(partes[0], int(partes[1]))
            except ValueError:
                return None
        return None
