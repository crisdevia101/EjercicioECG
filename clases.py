import os
import datetime

class Indices:
    # Constructor
    def __init__(self,a=0,b=0,c=0,d=0,e=0,f=0):
        # Atributos de la clase
        self.__pot_d = a
        self.__pot_t = b
        self.__pot_a1 = c
        self.__pot_a2 = d
        self.__pot_b = e
        self.__pot_g = f

    #Metodos propiedades
        
    def __str__(self):
        return self.__pot_d, self.__pot_t, self.__pot_a1, self.__pot_a2, self.__pot_b, self.__pot_g
    
    def verPot_D(self):
        return self.__pot_d
    def asignarPot_D(self,p):
        self.__pot_d = p

    def verPot_T(self):
        return self.__pot_t
    def asignarPot_T(self,p):
        self.__pot_t = p

    def verPot_A1(self):
        return self.__pot_a1
    def asignarPot_A1(self,p):
        self.__pot_a1 = p

    def verPot_A2(self):
        return self.__pot_a2
    def asignarPot_A2(self,p):
        self.__pot_a2 = p

    def verPot_B(self):
        return self.__pot_b
    def asignarPot_B(self,p):
        self.__pot_b = p

    def verPot_G(self):
        return self.__pot_g
    def asignarPot_G(self,p):
        self.__pot_g = p
        