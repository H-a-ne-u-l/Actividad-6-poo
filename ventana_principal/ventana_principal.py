import tkinter as tk
from tkinter import messagebox, scrolledtext
from gestor_contactos import GestorContactos


class VentanaPrincipal:
    def __init__(self, raiz: tk.Tk):
        """Configura la ventana principal y los componentes de la interfaz."""
        self.raiz = raiz
        self.raiz.title("Gestión de Contactos - CRUD")
        self.raiz.geometry("460x420")
        self.raiz.resizable(False, False)

        self.gestor = GestorContactos()
        self._construir_interfaz()

    def _construir_interfaz(self):
        """Crea los campos de texto, botones CRUD y el área de resultados."""
        marco_campos = tk.Frame(self.raiz, padx=20, pady=15)
        marco_campos.pack(fill="x")

        tk.Label(marco_campos, text="Nombre:", font=("Arial", 10)).grid(row=0, column=0, sticky="w", pady=5)
        self.campo_nombre = tk.Entry(marco_campos, width=38, font=("Arial", 10))
        self.campo_nombre.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(marco_campos, text="Número:", font=("Arial", 10)).grid(row=1, column=0, sticky="w", pady=5)
        self.campo_numero = tk.Entry(marco_campos, width=38, font=("Arial", 10))
        self.campo_numero.grid(row=1, column=1, padx=10, pady=5)

        marco_botones = tk.Frame(self.raiz, padx=20, pady=5)
        marco_botones.pack(fill="x")

        tk.Button(marco_botones, text="Create", width=10, command=self._accion_crear).grid(row=0, column=0, padx=5, pady=5)
        tk.Button(marco_botones, text="Read", width=10, command=self._accion_leer).grid(row=0, column=1, padx=5, pady=5)
        tk.Button(marco_botones, text="Update", width=10, command=self._accion_actualizar).grid(row=0, column=2, padx=5, pady=5)
        tk.Button(marco_botones, text="Delete", width=10, command=self._accion_eliminar).grid(row=0, column=3, padx=5, pady=5)

        tk.Button(self.raiz, text="Limpiar campos", width=18, command=self._limpiar_campos).pack(pady=5)

        marco_lista = tk.Frame(self.raiz, padx=20, pady=10)
        marco_lista.pack(fill="both", expand=True)

        tk.Label(marco_lista, text="Contactos en friendsContact.txt:", font=("Arial", 10, "bold")).pack(anchor="w")
        self.area_texto = scrolledtext.ScrolledText(marco_lista, width=50, height=11, font=("Consolas", 10), state="disabled")
        self.area_texto.pack(fill="both", expand=True, pady=5)

    def _validar_nombre(self, nombre: str) -> bool:
        """Valida que el nombre no contenga el carácter delimitador '!'."""
        if "!" in nombre:
            messagebox.showerror("Error de formato", "El nombre no puede contener el carácter '!'.")
            return False
        return True

    def _validar_numero(self, texto_numero: str):
        """Valida que el número ingresado sea un entero positivo."""
        try:
            numero = int(texto_numero.strip())
            if numero < 0:
                raise ValueError
            return numero
        except ValueError:
            messagebox.showerror("Error de formato", "El número debe ser un valor numérico entero válido.")
            return None

    def _accion_crear(self):
        """Maneja el evento del botón Create."""
        nombre = self.campo_nombre.get().strip()
        texto_numero = self.campo_numero.get().strip()

        if not nombre or not texto_numero:
            messagebox.showwarning("Campos vacíos", "Ingresa el nombre y el número para crear un contacto.")
            return
        if not self._validar_nombre(nombre):
            return
        numero = self._validar_numero(texto_numero)
        if numero is None:
            return

        exito, mensaje = self.gestor.crear(nombre, numero)
        if exito:
            messagebox.showinfo("Create", mensaje)
            self._limpiar_campos()
            self._accion_leer()
        else:
            messagebox.showwarning("Create", mensaje)

    def _accion_leer(self):
        """Muestra todos los contactos o filtra por nombre si el campo está lleno."""
        filtro = self.campo_nombre.get().strip()
        contactos = self.gestor.leer()

        if filtro:
            contactos = [c for c in contactos if c.nombre == filtro]

        self.area_texto.config(state="normal")
        self.area_texto.delete("1.0", tk.END)
        if not contactos:
            mensaje = "No se encontró el contacto buscado.\n" if filtro else "No hay contactos registrados.\n"
            self.area_texto.insert(tk.END, mensaje)
        else:
            for c in contactos:
                self.area_texto.insert(tk.END, f"Nombre: {c.nombre} | Número: {c.numero}\n")
        self.area_texto.config(state="disabled")

    def _accion_actualizar(self):
        """Maneja el evento del botón Update."""
        nombre = self.campo_nombre.get().strip()
        texto_numero = self.campo_numero.get().strip()

        if not nombre or not texto_numero:
            messagebox.showwarning("Campos vacíos", "Ingresa el nombre del contacto y el nuevo número.")
            return
        if not self._validar_nombre(nombre):
            return
        numero = self._validar_numero(texto_numero)
        if numero is None:
            return

        exito, mensaje = self.gestor.actualizar(nombre, numero)
        if exito:
            messagebox.showinfo("Update", mensaje)
            self._limpiar_campos()
            self._accion_leer()
        else:
            messagebox.showwarning("Update", mensaje)

    def _accion_eliminar(self):
        """Maneja el evento del botón Delete."""
        nombre = self.campo_nombre.get().strip()
        if not nombre:
            messagebox.showwarning("Campo vacío", "Ingresa el nombre del contacto que deseas eliminar.")
            return

        exito, mensaje = self.gestor.eliminar(nombre)
        if exito:
            messagebox.showinfo("Delete", mensaje)
            self._limpiar_campos()
            self._accion_leer()
        else:
            messagebox.showwarning("Delete", mensaje)

    def _limpiar_campos(self):
        """Limpia los campos de entrada de texto."""
        self.campo_nombre.delete(0, tk.END)
        self.campo_numero.delete(0, tk.END)
