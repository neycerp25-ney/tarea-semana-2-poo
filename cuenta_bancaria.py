"""
Tarea Semana 2 - Técnicas de Programación
Tema: Programación Orientada a Objetos - Cuenta Bancaria

Autor: Neycer Pérez
Descripción:
Este programa define una clase CuentaBancaria, crea dos objetos
y demuestra el uso de atributos y métodos.
"""


class CuentaBancaria:
    """Representa una cuenta bancaria de manera sencilla."""

    def __init__(self, titular, numero_cuenta, saldo_inicial):
        # Atributos de la cuenta
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo_inicial

    def depositar(self, cantidad):
        """Agrega dinero a la cuenta si la cantidad es positiva."""
        if cantidad > 0:
            self.saldo += cantidad
            print(f"Depósito realizado: ${cantidad:.2f}")
        else:
            print("Error: el depósito debe ser mayor que cero.")

    def retirar(self, cantidad):
        """Retira dinero si la cantidad es válida y hay saldo suficiente."""
        if cantidad <= 0:
            print("Error: el retiro debe ser mayor que cero.")
        elif cantidad > self.saldo:
            print("Error: saldo insuficiente.")
        else:
            self.saldo -= cantidad
            print(f"Retiro realizado: ${cantidad:.2f}")

    def mostrar_informacion(self):
        """Muestra los datos principales de la cuenta."""
        print(f"Titular: {self.titular}")
        print(f"Número de cuenta: {self.numero_cuenta}")
        print(f"Saldo disponible: ${self.saldo:.2f}")


# Creación de dos objetos diferentes a partir de la clase
cuenta_1 = CuentaBancaria("Ana López", "001-2026", 500.00)
cuenta_2 = CuentaBancaria("Pedro Sánchez", "002-2026", 300.00)


# Ejecución y demostración de los métodos
if __name__ == "__main__":
    print("=" * 45)
    print("       SISTEMA DE CUENTAS BANCARIAS")
    print("=" * 45)

    print("\n--- Cuenta 1 ---")
    cuenta_1.mostrar_informacion()
    cuenta_1.depositar(150.00)
    cuenta_1.retirar(50.00)
    print("Información actualizada:")
    cuenta_1.mostrar_informacion()

    print("\n--- Cuenta 2 ---")
    cuenta_2.mostrar_informacion()
    cuenta_2.depositar(100.00)
    cuenta_2.retirar(450.00)  # Se valida que no exista saldo insuficiente
    print("Información actualizada:")
    cuenta_2.mostrar_informacion()

    print("\nPrograma ejecutado correctamente.")
