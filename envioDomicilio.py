from envio import Envio
class EnvioDomicilio(Envio):
    def __init__(self, codigo, destinatario, peso,direccion,distanciaKm):
        super().__init__(codigo, destinatario, peso)
        self.__direccion = direccion
        self.__distancia = distanciaKm
        self.calcularCosto()
        
    @property
    def direccion(self):
        return self.__direccion
    
    @direccion.setter
    def direccion(self,direccion):
        self.__direccion = direccion

    @property
    def distancia(self):
        return self.__distancia
    
    @distancia.setter
    def distancia(self,distancia):
        self.__distancia = distancia
    
    def calcularCosto(self):
        self.costo = 2000 + (300 * self.distancia)

        return self.costo
