#TODAS LAS LIBRERIAS UTILIZADAS
from moduloBN import * #EL MODULO PARA LA CREACION DE LA MATRIZ DE LA BATALLA NAVAL
from tkinter import * #EL MODULO A LA LIBRERIA UTILIZADA PARA LA CREACION DE LA INTERFAZ
from tkinter import messagebox, simpledialog #LIBRERIA UTILIZADA PARA LA APARICION DE MENSAJES Y CUADROS DE TEXTO PARA SOLICITAR INFORMACION
from tkinter import scrolledtext #LIBRE
import time #LIBRERIA UTILIZADA PARA MEDIR EL TIEMPO
import random #LIBRERIA RANDOM
from matricesAlfa import * #EL MODULO PARA LA CREACION DE LA MATRIZ DE LA SOPA DE LETRAS

class MenuVentana:
    def __init__(self, ventana_principal):
        self.ventana_principal = ventana_principal #Asigna el parametro ventana_principal a un atributo de la instancia
        self.ventana_principal.title("Juegos Divertidos") #El metodo title le da el nombre a la ventana
        self.ventana_principal.geometry("1024x1024") #El metodo geometry ajusta las dimensiones de la ventana
        self.fondo = PhotoImage(file="imagen.png") #Usamos la clase PhotoImage del modulo Tkinter para manejar un fondo
        self.etiqueta_fondo = Label(self.ventana_principal, image=self.fondo) #Crea una etiqueta con la imagen de fondo
        self.etiqueta_fondo.place(relwidth=1, relheight=1) #Ajusta la etiqueta de fondo para que ocupe toda la ventana

        self.etiqueta_titulo = Label(self.ventana_principal, text="¡Bienvenido a Juegos Divertidos!\nEscoja un juego", font=("Arial", 24), fg="black") #Crea una etiqueta con el título del menú
        self.etiqueta_titulo.place(relx=0.5, rely=0.2, anchor="center") #Coloca la etiqueta de titulo en el centro superior de la ventana

        self.boton_batalla_naval = Button(self.ventana_principal, text="Batalla Naval", command=self.seleccionar_dificultad, bg="lightblue", fg="black", font=("Arial", 16))  #Crea un botin para seleccionar el juego de Batalla Naval
        self.boton_batalla_naval.place(relx=0.5, rely=0.4, anchor="center") #Coloca el botin en el centro de la ventana
        self.boton_batalla_naval.bind("<Enter>", self.encima_casilla) #Asocia el evento de entrar en la casilla con el método encima_casilla
        self.boton_batalla_naval.bind("<Leave>", self.dejando_casilla) #Asocia el evento de salir de la casilla con el método dejando_casilla

        self.boton_sopa_de_letras = Button(self.ventana_principal, text="Sopa de letras", command=self.sopa_de_letras, bg="lightblue", fg="black", font=("Arial", 16))  #Crea un boton para seleccionar el juego de Sopa de Letras
        self.boton_sopa_de_letras.place(relx=0.5, rely=0.5, anchor="center") #Coloca el bot0n en el centro de la ventana, un poco mas abajo que el anterior
        self.boton_sopa_de_letras.bind("<Enter>", self.encima_casilla) #Asocia el evento de entrar en la casilla con el metodo encima_casilla
        self.boton_sopa_de_letras.bind("<Leave>", self.dejando_casilla) #Asocia el evento de salir de la casilla con el metodo dejando_casilla

    def encima_casilla(self, evento):
        evento.widget.config(bg="deepskyblue") #Cambia el color de fondo del boton a azul cielo profundo

    def dejando_casilla(self, evento):
        evento.widget.config(bg="lightblue") #Cambia el color de fondo del botón a azul claro

    def seleccionar_dificultad(self): #Define un metodo para seleccionar la dificultad del juego de Batalla Naval
        self.ventana_principal.destroy() #Cierra la ventana principal
        ventana_dificultad = Tk() #Crea una nueva ventana para seleccionar la dificultad
        app = SeleccionarDificultad(ventana_dificultad) #Inicializa la aplicación de seleccion de dificultad
        ventana_dificultad.mainloop() #Inicia el bucle principal de la ventana de seleccion de dificultad

    def sopa_de_letras(self): #Define un metodo para seleccionar el juego de Sopa de Letras
        self.ventana_principal.destroy() #Cierra la ventana principal
        root = Tk() #Crea una nueva ventana para el juego de Sopa de Letras
        app = SopaDeLetrasAPP(root) #Inicializa la aplicacion del juego de Sopa de Letras
        root.mainloop() #Inicia el bucle principal de la ventana del juego de Sopa de Letras

