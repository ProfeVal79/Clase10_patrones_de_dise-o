"""
Ejercicio 2 - Patron ESTRUCTURAL: Adapter (Adaptador)
======================================================
Idea: hacer que dos interfaces incompatibles trabajen juntas. El adaptador
"traduce" la interfaz de una clase a la que mi codigo espera. Es como el
adaptador de enchufe cuando viajas: el aparato y el toma no son compatibles,
pero el adaptador los conecta.

Ejemplo concreto: mi app procesa pagos y espera un metodo pagar(monto).
Llega una libreria externa de PayPal que en vez de eso tiene
realizar_transaccion(centavos). No quiero ni puedo modificar la libreria,
asi que creo un adaptador.
"""

from abc import ABC, abstractmethod


# 1) INTERFAZ OBJETIVO: lo que mi aplicacion espera usar
class ProcesadorPago(ABC):
    @abstractmethod
    def pagar(self, monto: float) -> str:
        pass


# 2) Un procesador propio que YA cumple la interfaz (no necesita adaptador)
class PagoTarjeta(ProcesadorPago):
    def pagar(self, monto: float) -> str:
        return f"Pago con tarjeta de ${monto:.2f} realizado"


# 3) ADAPTADO (Adaptee): clase externa con interfaz DISTINTA e incompatible.
#    Imaginemos que es codigo de un tercero que no podemos tocar.
class PayPalLibreriaExterna:
    def realizar_transaccion(self, centavos: int) -> str:
        return f"PayPal: transaccion de {centavos} centavos OK"


# 4) ADAPTADOR: implementa la interfaz que mi app espera, pero por dentro
#    traduce y llama a la libreria externa.
class AdaptadorPayPal(ProcesadorPago):
    def __init__(self, paypal: PayPalLibreriaExterna):
        self.paypal = paypal

    def pagar(self, monto: float) -> str:
        # Traduzco: mi app habla en pesos/dolares, PayPal habla en centavos
        centavos = int(monto * 100)
        return self.paypal.realizar_transaccion(centavos)


# ---- USO CONCRETO ----
if __name__ == "__main__":
    # El codigo cliente usa SIEMPRE la misma interfaz: pagar(monto)
    def checkout(procesador: ProcesadorPago, monto: float):
        print(procesador.pagar(monto))

    # Procesador propio
    checkout(PagoTarjeta(), 1500.50)

    # Procesador externo, "enchufado" mediante el adaptador
    paypal = PayPalLibreriaExterna()
    checkout(AdaptadorPayPal(paypal), 1500.50)
