import tkinter as tk
from ventana_principal import VentanaPrincipal


def main():
    """Inicia la aplicación gráfica."""
    raiz = tk.Tk()
    VentanaPrincipal(raiz)
    raiz.mainloop()


if __name__ == "__main__":
    main()
