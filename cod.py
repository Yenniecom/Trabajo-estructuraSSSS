"""""
SISTEMA DE GESTIÓN DE TIENDA
Demostración de memoria estática con listas, pilas y colas
"""

from collections import deque
import time


NOMBRE_TIENDA = "MiTienda"         
IVA = 0.19                         
contador_pedidos = 0               


class Tienda:
    
    def __init__(self, nombre):
        self.nombre = nombre
        self.inventario = []           
        self.pedidos_pendientes = []   
        self.acciones_recientes = []   
        self.ventas_totales = 0
        
    
    def agregar_producto(self, nombre, precio, cantidad):
       
        producto = {
            "nombre": nombre,
            "precio": precio,
            "cantidad": cantidad
        }
        self.inventario.append(producto)
        print(f"✅ Producto agregado: {nombre} (${precio}) - Stock: {cantidad}")
        
        self._registrar_accion(f"Agregado {nombre}")
        
    def mostrar_inventario(self):
    

        print("\n" + "="*50)
        print(f"📦 INVENTARIO DE {self.nombre}")
        print("="*50)
        
        if len(self.inventario) == 0:
            print("   Inventario vacío")
            return
            
        for i, producto in enumerate(self.inventario):
            print(f"   {i+1}. {producto['nombre']} - ${producto['precio']} - Stock: {producto['cantidad']}")
        print("="*50)
    
    def _registrar_accion(self, accion):

        self.acciones_recientes.append({
            "accion": accion,
            "timestamp": time.strftime("%H:%M:%S")
        })
        
        if len(self.acciones_recientes) > 5:
            self.acciones_recientes.pop(0)
            
    def deshacer_ultima_accion(self):
       
        if len(self.acciones_recientes) == 0:
            print("No hay acciones para deshacer")
            return
            
        ultima = self.acciones_recientes.pop()
        print(f"↩️  Deshaciendo: {ultima['accion']} (realizada a las {ultima['timestamp']})")
        
    def mostrar_pila_acciones(self):
        """
        Muestra el historial de acciones (PILA)
        """
        print("\n" + "="*50)
        print("📜 HISTORIAL DE ACCIONES (PILA - LIFO)")
        print("   La última acción es la primera en mostrarse")
        print("="*50)
        
        if len(self.acciones_recientes) == 0:
            print("   Sin acciones registradas")
        else:
        
            for i, accion in enumerate(reversed(self.acciones_recientes)):
                print(f"   {i+1}. [{accion['timestamp']}] {accion['accion']}")
        print("="*50)

    
    def realizar_pedido(self, cliente, producto_nombre, cantidad):
       
        global contador_pedidos
        
        producto = None
        for p in self.inventario:
            if p["nombre"].lower() == producto_nombre.lower():
                producto = p
                break
                
        if not producto:
            print(f"Producto '{producto_nombre}' no encontrado")
            return False
            
        if producto["cantidad"] < cantidad:
            print(f"Stock insuficiente de {producto_nombre}. Disponible: {producto['cantidad']}")
            return False
            

        contador_pedidos += 1
        pedido = {
            "id": contador_pedidos,
            "cliente": cliente,
            "producto": producto_nombre,
            "cantidad": cantidad,
            "total": producto["precio"] * cantidad * (1 + IVA),
            "estado": "pendiente"
        }
        
        self.pedidos_pendientes.append(pedido)
        
        print(f" Pedido #{contador_pedidos} creado - Cliente: {cliente} - Total: ${pedido['total']:.2f}")
        

        self._registrar_accion(f"Pedido #{contador_pedidos} de {cliente}")
        return True
        
    def procesar_siguiente_pedido(self):
       
        if len(self.pedidos_pendientes) == 0:
            print("No hay pedidos pendientes")
            return None
            
        pedido = self.pedidos_pendientes.pop(0)
        
        for producto in self.inventario:
            if producto["nombre"].lower() == pedido["producto"].lower():
                producto["cantidad"] -= pedido["cantidad"]
                break
                
        pedido["estado"] = "procesado"
        self.ventas_totales += pedido["total"]
        
        print(f"PROCESANDO PEDIDO (COLA - FIFO)")
        print(f"   Pedido #{pedido['id']} - Cliente: {pedido['cliente']}")
        print(f"   Producto: {pedido['producto']} x{pedido['cantidad']}")
        print(f"   Total: ${pedido['total']:.2f}")
        print(f"   Pedido completado")
        
        self._registrar_accion(f"Procesado pedido #{pedido['id']}")
        return pedido
        
    def mostrar_cola_pedidos(self):
        """
        Muestra los pedidos pendientes (COLA)
        """
        print("\n" + "="*50)
        print("PEDIDOS PENDIENTES (COLA - FIFO)")
        print(" El primer pedido es el primero en atenderse")
        print("="*50)
        
        if len(self.pedidos_pendientes) == 0:
            print("   No hay pedidos pendientes")
        else:
            for i, pedido in enumerate(self.pedidos_pendientes):
                print(f"   {i+1}. Pedido #{pedido['id']} - {pedido['cliente']} - {pedido['producto']} x{pedido['cantidad']} - ${pedido['total']:.2f}")
        print("="*50)
        
    def mostrar_estadisticas(self):
        """
        Muestra estadísticas de la tienda
        """
        print("\n" + "="*50)
        print("ESTADÍSTICAS")
        print("="*50)
        print(f"   Tienda: {self.nombre}")
        print(f"   Total de pedidos procesados: {contador_pedidos - len(self.pedidos_pendientes)}")
        print(f"   Pedidos pendientes: {len(self.pedidos_pendientes)}")
        print(f"   Ventas totales: ${self.ventas_totales:.2f}")
        print(f"   Productos en inventario: {len(self.inventario)}")
        print("="*50)


def main():

    print("\n" + "="*60)
    print("SISTEMA DE GESTIÓN DE TIENDA")
    print("Demostración de Memoria Estática y Dinámica")
    print("="*60)
    
    tienda = Tienda("MiTienda")
    
    print("\n AGREGANDO PRODUCTOS AL INVENTARIO (LISTA DINÁMICA)")
    print("-"*50)
    tienda.agregar_producto("Laptop", 800, 5)
    tienda.agregar_producto("Mouse", 25, 20)
    tienda.agregar_producto("Teclado", 50, 10)
    tienda.agregar_producto("Monitor", 300, 3)
    
    tienda.mostrar_inventario()
    
    print("\n REALIZANDO PEDIDOS (COLA - FIFO)")
    print("-"*50)
    tienda.realizar_pedido("Ana", "Laptop", 1)
    tienda.realizar_pedido("Luis", "Mouse", 3)
    tienda.realizar_pedido("Carlos", "Teclado", 2)
    tienda.realizar_pedido("Maria", "Monitor", 1)
    
    tienda.mostrar_cola_pedidos()
    
    tienda.mostrar_pila_acciones()
    
    print("\n PROCESANDO PEDIDOS (COLA - FIFO)")
    print("-"*50)
    tienda.procesar_siguiente_pedido()  
    tienda.procesar_siguiente_pedido() 
    
    tienda.mostrar_inventario()
    tienda.mostrar_cola_pedidos()
    
    print("\n↩ DEMOSTRACIÓN DE PILA (LIFO)")
    print("-"*50)
    tienda.mostrar_pila_acciones()
    tienda.deshacer_ultima_accion()  
    tienda.mostrar_pila_acciones()
    
    tienda.mostrar_estadisticas()
    
    print("\n" + "="*60)
    print(" FIN DE LA DEMOSTRACIÓN")
    print("="*60)


if __name__ == "__main__":
    main()
