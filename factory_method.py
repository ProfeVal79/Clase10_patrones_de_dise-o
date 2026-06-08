"""
Ejercicio 2 - Patron CREACIONAL: Factory Method
=================================================
Idea: en vez de crear los objetos con "new" (o el constructor) directamente
en el codigo cliente, delego esa creacion en un metodo "fabrica". Asi puedo
agregar nuevos tipos sin tocar el codigo que los usa.

Ejemplo concreto: un sistema que envia notificaciones. Hoy mando Email y SMS,
manana quiero agregar Push y no quiero romper lo que ya funciona.
"""

from abc import ABC, abstractmethod


# 1) PRODUCTO: interfaz comun a todos los objetos que voy a crear
class Notificacion(ABC):
    @abstractmethod
    def enviar(self, mensaje: str) -> str:
        pass


# 2) PRODUCTOS CONCRETOS: cada uno implementa "enviar" a su manera
class NotificacionEmail(Notificacion):
    def enviar(self, mensaje: str) -> str:
        return f"[EMAIL] Enviando: {mensaje}"


class NotificacionSMS(Notificacion):
    def enviar(self, mensaje: str) -> str:
        return f"[SMS] Enviando: {mensaje}"


class NotificacionPush(Notificacion):
    def enviar(self, mensaje: str) -> str:
        return f"[PUSH] Enviando: {mensaje}"


# 3) CREADOR: declara el metodo fabrica. La logica de negocio (notificar)
#    no depende del tipo concreto.
class Notificador(ABC):
    @abstractmethod
    def crear_notificacion(self) -> Notificacion:
        pass

    def notificar(self, mensaje: str) -> str:
        # El creador NO sabe que tipo concreto va a recibir
        notificacion = self.crear_notificacion()
        return notificacion.enviar(mensaje)


# 4) CREADORES CONCRETOS: cada uno decide que producto devolver
class NotificadorEmail(Notificador):
    def crear_notificacion(self) -> Notificacion:
        return NotificacionEmail()


class NotificadorSMS(Notificador):
    def crear_notificacion(self) -> Notificacion:
        return NotificacionSMS()


class NotificadorPush(Notificador):
    def crear_notificacion(self) -> Notificacion:
        return NotificacionPush()


# ---- USO CONCRETO ----
if __name__ == "__main__":
    # El cliente elige el creador segun la config, pero usa siempre la misma interfaz
    config = "email"  # esto podria venir de un archivo de configuracion

    creadores = {
        "email": NotificadorEmail(),
        "sms": NotificadorSMS(),
        "push": NotificadorPush(),
    }

    notificador = creadores[config]
    print(notificador.notificar("Tu pedido fue confirmado"))

    # Pruebo todos
    for nombre, c in creadores.items():
        print(c.notificar(f"Mensaje de prueba via {nombre}"))
