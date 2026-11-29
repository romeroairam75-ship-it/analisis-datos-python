APOCALIPSIS 3D – Supervivencia Zombie

Descripción del proyecto

APOCALIPSIS 3D es un videojuego de supervivencia desarrollado en Python con perspectiva en primera persona y ambientación postapocalíptica.

El jugador debe sobrevivir a diferentes oleadas de zombies en una ciudad en ruinas, utilizando un arma y contando con el apoyo de dos soldados aliados controlados por el programa.

El objetivo es eliminar enemigos, administrar la munición y mantener la salud durante el mayor número posible de oleadas.

Tecnologías utilizadas

* Python: lenguaje de programación principal.
* Ursina Engine: creación del entorno tridimensional, personajes, cámara y mecánicas del videojuego.
* Panda3D: configuración gráfica y suavizado de bordes.
* Pillow (PIL): generación de texturas procedurales.
* Math: operaciones matemáticas y cálculos de movimiento.
* Random: generación aleatoria de elementos y características del escenario.

Características principales

1. Entorno tridimensional

* Ciudad con edificios y estructuras en ruinas.
* Vehículos abandonados, algunos volcados o en llamas.
* Escombros y manchas de sangre.
* Lluvia, niebla, humo y efectos de relámpagos.
* Farolas con efectos de parpadeo.

2. Sistema de combate

* Perspectiva en primera persona.
* Arma con animación de disparo y retroceso.
* Disparo automático al mantener presionado el botón izquierdo del mouse.
* Sistema de recarga.
* Detección de impactos mediante raycasting.
* Daño adicional al acertar en la cabeza de los zombies.

3. Sistema de enemigos

* Zombies con modelos tridimensionales construidos mediante figuras geométricas.
* Movimiento y seguimiento hacia la posición del jugador.
* Animaciones de desplazamiento y ataque.
* Sistema de salud y daño.
* Eliminación de enemigos y registro de bajas.

4. Soldados aliados

El videojuego incorpora dos soldados aliados que siguen al jugador, identifican zombies cercanos y realizan disparos automáticos para ayudar durante el combate.

5. Sistema de oleadas

* Generación progresiva de enemigos.
* Incremento de la cantidad de zombies en cada oleada.
* Aumento gradual de la resistencia y velocidad de los enemigos.
* Recuperación parcial de salud al comenzar una nueva oleada.
* Munición adicional al iniciar cada oleada.

6. Interfaz gráfica

Durante la partida se muestran los siguientes indicadores:

* Salud del jugador.
* Barra de vida.
* Número de oleada.
* Cantidad de bajas.
* Munición disponible y reserva.

Cuando la salud llega a cero, aparece una pantalla de derrota que muestra la oleada alcanzada y las bajas registradas.

Controles

Tecla o botón	Acción
W, A, S, D	Movimiento
Mouse	Orientación de la cámara
Barra espaciadora	Saltar
Clic izquierdo	Disparar
R	Recargar
ESC	Salir del videojuego

Instalación y ejecución

Requisitos

* Python instalado.
* Ursina Engine.
* Pillow.

Instalación de dependencias

pip install ursina pillow

Ejecución

Guarda el código fuente con el nombre apocalipsis_3d.py y ejecuta el siguiente comando:

python apocalipsis_3d.py

Organización del proyecto

Videojuego-Python/
│
├── README.md
├── apocalipsis_3d.py
│
└── Evidencias/
    ├── README.md
    ├── captura-01.jpg
    ├── captura-02.jpg
    ├── captura-03.jpg
    └── captura-04.jpg

Desarrollo y aprendizaje

Este proyecto permitió aplicar conocimientos de programación en Python mediante el desarrollo de un videojuego tridimensional.

Durante su desarrollo se utilizaron conceptos de programación orientada a objetos para representar enemigos y personajes aliados, funciones para organizar las mecánicas, estructuras de control para gestionar las oleadas y detección de impactos para implementar el sistema de combate.

También se integraron elementos gráficos, animaciones y efectos ambientales para construir un escenario interactivo.

Evidencias del proyecto

En la carpeta Evidencias se incluyen capturas de la ejecución del videojuego, donde se pueden observar el escenario tridimensional, los enemigos, el arma y los indicadores de la partida.
