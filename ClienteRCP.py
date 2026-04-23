import rpyc

# La direccion ip del servidor
IP_SERVIDOR = "10.0.5.4"

try:
    conn = rpyc.connect(IP_SERVIDOR, 8000)

    numero_usuario = int(input("Ingresa un número para hallar si es par o impar: "))

    # Llamada directa a la función del servidor
    resultado = conn.root.calcular_par(numero_usuario)

    print(f"El servidor dice que: {resultado}")

except Exception as e:
    print(f"No se pudo conectar: {e}")