class SeleccionarDificultad:
    def __init__(self, ventana_dificultad):
        self.ventana_dificultad = ventana_dificultad #Asigna el parametro ventana_dificultad a un atributo de la instancia
        self.ventana_dificultad.title("Seleccionar Dificultad") #Establece el titulo de la ventana
        self.ventana_dificultad.geometry("400x200") #Establece las dimensiones de la ventana

        self.etiqueta = Label(self.ventana_dificultad, text="Seleccione la dificultad", font=("Arial", 14)) #Crea una etiqueta
        self.etiqueta.pack(pady=20) #Añade la etiqueta a la ventana con un margen vertical
        self.boton_facil = Button(self.ventana_dificultad, text="Fácil", command=lambda: self.seleccionar_dificultad(1), bg="lightgreen", font=("Arial", 12))
        self.boton_facil.pack(pady=5) #Añade el boton a la ventana con un margen vertical
        self.boton_intermedio = Button(self.ventana_dificultad, text="Intermedio", command=lambda: self.seleccionar_dificultad(2), bg="yellow", font=("Arial", 12))
        self.boton_intermedio.pack(pady=5) #Añade el boton a la ventana con un margen vertical
        self.boton_dificil = Button(self.ventana_dificultad, text="Difícil", command=lambda: self.seleccionar_dificultad(3), bg="red", font=("Arial", 12))
        self.boton_dificil.pack(pady=5) #Añade el boton a la ventana con un margen vertical

    def seleccionar_dificultad(self, dificultad): #Define un metodo para manejar la seleccion de la dificultad
        self.ventana_dificultad.destroy() #Cierra la ventana de seleccion de dificultad
        mi_tablero = [[' ']*10 for _ in range(10)] #Crea un tablero vacio para el jugador
        tablero_oponente = [[' ']*10 for _ in range(10)] #Crea un tablero vacio para el oponente
        mi_tablero_real = crearYCargarMatriz() #Carga el tablero real del jugador
        tablero_oponente_real = crearYCargarMatriz() #Carga el tablero real del oponente
        ventana_principal = Tk() #Crea una nueva ventana principal
        app = JuegaBatallaNavalAPP(ventana_principal, mi_tablero, tablero_oponente, mi_tablero_real, tablero_oponente_real, dificultad) #Inicializa la aplicacion de juego con los tableros y la dificultad seleccionada
        ventana_principal.mainloop() #Inicia el bucle principal de la ventana de la aplicacion

