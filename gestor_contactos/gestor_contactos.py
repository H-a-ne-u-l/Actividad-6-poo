import os
from contacto import Contacto


class GestorContactos:
    def __init__(self, ruta_archivo: str = "friendsContact.txt"):
        """Inicializa el gestor y asegura la existencia del archivo de texto."""
        self.ruta_archivo = ruta_archivo
        self.ruta_temporal = "temp.txt"
        self._asegurar_archivo()

    def _asegurar_archivo(self):
        """Crea el archivo de contactos si aún no existe."""
        if not os.path.exists(self.ruta_archivo):
            with open(self.ruta_archivo, "w", encoding="utf-8"):
                pass

    def crear(self, nuevo_nombre: str, nuevo_numero: int) -> tuple[bool, str]:
        """Agrega un nuevo contacto si el nombre y el número no existen."""
        self._asegurar_archivo()
        for contacto in self.leer():
            if contacto.nombre == nuevo_nombre or contacto.numero == nuevo_numero:
                return False, "El nombre o el número ya existen en el archivo."

        nuevo_contacto = Contacto(nuevo_nombre, nuevo_numero)
        with open(self.ruta_archivo, "a", encoding="utf-8") as archivo:
            archivo.write(nuevo_contacto.a_linea() + "\n")
        return True, "Contacto agregado exitosamente."

    def leer(self) -> list[Contacto]:
        """Lee y retorna la lista de todos los contactos almacenados."""
        self._asegurar_archivo()
        contactos = []
        with open(self.ruta_archivo, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                if linea.strip():
                    contacto = Contacto.desde_linea(linea)
                    if contacto:
                        contactos.append(contacto)
        return contactos

    def actualizar(self, nombre_objetivo: str, nuevo_numero: int) -> tuple[bool, str]:
        """Actualiza el número de un contacto existente usando un archivo temporal."""
        self._asegurar_archivo()
        encontrado = False
        numero_duplicado = False

        with open(self.ruta_archivo, "r", encoding="utf-8") as archivo_origen, \
             open(self.ruta_temporal, "w", encoding="utf-8") as archivo_temp:
            for linea in archivo_origen:
                contacto = Contacto.desde_linea(linea)
                if not contacto:
                    continue
                if contacto.nombre == nombre_objetivo:
                    encontrado = True
                    actualizado = Contacto(nombre_objetivo, nuevo_numero)
                    archivo_temp.write(actualizado.a_linea() + "\n")
                else:
                    if contacto.numero == nuevo_numero:
                        numero_duplicado = True
                    archivo_temp.write(linea)

        if not encontrado:
            os.remove(self.ruta_temporal)
            return False, "El nombre ingresado no existe."

        if numero_duplicado:
            os.remove(self.ruta_temporal)
            return False, "El nuevo número ya pertenece a otro contacto."

        os.replace(self.ruta_temporal, self.ruta_archivo)
        return True, "Contacto actualizado exitosamente."

    def eliminar(self, nombre_objetivo: str) -> tuple[bool, str]:
        """Elimina un contacto por su nombre usando un archivo temporal."""
        self._asegurar_archivo()
        encontrado = False

        with open(self.ruta_archivo, "r", encoding="utf-8") as archivo_origen, \
             open(self.ruta_temporal, "w", encoding="utf-8") as archivo_temp:
            for linea in archivo_origen:
                contacto = Contacto.desde_linea(linea)
                if not contacto:
                    continue
                if contacto.nombre == nombre_objetivo:
                    encontrado = True
                    continue
                archivo_temp.write(linea)

        if not encontrado:
            os.remove(self.ruta_temporal)
            return False, "El nombre ingresado no existe."

        os.replace(self.ruta_temporal, self.ruta_archivo)
        return True, "Contacto eliminado exitosamente."
