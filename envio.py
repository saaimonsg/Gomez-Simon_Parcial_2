from abc import ABC, abstractmethod

class Envio(ABC):
    def __init__(self, codigo, destinatario,peso):
        self.__codigo = codigo
        self.__destinatario = destinatario
        if peso <= 0:
            raise Exception("Peso incorrecto")
        self.__peso = peso
        self.__estado = "PENDIENTE"
        self.__costo = 0;

    @property
    def codigo(self):
        return self.__codigo
    
    @codigo.setter
    def codigo(self,codigo):
         self.__codigo = codigo
    
    @property
    def codigo(self):
        return self.__codigo 
    
    @property
    def destinatario(self):
        return self.__destinatario 
    @destinatario.setter
    def destinatario(self,destinatario):
        self.__destinatario = destinatario
    @property
    def peso(self):
        return self.__peso 
    
    @peso.setter
    def peso(self, peso):
        if peso <= 0:
            raise Exception("Peso incorrecto")
        self.__peso = peso

    @property
    def estado(self):
        return self.__estado
    
    @estado.setter
    def estado(self, estado):
        if estado == "PENDIENTE" or estado == "ENTREGADO":
            self.__estado = estado

    @property
    def costo (self):
        return self.__costo
    
    @costo.setter
    def costo (self,costo):
        self.__costo = costo

    @abstractmethod
    def calcularCosto(self):
        pass