class JuegaBatallaNavalAPP:
    def __init__(self, ventana_principal, mi_tablero, tablero_oponente, mi_tablero_real, tablero_oponente_real, dificultad):
        #Inicializacion de la ventana principal y configuracion basica
        self.ventana_principal = ventana_principal
        self.ventana_principal.title("Batalla Naval")
        self.ventana_principal.geometry("1920x1080")
        #Inicializacion de los tableros y otras variables de juego
        self.mi_tablero = mi_tablero
        self.tablero_oponente = tablero_oponente
        self.mi_tablero_real = mi_tablero_real
        self.tablero_oponente_real = tablero_oponente_real
        self.dificultad = dificultad
        self.jugadas2 = []
        self.juego_terminado = False
        self.disparos_jugador = 0
        self.aciertos_jugador = 0
        self.disparos_computadora = 0
        self.aciertos_computadora = 0
        #Configuracion del fondo de la ventana principal
        self.fondo = PhotoImage(file="warship.png")
        self.etiqueta_fondo = Label(self.ventana_principal, image=self.fondo)
        self.etiqueta_fondo.place(relwidth=1, relheight=1)
        #Etiqueta para indicar el turno
        self.etiqueta_turno = Label(self.ventana_principal, text="Es tu turno", font=("Arial", 16))
        self.etiqueta_turno.grid(row=0, column=0, columnspan=10, pady=10)
        #Etiqueta para el tablero del oponente
        etiqueta_1 = Label(self.ventana_principal, text="Tablero del oponente", font=("Arial", 14))
        etiqueta_1.grid(row=1, column=0, columnspan=10, pady=10)

        #Creacion de botones para el tablero del jugador
        self.botones_mi_tablero = []
        for fila in range(len(mi_tablero)):
            fila_botones = []
            for columna in range(len(mi_tablero[fila])):
                boton = Button(self.ventana_principal, text=mi_tablero[fila][columna], bg="lightblue", fg="black", activebackground="deepskyblue", width=3, height=1)
                boton.grid(row=fila+2, column=columna)
                boton.bind("<Enter>", self.encima_casilla) #Manejador de evento cuando el mouse entra al boton
                boton.bind("<Leave>", self.dejando_casilla) #Manejador de evento cuando el mouse sale del boton
                fila_botones.append(boton)
            self.botones_mi_tablero.append(fila_botones)

        #Separador entre tableros
        separador = Label(self.ventana_principal, text="\t", font=("Arial", 14))
        separador.grid(row=1, column=10, rowspan=len(mi_tablero)+2, padx=20)

        #Etiqueta para el tablero del jugador
        etiqueta_2 = Label(self.ventana_principal, text="Mi tablero", font=("Arial", 14))
        etiqueta_2.grid(row=1, column=11, columnspan=10, pady=10)

        #Creacion de botones para el tablero del oponente
        self.botones_tablero_oponente = []
        for fila in range(len(tablero_oponente)):
            fila_botones = []
            for columna in range(len(tablero_oponente[fila])):
                boton = Button(self.ventana_principal, text=tablero_oponente[fila][columna], bg="lightblue", fg="black", activebackground="deepskyblue", width=3, height=1)
                boton.grid(row=fila+2, column=columna+11)
                boton.bind("<Button-1>", lambda evento, fila=fila, columna=columna: self.clic_boton(evento, fila, columna)) #Manejador de evento clic izquierdo
                boton.bind("<Enter>", self.encima_casilla) #Manejador de evento cuando el mouse entra al boton
                boton.bind("<Leave>", self.dejando_casilla) #Manejador de evento cuando el mouse sale del boton
                fila_botones.append(boton)
            self.botones_tablero_oponente.append(fila_botones)

        #Area de texto para mensajes
        self.area_texto = scrolledtext.ScrolledText(self.ventana_principal, width=40, height=10, state="disabled", cursor="arrow")
        self.area_texto.grid(row=14, column=0, columnspan=21, pady=20)

        #Configuracion inicial del juego
        self.turno_jugador = True #si False es turno de la maquina
        self.agregar_mensaje(f"Dificultad seleccionada: {["Fácil", "Intermedio", "Difícil"][self.dificultad-1]}\n") #Mensaje de dificultad seleccionada
        self.actualizar_interfaz() #Actualizacion de la interfaz grafica
        self.actualizar_turno() #Actualizacion del turno inicial del jugador

    def agregar_mensaje(self, mensaje): 
        self.area_texto.configure(state='normal') #se configura el area de texto para que sea editable
        self.area_texto.insert(END, mensaje + "\n") #se inserta el mensaje al final del area de texto junto cou nn de un salto de linea
        self.area_texto.configure(state='disabled') #se configura el area de texto para que sea no editable
        self.area_texto.see(END) #se desplaza el area de texto hacia el final para mostrar el mensaje recien agregado

    def encima_casilla(self, evento):
        #se cambia el color de fondo de la casilla a deepskyblue cuando el cursor está encima
        if (self.turno_jugador and evento.widget.cget("bg") != "darkgray") or (not self.turno_jugador and evento.widget.cget("bg") != "darkgray"):
            evento.widget.config(bg="deepskyblue")

    def dejando_casilla(self, evento):
        #se cambia el color de fondo de la casilla a lightblue cuando el cursor deja la casilla
        if (self.turno_jugador and evento.widget.cget("bg") != "darkgray") or (not self.turno_jugador and evento.widget.cget("bg") != "darkgray"):
            evento.widget.config(bg="lightblue")

    def clic_boton(self, evento, fila, columna): 
        if not self.turno_jugador or self.juego_terminado:
            return #si no es el turno del jugador o el juego ha terminado, no hacer nada
        
        boton = evento.widget
        if self.tablero_oponente[fila][columna] == ' ': #si la casilla en el tablero del oponente está vacía
            self.tablero_oponente[fila][columna] = self.tablero_oponente_real[fila][columna] #se actualiza la casilla con el valor real del tablero del oponente y
            boton.config(text=self.tablero_oponente[fila][columna], bg='darkgray', fg='black') #se actualiza la configuración del boton para mostrar el valor

            if self.tablero_oponente_real[fila][columna] == '*': #si acierta
                mensaje = "Acertaste" #configura el mensaje "Acertaste"
                self.aciertos_jugador += 1 #y aumenta el contador de aciertos del jugador

            else: #si falla
                mensaje = "Fallaste" #configura el mensaje "Fallaste"
                self.tablero_oponente[fila][columna] = "X" #marca la casilla con "X"
                boton.config(text='X') #y actualiza el texto del boton

            self.agregar_mensaje(mensaje) #se agrega el mensaje al area de texto
            self.disparos_jugador += 1 #y se aumenta el contador de disparos del jugador

            if self.verificar_estado(self.tablero_oponente_real, self.tablero_oponente): #si todos los barcos del oponente han sido hundidos
                self.agregar_mensaje("¡GANASTE!") #muestra el mensaje "¡GANASTE!"
                self.juego_terminado = True #y termina el juego

            else: #si el juego no ha terminado
                self.turno_jugador = False
                self.actualizar_turno() #cambia el turno al oponente
                self.actualizar_interfaz() #y actualiza la interfaz
                self.ventana_principal.after(1000, self.turno_computadora) #después de 1 segundo, llama al turno de la computadora

    def turno_computadora(self):
        if self.juego_terminado:
            return #si el juego terminó, no hace nada

        acierto_probabilidad = {1: 0.3, 2: 0.6, 3: 0.9}  #un diccionario con las probabilidades de acierto basadas en la dificultad
        probabilidad_acierto = acierto_probabilidad[self.dificultad] #obtiene la probabilidad de acierto correspondiente a la dificultad elegida

        if random.random() < probabilidad_acierto: #toma un numero aleatorio en [0,1) y lo compara con la probabliidad escogida
            acierto = False
            for i in range(10):
                for j in range(10):
                    """Si encuentra una posicion en mi_tablero_real con un objetivo ('*') que no ha sido atacado (' ') en mi_tablero,
                    guarda las coordenadas de la posicion encontrada y marca que se ha encontrado un acierto"""
                    if self.mi_tablero_real[i][j] == '*' and self.mi_tablero[i][j] == ' ':
                        fila, columna = i, j
                        acierto = True
                        break
                if acierto:
                    break #si se encontró un acierto, rompe el bucle exterior

        else: #se elige una posicion aleatoria seleccionando aleatoriamente una fila y columna entre 0 y 9
            fila, columna = random.randint(0, 9), random.randint(0, 9)
            while self.mi_tablero[fila][columna] != ' ': #si la posicion se ha atacado, selecciona una nueva
                fila, columna = random.randint(0, 9), random.randint(0, 9)

        self.mi_tablero[fila][columna] = self.mi_tablero_real[fila][columna] #actualiza mi_tablero con el valor de la posición del tablero real
        boton = self.botones_mi_tablero[fila][columna] #obtiene el boton correspondiente a la posición seleccionada
        boton.config(text=self.mi_tablero[fila][columna], bg='darkgray', fg='black') #actualiza la apariencia del botón para reflejar el ataque

        if self.mi_tablero_real[fila][columna] == '*': #si la computadora acertó en un objetivo
            mensaje = "¡El oponente acertó!" #se prepara un mensaje de acierto
            self.aciertos_computadora += 1 #se incrementa el contador de aciertos de la computadora
            
        else: #si la computadora falló
            mensaje = "El oponente falló" #se prepara un mensaje de fallo
            self.mi_tablero[fila][columna] = 'X' #marca la posicion en mi_tablero como fallaida
            boton.config(text='X') #se actualiza el boton para reflejar el fallo
            
        self.agregar_mensaje(mensaje) #se agrega el mensaje a la interfaz del juego
        self.disparos_computadora += 1 #se incrementa el contador de disparos de la computadora

        if self.verificar_estado(self.mi_tablero_real, self.mi_tablero): #verifica si todos los objetivos han sido encontrados
            self.agregar_mensaje("¡PERDISTE!") #si es asi, se agrega un mensaje de perdida
            self.juego_terminado = True #se marca el juego como terminado
            
        else:
            self.turno_jugador = True #se cambia el turno al jugador
            self.actualizar_turno() #se actualiza la interfaz para reflejar el cambio de turno
            self.actualizar_interfaz() #se actualiza la interfaz del juego
        
    def verificar_estado(self, tablero_real, tablero_aciertos): #se verifica si todos los objetivos en el tablero_real han sido encontrados
        for i in range(10):
            for j in range(10):
                """si se encuentra un objetivo en el tablero_real que no ha sido acertado en el tablero_aciertos se retorna False,
                indicando que no se han encontrado todos los objetivos"""
                if tablero_real[i][j] == '*' and tablero_aciertos[i][j] != '*':
                    return False
                
        return True #si todos los objetivos han sido encontrados, retorna True
        
    def actualizar_interfaz(self): #sirve para actualizar la interfaz de usuario y reflejar el estado actual del juego
        for fila in range(10):
            for columna in range(10):

                if self.mi_tablero[fila][columna] == ' ': #si la celda en mi_tablero está vacia
                    self.botones_mi_tablero[fila][columna].config(state=NORMAL) #se habilita el boton correspondiente
                else: #si la celda en mi_tablero no está vacia
                    self.botones_mi_tablero[fila][columna].config(state=DISABLED) #se deshabilita el boton correspondiente 

                if self.tablero_oponente[fila][columna] == ' ': #si la celda en tablero_oponente está vacia
                    self.botones_tablero_oponente[fila][columna].config(state=NORMAL) #se habilita el boton correspondiente
                else: #si la celda en tablero_oponente no está vacia
                    self.botones_tablero_oponente[fila][columna].config(state=DISABLED) #se deshabilita el boton correspondiente

        if self.turno_jugador: #si es el turno del jugador
            for fila in self.botones_tablero_oponente: #se itera en las filas de botones_tablero_oponente
                for boton in fila: #se itera a traves de los botones en la fila
                    boton.config(bg="lightblue") #se cambia el color de fondo a azul claro
                    
            for fila in self.botones_mi_tablero: #se itera en de las filas de botones_mi_tablero
                for boton in fila: #se itera a traves de los botones en la fila
                    boton.config(bg="darkgray") #se cambia el color de fondo a gris oscuro

        else: #si es el turno del oponente
            for fila in self.botones_tablero_oponente: #se itera a traves de las filas de botones_tablero_oponente
                for boton in fila: #se itera a traves de los botones en la fila
                    boton.config(bg="darkgray") #se cambia el color de fondo a gris oscuro

            for fila in self.botones_mi_tablero: #se itera a traves de las filas de botones_mi_tablero
                for boton in fila: #se itera a traves de los botones en la fila
                    boton.config(bg="lightblue") #se cambia el color de fondo a azul claro
                    
    def actualizar_turno(self):# actualiza la interfaz de usuario para indicar de quirn es el turno
        if self.turno_jugador: #si es el turno del jugador
            self.etiqueta_turno.config(text="Es tu turno") #se actualiza la etiqueta para indicar que es el turno del jugador
            self.agregar_mensaje("Es tu turno") #se agrega un mensaje indicando que es el turno del jugador
            
        else: #si es el turno del oponente
            self.etiqueta_turno.config(text="Es el turno de tu oponente") #se actualiza la etiqueta para indicar que es el turno del oponente
            self.agregar_mensaje("Es el turno de tu oponente") #se agrega un mensaje indicando que es el turno del oponente
            
