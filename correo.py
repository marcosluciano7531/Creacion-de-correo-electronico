'''Crear una maquinaria 
que te pida tu nombre
debera mostrar tu nombre empezando por apellidos y la primera letra en mayusculas
que te pida tu empresa
posteriormente a eso crear tu correo a base de esto 
el correo se debera ver algo asi:
marcos.luciano@xenon-automation.com'''


arroba = "@"
dominio = '.com'
name = str (input ('Ingrese su nombre: '))
last_name1 = str (input ('Ingrese su apellido paterno: '))
last_name2 = str (input ('Ingrese su apellido materno: '))

name_mayus = name.capitalize()
last_name1_mayus = last_name1.capitalize()
last_name2_mayus = last_name2.capitalize()


name_complete = name_mayus + ' '+ last_name1_mayus +' '+ last_name2_mayus
name_apellidos = last_name1_mayus +' '+ last_name2_mayus + ' ' + name_mayus
print ('Su nombre completo es: ', name_complete)
print ('Su nombre empezando por apellidos es:',name_apellidos)

'''Aqui se agregara la empresa
imprimir el name de la empresa
iniciando en mayusculas la primera
y posterior a eso pasarlas a minusculas
y crear el correo 
@xenon-automation '''

empresa = str (input ("Ingrese el nombre de la empresa: "))
print ("El nombre de la empresa es: ",empresa)


'''Aqui solamente ocuparemos el 
nombre y apellido y en minusculas
para crearles el correo 
electronico'''

name_minisculas = name.lower()
last_name1_minusculas = last_name1.lower()
empresa_minusculas = empresa.lower ()
empresa_correo = empresa_minusculas.replace (" ", "_")
correo = name_minisculas + "." + last_name1_minusculas + arroba + empresa_correo + dominio 


print ('Tu correo es el siguiente:',correo)
