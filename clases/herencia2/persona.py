class Persona(object):
    def __init__(self,clave,nombre,edad):
        self.clave = clave
        self.nombre = nombre
        self.edad = edad
        
    def __str__(self):      #se pone el +""+ para unir las funciones linealmente, luego el str en edad porque edad es un valor númerico
        return self.clave+""+self.nombre+""+str(self.edad)      # y con el str, convertimos el valor númerico a texto