class SopaDeLetrasAPP: #LA CLASE DEL JUEGO SOPA DE LETRAS
    def __init__(self, root): #EL CONSTRUCTOR
        self.root = root #REFERENCIA A LA VENTANA PRINCIPAL
        self.sopa = self.crearMatrizAlfa(10, 10)  #CREA LA MATRIZ PARA LA SOPA DE LETRAS
        self.diccionario = self.cargar_vector_desde_archivo('DICCIONARIO_RAE_MAYUSCULAS.txt') #CARGA EL DICCIONARIO DE ESE ARCHIVO
        self.encontradas = [] #CREA LA LISTA PARA PALABRAS ENCONTRADAS
        self.configurar_interfaz() #CONFIGURA LA INTERFAZ GRAFICA

    def crearMatrizAlfa(self, filas, columnas):
        #FUNCION PARA CREAR LA MATRIZ
        return [['' for _ in range(columnas)] for _ in range(filas)]

    def cargarSopa(self):
        letras_disponibles = list("AAAAABBCCCDDEEEEFFGGHIIIJKLLMMNNÑOOOOPPPQRRSSSTTUUUVWXYZ")#LISTA DE LETRAS DISPONIBLES CON SU FRECUENCIA
        for i in range(len(self.sopa)):#RECORRE TODA LA MATRIZ SOPA 
            for j in range(len(self.sopa[0])):
                self.sopa[i][j] = choice(letras_disponibles)#ASIGNA UNA LETRA ALEATORIA A CADA CELDA DE LA MATRIZ

    def verificarPalabra(self, sopa, palabra):
        if len(palabra) < 2:#SI LA PALABRA TIENE MENOS DE DOS CARACTERES NO ES VALIDA
            return False
        for i in range(len(sopa)):#RECORRO LA SOPA
            for j in range(len(sopa[0])):
                if sopa[i][j][0] == palabra[0]:#SI EL PRIMER CARACTER DE LA PALABRA COINCIDE CON EL DE LA CELDA
                    if self.buscarCaracteres(sopa, palabra, 1, i, j, [(i, j)]): #LLAMA A LA FUNCION DE BUSCAR CARACTERES
                        return True
        return False
    
    def buscarCaracteres(self, sopa, palabra, indice, fila, columna, posiciones_visitadas):
        if len(palabra) == indice:#SI SE ENCUENTRAN TODOS LOS CARACTERES DE LA PALABRA 
            return True #DEVUELVE TRUE
        for i in range(fila - 1, fila + 2): #RECORRE TODAS LAS POSICIONES ADYACENTES
            for j in range(columna - 1, columna + 2):
                if (0 <= i < 10) and (0 <= j < 10): #VERIFICA LOS LIMITES DE LA MATRIZ
                    if sopa[i][j][0] == palabra[indice] and (i, j) not in posiciones_visitadas: #VERIFICA SI EL CARACTER COINCIDE Y AUN NO SE VISITO
                        if self.buscarCaracteres(sopa, palabra, indice + 1, i, j, posiciones_visitadas + [(i, j)]):#LLAMA RECURSIVAMENTE A LA FUNCION
                            return True
        return False

    def verificarresaltar(self, sopa, palabra):
        if len(palabra) < 2:#SI LA PALABRA TIENE MENOS DE 2 CARACTERES NO ES VALIDA
            return False
        for i in range(len(sopa)):#RECORRE CADA CELDA DE LA MATRIZ
            for j in range(len(sopa[0])):
                if sopa[i][j][0] == palabra[0]:#SI COINCIDE EL PRIMER CARACTER DE LA PALABRA
                    if self.buscarresaltar(sopa, palabra, 1, i, j, [(i, j)]):#LLAMA A LA FUNCION DE BUSCAR RESALTAR
                        return True
        return False

    def buscarresaltar(self, sopa, palabra, indice, fila, columna, posiciones_visitadas):
        if len(palabra) == indice:#SI SE ENCUENTRAN TODOS LOS CARACTERES DE LA PALABRA 
            sopa[fila][columna] += '+' #RESALTO CON UN + Y DEVUELVE TRUE
            return True
        for i in range(fila - 1, fila + 2):#RECORRE TODAS LAS POSICIONES ADYACENTES
            for j in range(columna - 1, columna + 2):
                if (0 <= i < 10) and (0 <= j < 10):#VERIFICA LOS LIMITES DE LA MATRIZ
                    if sopa[i][j][0] == palabra[indice] and (i, j) not in posiciones_visitadas:#VERIFICA SI COINCIDE EL CARACTER Y SI NO SE VISITO LA POSICION
                        if self.buscarresaltar(sopa, palabra, indice + 1, i, j, posiciones_visitadas + [(i, j)]):#LLAMA RECURSIVAMENTE A LA FUNCION
                            sopa[fila][columna] += '+'#RESALTA LA CELDA ACTUAL
                            return True
        return False

    def cargar_vector_desde_archivo(self, nombre_archivo, encoding='utf-8'):#UTF-8 POR SER LA MAS RECOMENDABLE
        vector_palabras = []#INICIALIZA LISTA PARA LAS PALABRAS
        try:
            with open(nombre_archivo, 'r', encoding=encoding) as archivo:#ABRE EL ARCHIVO  EN MODO LECTURA CON LA CODIFICACION ESPECIFICADA
                for linea in archivo:
                    palabra = linea.strip()#ELIMINA ESPACIOS EN BLANCO
                    if palabra:#SI LA LINEA NO ESTA VACIA
                        vector_palabras.append(palabra.upper())#METE LA PALABRA EN MAYUSCULAS
        except FileNotFoundError:
            print(f"El archivo {nombre_archivo} no se encontró.")
        except UnicodeDecodeError as e:
            print(f"Ocurrió un error de codificación al leer el archivo: {e}")
        except Exception as e:
            print(f"Ocurrió un error al leer el archivo: {e}")

        return vector_palabras#DEVUELVE LA LISTA DE PALABRAS
    
    def configurar_interfaz(self):
        #VENTANA PRINCIPAL
        self.root.title("Sopa de Letras")#TITULO DE LA VENTANA
        self.root.geometry(f"{self.root.winfo_screenwidth()}x{self.root.winfo_screenheight()}")#ESTABLECE EL TAMAÑO DE LA VENTANA SEGUN LA RESOLUCION DE LA PANTALLA
        self.root.attributes("-fullscreen", True)#HACE QUE LA VENTANA SEA PANTALLA COMPLETA
        self.root.configure(bg="lightblue")#ESTABLECE EL COLOR DE FONDO DE LA VENTANA

        #CARGA IMAGEN DE FONDO Y LA ESTABLECE EN LA VENTANA PRINCIPAL
        self.root.bg_image = PhotoImage(file='penguin.png')#CARGA LA IMAGEN
        bg_label = Label(self.root, image=self.root.bg_image)#CREA ETIQUETA CON LA IMAGEN DE FONDO
        bg_label.place(relwidth=1, relheight=1)#COLOCA LA ETIQUETA DE LA IMG PARA QUE OCUPE TODA LA VENTANA

        #CREA UN MARCO PARA LA SOPA DE LETRAS
        self.sopa_frame = Frame(self.root, bg="lightblue")#CREA UN MARCO CON FONDO AZUL CLARO
        self.sopa_frame.pack(side=TOP, pady=20)#EMPAQUETA EL MARCO EN LA PARTE SUPERIOR DE LA VENTANA CON MARGEN DE MAS DE 2O PIXELES

        #CREA UN MARCO PARA LOS CONTROLES
        self.controles_frame = Frame(self.root, bg="lightblue")#CREA EL MARCO CON FONDO AZUL CLARO
        self.controles_frame.pack(side=TOP, pady=20)#EMPAQUETA ESTE MARCO EN LA PARTE SUPERIOR PERO DEBAJO DEL ANTERIOR 
        
        #ETIQUETA PARA MOSTRAR EL PUNTAJE ACTUAL
        self.n_label = Label(self.controles_frame, text="0", font=("Arial", 18), bg="lightblue")#CREA LA ETIQUETA DEL PUNTAJE CON FUENTE ARIAL Y FONDO AZUL CLARO
        self.n_label.pack()#EMPAQUETA LA ETIQUETA EN EL MARCO DE CONTROLES

        #CAMPO PARA QUE EL USUARIO INGRESE LAS PALABRAS
        self.palabra_entry = Entry(self.controles_frame, font=("Arial", 18))#EL CAMPO CON FUENTE ARIAL
        self.palabra_entry.pack()#EMPAQUETA EL MARCO DE ENTRADA CON EL MARCO DE CONTROLES
        self.palabra_entry.bind("<Return>", self.ingresar_palabra)#ASOCIA LA TECLA ENTER PARA EJECUTARSE CUANDO SE PRESIONE

        #ETIQUETA PARA SELECCIONAR LA DIFICULTAD DEL JUEGO
        Label(self.controles_frame, text="Seleccione la dificultad", font=("Arial", 24)).pack(pady=10)
        #FUENTE ARIAL LO EMPAQUETA CON MARGEN SUPERIOR E INFERIOR A 10 PIXELES

        #CREA EL BOTON PARA SELECCIONAR DIFICIL CON FUENTE ARIAL FONDO ROJO Y TEXTO NEGRO Y LO ASOCIA CON LA FUNCION SELECCIONAR DIFICULTAD(1)
        self.boton_dificil = Button(self.controles_frame, text="Difícil (30 segundos)", font=("Arial", 18), bg="red", fg="black",
                                    command=lambda: self.seleccionar_dificultad(1))
        #CREA EL BOTON PARA SELECCIONAR MEDIO CON FUENTE ARIAL FONDO NARANJA Y TEXTO NEGRO Y LO ASOCIA CON LA FUNCION SELECCIONAR DIFICULTAD(2)
        self.boton_medio = Button(self.controles_frame, text="Medio (1 minuto)", font=("Arial", 18), bg="orange", fg="black",
                                    command=lambda: self.seleccionar_dificultad(2))
        #CREA EL BOTON PARA SELECCIONAR FACIL CON FUENTE ARIAL FONDO AMARILLO Y TEXTO NEGRO Y LO ASOCIA CON LA FUNCION SELECCIONAR DIFICULTAD(3)
        self.boton_facil = Button(self.controles_frame, text="Fácil (2 minutos)", font=("Arial", 18), bg="yellow", fg="black",
                                    command=lambda: self.seleccionar_dificultad(3))
        #CREA EL BOTON PARA SELECCIONAR PERSONALIZADO CON FUENTE ARIAL FONDO AZUL Y TEXTO NEGRO Y LO ASOCIA CON LA FUNCION SELECCIONAR DIFICULTAD(4)
        self.boton_personalizado = Button(self.controles_frame, text="Personalizado", font=("Arial", 18), bg="blue", fg="black",
                                            command=lambda: self.seleccionar_dificultad(4))
        #CREA UN BOTON PARA SALIR FUENTE ARIAL FONDO GRIS Y TEXTO BLANCO Y LO ASOCIA CON SELF.ROOT.DESTROY PARA CERRR LA APP
        self.boton_salir = Button(self.controles_frame, text="Salir", font=("Arial", 18), bg="grey", fg="white", command=self.root.destroy)

        # Empaqueta los botones en el marco de controles
        self.boton_dificil.pack(pady=5)  # Empaqueta el botón "Difícil" con un margen superior e inferior de 5 píxeles
        self.boton_medio.pack(pady=5)  # Empaqueta el botón "Medio" con un margen superior e inferior de 5 píxeles
        self.boton_facil.pack(pady=5)  # Empaqueta el botón "Fácil" con un margen superior e inferior de 5 píxeles
        self.boton_personalizado.pack(pady=5)  # Empaqueta el botón "Personalizado" con un margen superior e inferior de 5 píxeles
        self.boton_salir.pack(side=RIGHT, padx=10)  # Empaqueta el botón "Salir" en el lado derecho con un margen izquierdo y derecho de 10 píxeles

    def iniciar_juego(self, tiempo):
        #REINICIAR LA PUNTUACION Y LIMPIAR EL CAMPO DE ENTRADA DE LAS PALABRAS
        self.n_label['text'] = "0" #ESTABLECE LA ETIQUETA DE PUNTUACION A 0
        self.palabra_entry.delete(0, END)#BORRA EL CONTENIDO DEL CAMPO DE ENTRADA DE LAS PALABRAS
        self.palabra_entry.focus()#ENFOCA EL CURSOR EN EL CAMPO DE ENTRADA DE PALABRAS

        #GENERA LA SOPA DE LETRAS DESPUES DE SELECCIONAR LA DIFICULTAD
        self.cargarSopa()#LA GENERA
        self.mostrar_sopa() #ACTUALIZA LA INTERFAZ Y MUESTRA LA SOPA
        
        #CRONOMETRO
        cronometro = time.time()#GUARDA EL TIEMPO DE INICIO DEL JUEGO

        # Mientras el tiempo transcurrido sea menor que el tiempo máximo de juego (en minutos * 60 segundos)
        while time.time() - cronometro < tiempo * 60:
            self.root.update()  # Actualiza la ventana principal para reflejar cualquier cambio

        # Cuando el tiempo se agote, finaliza el juego
        self.finalizar_juego()  # Llama al método finalizar_juego para mostrar el mensaje de juego terminado

    def seleccionar_dificultad(self, dificultad):
        #DESHANILITA LOS BOTONES DE DIFICULTAD UNA VEZ SELECCIONADO UNO
        self.boton_dificil.configure(state="disabled")
        self.boton_medio.configure(state="disabled")
        self.boton_facil.configure(state="disabled")
        self.boton_personalizado.configure(state="disabled")
        #DETERMINA EL TIEMPO MAXIMO SEGUN DIFICULTAD ELEGIDA
        if dificultad == 1:#DIFICIL
            tiempo = 0.5
        elif dificultad == 2:#MEDIO
            tiempo = 1
        elif dificultad == 3:#FACIL
            tiempo = 2
        else:
            tiempo = simpledialog.askfloat("Tiempo", "Ingrese el tiempo en minutos:")#SOLICITA AL USUARIO EL TIEMPO PERSONALIZADO

        self.iniciar_juego(tiempo)#INICIA EL JUEGO CON EL TIEMPO DETERMINADO


    def mostrar_sopa(self):
        #ELIMINA LOS WIDGETS EXISTENTES PARA IR ACTUALIZANDO LA SOPA
        for widget in self.sopa_frame.winfo_children():
            widget.destroy()
        # ITERA SOBRE LAS POSICIONES DE LA SOPA
        for i in range(10):
            for j in range(10):
                # VERIFICA SI HAY UN + RESALTANDO
                if '+' in self.sopa[i][j]:
                    # SI LO HAY LO RESALTA CON EL COLOR VERDE
                    label = Label(self.sopa_frame, text=self.sopa[i][j][0], font=("Arial", 18), width=2, height=1, borderwidth=1, relief="solid", bg="green")
                else:
                     #  # SI NO LO DEJA EN GRIS O SEA IGUAL
                    label = Label(self.sopa_frame, text=self.sopa[i][j], font=("Arial", 18), width=2, height=1, borderwidth=1, relief="solid", bg="grey")
                #VUELVE A COLOCAR CORRECTAMENTE CADA ETIQUETA O SEA CELDA
                label.grid(row=i, column=j, padx=2, pady=2)

    def finalizar_juego(self):
        mensaje = f"Tu puntuación ha sido de {self.n_label['text']} puntos. ¿Quieres jugar de nuevo?"
        if messagebox.askyesno("Juego terminado", mensaje):
            self.root.destroy()  # Cerrar la ventana actual
            
            # Crear una nueva instancia de la aplicación para reiniciar
            root = Tk()
            app = SopaDeLetrasAPP(root)
            root.mainloop()
        else:
            self.root.destroy()  # Salir si el usuario no quiere jugar de nuevo


    def ingresar_palabra(self, event=None):
        palabra = self.palabra_entry.get().upper()#OBTIENE LA PALABRA INGRESADA Y LA CONVIERTE EN MAYUSCULA
        if palabra and palabra != "0":#VERIFICA SI LA PALABRA ES VALIDA Y DISTINTA DE 0
            if palabra in self.diccionario: #VERIFICA SI SE ENCUENTRA EN EL DICCIONARIO
                if self.verificarPalabra(self.sopa, palabra):#BUSCA EN LA SOPA DE LETRAS
                    if palabra not in self.encontradas and palabra in self.diccionario:#VERIFICA SI NO FUE ENCONTRADA ANTES
                        self.encontradas.append(palabra)#METE A LA LISTA DE ENCONTRADAS
                        self.n_label['text'] = int(self.n_label['text']) + 10 #SUMA 10 PUNTOS
                        self.verificarresaltar(self.sopa, palabra)#RESALTA LA PALABRA EN LA SOPA
                    else:#SI LA PALABRA YA FUE ENCONTRADA ANTERIORMENTE ESTE MENSAJE
                        messagebox.showerror("Error", "Palabra ya encontrada anteriormente :)")
                else:#SI NO SE ENCUENTRA EN LA SOPA DE LETRAS MUESTRA ESTE MENSAJE
                    messagebox.showerror("Error", f"{palabra} no se encuentra en la sopa de letras :)")
            else:#SI NO SE ENCUENTRA EN EL DICCIONARIO MUESTRA ESTE MENSAJE
                messagebox.showinfo("Información", f"{palabra}, no pertenece al diccionario :(, MALA SUERTE!!")
        elif palabra == "0":#SI INGRESA 0 FINALIZA EL JUEGO
            self.finalizar_juego()
        self.palabra_entry.delete(0, END)#BORRA EL CONTENIDO DE LA ENTRADA DE PALABRAS
        self.mostrar_sopa()#ACTUALIZA LA VISUALIZACION DE LA SOPA

if __name__ == "__main__":
    root = Tk()  # Crea la ventana principal de la aplicación
    menu = MenuVentana(root)  # Inicializa la ventana del menú principal
    root.mainloop()  # Inicia el bucle principal de la interfaz gráfica