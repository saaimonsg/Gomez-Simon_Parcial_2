from empresa import Empresa
from envioDomicilio import EnvioDomicilio
from envioSucursal import EnvioSucursal

empresa1 = Empresa()
empresa1.envios = EnvioDomicilio(101,"Boston",15,"Pje Boston", 500)
empresa1.envios = EnvioSucursal(102,"Rosario",20,"Rosario Central",123456)

empresa1.envios[0].estado = "ENTREGADO"

empresa1.mostrarCostos()
empresa1.mostrarEnviosPendientes()
empresa1.totalFacturadoEnviosEntregados()