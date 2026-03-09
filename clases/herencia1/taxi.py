from clases.herencia1.vehiculo import Vehiculo

class Taxi(Vehiculo):
    def __init__(self,matricula,modelo,potenciaCV,numeroLicencia):
        super().__init__(matricula,modelo,potenciaCV) #este se usa para que traiga las propiedades de la clase vehiculo y así sea más facil
        self.numeroLicencia = numeroLicencia
        
    def __str__(self):
        return super().__str__()+""+str(self.numeroLicencia)
    
    def subirPasajeros(self):
        print("Subiendo pasajeros...")
        
    def cobrarCuotas(self):
        print("Cobrando cuotas...")
        
    