from clases import *

def main():
    sis = Sistema()
    while True:
        print("Ingrese:\n 1 Nuevo paciente\n 2 Editar paciente\n 3 Eliminar un paciente\n 4- Cargar y guardar paciente\n 5- Ver cantidad de visitas de pacientes\n 6-Salir del sistema")
        valor = validar("Valor: ")
        if valor == 1: 
            cedula = validar("Ingrese la cedula: ")
            if sis.verificarExiste(cedula) == True:
                print(f"Paciente ya esta en el sistema...verifique la cedula ingresada {cedula}")
                continue
            else:
                p = Paciente()
                p.AsignarNombre(input("Nombre: "))
                p.asignarCedula(cedula)
                p.asignarGenero(input("Género: "))
                numVis =  validar (f"Ingrese la cantidad de visitas que va ingresar del paciente {p.verNombre()}: ")
                for i in range(0,numVis):
                    dia = validar("Ingrese dia:")
                    mes = validar("Ingrese mes:")
                    año = validar("Ingrese año:")
                    f = datetime.datetime(año, mes, dia).strftime("%x")
                    if p.verificarExiste(f) == True:
                        print("Ya existe  visita, ingrese otra porfavor")
                    v = Visita()
                    v.asignarFecha(f)
                    v.asignarRegistro(os.getcwd()+f'/Pacientes_{p.verCedula()}')
                    v.asignarNotas(input("Ingrese Observaciones: "))
                    ind = v.verIndice()
                    ind.asignarPot_A1(validarf("Ingrese a1= "))
                    ind.asignarPot_A2(validarf("Ingrese a2= "))
                    ind.asignarPot_B(validarf("Ingrese b= "))
                    ind.asignarPot_D(validarf("Ingrese d= "))
                    ind.asignarPot_G(validarf("Ingrese g= "))
                    ind.asignarPot_T(validarf("Ingrese t= "))
                    # v.asignarIndice(ind)
                    p.ingresarVistas(v)

                sis.ingresarPac(p)