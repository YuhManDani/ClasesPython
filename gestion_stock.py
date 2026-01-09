class GestionStock:
    # Constructor de la clase.
    def __init__(self, referencia, nombre, precio, stock):
        self.referencia = referencia
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    # Metodo vender, parametros, self para referirnos a su instancia del objeto y la cantidad que queramos vender
    def vender(self, cantidad):
        if cantidad<=self.stock:
            self.stock = self.stock - cantidad
            print(f"Se ha vendido {cantidad} de {self.nombre}, total stock actual: {self.stock}")
        else:
            print(f"[ERROR] Stock insuficiente para la referencia {self.referencia}")
    # Metodo reponer, parametros, self para referirnos a su instancia del objeto y la cantidad que queramos reponer
    def reponer(self, cantidad):
        if cantidad > 0:
            self.stock = self.stock + cantidad
        else:
            print(f"La cantidad debe de ser mayor a 0")

# Creamos los dos objetos pedidos en el ejercicio
gs1 = GestionStock("A001", "Camiseta Mbappé", 140, 10)
gs2 = GestionStock("A002","Reloj Seiko Dial Azul", 300, 5)

# Intentamos vender, en gs1 si dejara pero en el 2 no dejara
gs1.vender(5)
gs2.vender(10)
        
    


