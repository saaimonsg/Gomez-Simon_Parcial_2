from envio import Envio


class Empresa():
    def __init__(self):
        self.__envios = []
    
    @property
    def envios(self):
        return self.__envios
    
    @envios.setter
    def envios(self,envio):
        self.__envios.append(envio)
    
    def mostrarCostos(self):
        for envio in self.__envios:
            envio.calcularCosto()
            print(envio.costo)
    
    def mostrarEnviosPendientes(self):
        for envio in self.__envios:
            print(envio.estado)
        
    def totalFacturadoEnviosEntregados(self):
        total = 0
        for envio in self.__envios:
            if(envio.estado == "ENTREGADO"):
                envio.calcularCosto()
                total += envio.costo
        print(total)