"""
Ejercicio 2 - Patron de COMPORTAMIENTO: Strategy (Estrategia)
==============================================================
Idea: tengo varias formas de hacer una misma tarea (varios algoritmos) y
quiero poder elegir/intercambiar cual uso en tiempo de ejecucion, sin llenar
el codigo de if/elif. Cada algoritmo va en su propia clase con la misma
interfaz.

Ejemplo concreto: calcular el costo de envio de un pedido. Puede ser envio
estandar, express o internacional. Cada uno calcula distinto, pero el carrito
solo quiere pedir "calcula el costo".
"""

from abc import ABC, abstractmethod


# 1) ESTRATEGIA: interfaz comun a todos los algoritmos
class EstrategiaEnvio(ABC):
    @abstractmethod
    def calcular(self, peso_kg: float) -> float:
        pass


# 2) ESTRATEGIAS CONCRETAS: cada una es un algoritmo distinto
class EnvioEstandar(EstrategiaEnvio):
    def calcular(self, peso_kg: float) -> float:
        return 500 + peso_kg * 100  # base + por kilo


class EnvioExpress(EstrategiaEnvio):
    def calcular(self, peso_kg: float) -> float:
        return 1200 + peso_kg * 250  # mas caro, mas rapido


class EnvioInternacional(EstrategiaEnvio):
    def calcular(self, peso_kg: float) -> float:
        return 5000 + peso_kg * 800  # tarifa internacional


# 3) CONTEXTO: usa una estrategia sin saber cual es exactamente.
#    Se le puede cambiar la estrategia en cualquier momento.
class Carrito:
    def __init__(self, estrategia: EstrategiaEnvio):
        self.estrategia = estrategia

    def set_estrategia(self, estrategia: EstrategiaEnvio):
        self.estrategia = estrategia

    def costo_envio(self, peso_kg: float) -> float:
        return self.estrategia.calcular(peso_kg)


# ---- USO CONCRETO ----
if __name__ == "__main__":
    peso = 3.0  # kg

    carrito = Carrito(EnvioEstandar())
    print(f"Estandar: ${carrito.costo_envio(peso):.2f}")

    # Cambio la estrategia en tiempo de ejecucion, sin tocar el carrito
    carrito.set_estrategia(EnvioExpress())
    print(f"Express: ${carrito.costo_envio(peso):.2f}")

    carrito.set_estrategia(EnvioInternacional())
    print(f"Internacional: ${carrito.costo_envio(peso):.2f}")
