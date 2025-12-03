# Implementar una clase Cola con métodos: encolar, desencolar, esta_vacia y tamano
class Cola:
    def __init__(self):
        self.elementos = []

    def encolar(self, elemento):
        """Agrega un elemento al final de la cola."""
        self.elementos.append(elemento)

    def desencolar(self):
        """Elimina y devuelve el primer elemento de la cola. 
        Lanza una excepción si la cola está vacía."""
        if self.esta_vacia():
            raise IndexError("La cola está vacía")
        return self.elementos.pop(0)

    def esta_vacia(self):
        """Devuelve True si la cola está vacía, False en caso contrario."""
        return len(self.elementos) == 0

    def tamano(self):
        """Devuelve el número de elementos en la cola."""
        return len(self.elementos)
    
    # Crear una cola de prueba, encolar 3 elementos, desencolar 1 y mostrar resultados
if __name__ == "__main__":
    cola = Cola()
    cola.encolar(1)
    cola.encolar(2)
    cola.encolar(3)
    
    print("Tamaño de la cola después de encolar 3 elementos:", cola.tamano())
    
    elemento_desencolado = cola.desencolar()
    print("Elemento desencolado:", elemento_desencolado)
    print("Tamaño de la cola después de desencolar 1 elemento:", cola.tamano())
    print("¿La cola está vacía?", cola.esta_vacia())