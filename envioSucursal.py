from envio import Envio
class EnvioSucursal(Envio):
    def __init__(self, codigo, destinatario, peso,sucursal,codRetiro):
        super().__init__(codigo, destinatario, peso)
        self.__sucursal = sucursal
        self.__codRetiro = codRetiro
        self.calcularCosto()

    @property
    def sucursal(self):
        return self.__sucursal
    
    @sucursal.setter
    def sucursal(self,sucursal):
        self.__sucursal = sucursal

    @property
    def codRetiro(self):
        return self.__codRetiro
    
    @codRetiro.setter
    def codRetiro(self,codRetiro):
        self.__codRetiro = codRetiro

    def calcularCosto(self):
        self.costo = 2000 + 1000
        return self.costo
    