import rpyc
from rpyc.utils.server import ThreadedServer

class ServicioPrimos(rpyc.Service):
    # Lógica interna (no expuesta directamente si no tiene "exposed_")
    def es_primo(self, numero):
        if numero < 2: return False
        for i in range(2, int(numero**0.5) + 1):
            if numero % i == 0:
                return False
        return True

    # Función que tu amigo podrá llamar
    def exposed_calcular_par(self, numero):
        print(f"Procesando solicitud para el número: {numero}")
        if  numero % 2 == 0:
            return f"El numero {numero} par"
        return f"El numero {numero} impar"

if __name__ == "__main__":
    # Usamos 0.0.0.0 para que escuche a tu amigo y no solo a 'localhost'
    puerto = 8000
    server = ThreadedServer(ServicioPrimos, port=puerto, protocol_config={'allow_public_attrs': True})
    print(f"Servidor de Primos iniciado en el puerto {puerto}...")
    server.start()
