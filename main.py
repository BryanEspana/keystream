import random

def generar_keystream(seed: str, longitud: int) -> bytes:
    random.seed(seed)
    return bytes(random.getrandbits(8) for _ in range(longitud))

if __name__ == "__main__":
    mensaje = "Hola Mundo"
    clave = "holasoybryan"
    
    ks1 = generar_keystream(clave, len(mensaje))
    ks2 = generar_keystream(clave, len(mensaje))
    
    print(f"Texto: {mensaje}")
    print(f"Clave: {clave}")
    print(f"Keystream 1: {ks1.hex()}")
    print(f"Keystream 2: {ks2.hex()}")
    
    if ks1 == ks2:
        print("Resultado: El keystream es deterministico.")
    else:
        print("Resultado: Error en el determinismo.")
