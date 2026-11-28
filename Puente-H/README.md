Puente H para control de motor de corriente continua

1. Descripción del proyecto

El presente proyecto consiste en el diseño, construcción y comprobación experimental de un circuito electrónico tipo Puente H, desarrollado para controlar el sentido de giro de un motor de corriente continua (DC).

El sistema se basa en una configuración electrónica de cuatro transistores de potencia que permite modificar la polaridad aplicada a las terminales del motor. Mediante la activación selectiva de diferentes pares de transistores, es posible cambiar el sentido de circulación de la corriente a través del motor y, en consecuencia, invertir su dirección de rotación.

Para el desarrollo del circuito se emplearon transistores TIP41C como elementos principales de conmutación, transistores 2N2222A en la etapa de control, resistencias para el acondicionamiento de las señales y diodos de protección para las trayectorias de corriente generadas por el motor.

El proyecto contempló el análisis del diagrama electrónico, la elaboración de una simulación en Tinkercad y la implementación física del circuito sobre una protoboard. Estas etapas permitieron relacionar el comportamiento teórico del sistema con su funcionamiento experimental.

2. Objetivo del proyecto

Diseñar e implementar un circuito Puente H capaz de controlar el sentido de giro de un motor de corriente continua mediante la conmutación electrónica de transistores.

Asimismo, comprender los principios de funcionamiento de los dispositivos semiconductores de potencia, analizar las trayectorias de corriente dentro del circuito y aplicar técnicas de simulación y montaje experimental para verificar el comportamiento de un sistema de control electromecánico.

3. Fundamento teórico

3.1. Funcionamiento del Puente H

El Puente H es una configuración electrónica utilizada para controlar motores de corriente continua. Su estructura está formada por cuatro elementos de conmutación distribuidos alrededor de la carga, formando una disposición similar a la letra H.

Su funcionamiento se basa en modificar la polaridad de alimentación aplicada al motor mediante la activación de pares de transistores ubicados en posiciones diagonales del circuito.

Cuando se activa un primer par diagonal, la corriente circula a través del motor en una dirección determinada, produciendo un sentido de giro. Al activar el par diagonal opuesto, se invierte la polaridad aplicada al motor y, por lo tanto, cambia su sentido de rotación.

Esta configuración permite implementar funciones de giro en ambos sentidos sin necesidad de invertir manualmente las conexiones físicas del motor.

3.2. Etapa de potencia

La etapa de potencia está constituida por cuatro transistores TIP41C, identificados en el diagrama como Q1, Q2, Q3 y Q4.

Estos dispositivos funcionan como elementos de conmutación encargados de establecer las trayectorias de corriente necesarias para controlar el motor.

La disposición de los transistores permite seleccionar diferentes combinaciones de conducción para modificar la polaridad aplicada a la carga.

3.3. Etapa de control

La etapa de control incorpora transistores 2N2222A, identificados como Q5 y Q6 en el diagrama, junto con resistencias y elementos de señalización.

Su función consiste en participar en el acondicionamiento y control de las señales que gobiernan la activación de la etapa de potencia.

Esta separación permite comprender la diferencia entre la sección encargada de generar las señales de control y la sección que maneja la corriente suministrada al motor.

3.4. Protección del circuito

El diagrama contempla diodos asociados a la etapa de potencia para proporcionar trayectorias de circulación a las corrientes transitorias generadas por el comportamiento inductivo del motor.

Estos elementos contribuyen a proteger los dispositivos semiconductores frente a las variaciones de tensión que pueden producirse durante los procesos de conmutación.

4. Componentes y materiales utilizados

* 4 transistores TIP41C: elementos principales de conmutación de la etapa de potencia.
* Transistores 2N2222A: utilizados en la etapa de control.
* Resistencias: empleadas para limitar y acondicionar las corrientes de control de los transistores.
* Diodos: incorporados como elementos de protección frente a corrientes transitorias del motor.
* Motor de corriente continua: elemento electromecánico cuya dirección de giro se controla mediante el Puente H.
* Diodos LED: utilizados como elementos visuales de señalización en el montaje.
* Pulsadores: elementos de mando para introducir señales de control.
* Protoboard: plataforma utilizada para realizar el montaje experimental.
* Cables de conexión: empleados para establecer las conexiones eléctricas entre los componentes.
* Fuente de alimentación: proporciona la energía necesaria para el funcionamiento de las diferentes etapas.

5. Herramientas de diseño y simulación

Tinkercad

Se utilizó Tinkercad como herramienta de diseño y simulación para representar las conexiones del circuito y visualizar la interacción entre los componentes electrónicos.

La plataforma permitió trabajar con una representación del sistema que incorpora un Arduino Uno, una protoboard, elementos de señalización y un motor de corriente continua.

La simulación facilitó el análisis de las conexiones y la comprensión de la relación entre las señales de control y el comportamiento del motor.

6. Desarrollo e implementación

6.1. Análisis del diagrama electrónico

Se realizó el análisis del esquema del Puente H para identificar la distribución de los transistores de potencia, los dispositivos de control, las resistencias y los diodos de protección.

Se estudió la función de cada componente y la relación entre las diferentes etapas del circuito.

6.2. Diseño y simulación

Se elaboró una representación del circuito en Tinkercad con el propósito de visualizar las conexiones y comprender la interacción entre los elementos electrónicos.

Esta etapa permitió analizar la organización general del sistema antes de realizar su implementación física.

6.3. Montaje en protoboard

Se llevó a cabo el montaje experimental utilizando una protoboard, colocando los transistores, resistencias, diodos, LED y pulsadores de acuerdo con el diseño establecido.

Se realizaron las conexiones entre las etapas de control y potencia, procurando mantener una distribución ordenada que facilitara la revisión y comprobación del circuito.

6.4. Integración de las etapas de control y potencia

Se integraron los elementos encargados de generar las señales de control con los transistores de potencia responsables de accionar el motor.

Durante esta etapa se analizó la importancia de establecer correctamente las conexiones para conseguir que los dispositivos de conmutación respondieran a las señales de mando.

6.5. Pruebas y verificación experimental

Se realizaron pruebas para comprobar el comportamiento del circuito y verificar la respuesta del motor ante las diferentes señales de control.

Durante el proceso se revisaron las conexiones y el funcionamiento de los componentes, realizando ajustes hasta conseguir el comportamiento esperado del sistema.

7. Principio de control del sentido de giro

El funcionamiento del Puente H se fundamenta en la activación alternada de pares diagonales de transistores.

Estado de control	Comportamiento esperado
Activación del primer par diagonal	Giro del motor en un sentido
Activación del segundo par diagonal	Giro del motor en sentido contrario
Transistores de potencia desactivados	Motor sin accionamiento eléctrico

La selección de los pares de conmutación determina la dirección de circulación de corriente a través del motor.

Es importante evitar la activación simultánea de los transistores de una misma rama, ya que podría producir un cortocircuito entre los terminales de alimentación.

8. Resultados y observaciones

El desarrollo experimental permitió estudiar el comportamiento de una configuración Puente H y comprender la función de los transistores como dispositivos de conmutación para el control de motores de corriente continua.

La simulación en Tinkercad proporcionó una representación visual de las conexiones, mientras que el montaje en protoboard permitió trabajar directamente con los componentes electrónicos y analizar su comportamiento físico.

Durante las pruebas fue necesario revisar la distribución de las conexiones y la respuesta de los transistores para conseguir el funcionamiento adecuado del sistema.

El proyecto permitió identificar la importancia de la correcta selección de las señales de control y de la coordinación entre los dispositivos de potencia para obtener la inversión del sentido de giro.

9. Conocimientos técnicos desarrollados

* Comprensión de la arquitectura y funcionamiento de un circuito Puente H.
* Principios de conmutación mediante transistores BJT.
* Aplicación de transistores TIP41C en etapas de potencia.
* Uso de transistores 2N2222A en circuitos de control.
* Interpretación de diagramas electrónicos.
* Análisis de trayectorias de corriente.
* Implementación de diodos de protección.
* Control de motores de corriente continua.
* Diseño y simulación de circuitos electrónicos en Tinkercad.
* Construcción y comprobación experimental de circuitos en protoboard.
* Integración de etapas de control y potencia.

10. Conclusión

El desarrollo del proyecto permitió comprender los principios de funcionamiento de un circuito Puente H y su aplicación en el control de motores de corriente continua.

Mediante el análisis del diagrama, la simulación en Tinkercad y la construcción experimental en protoboard, se estudiaron las funciones de los dispositivos semiconductores utilizados para controlar la dirección de circulación de corriente a través del motor.

La implementación permitió fortalecer conocimientos de electrónica analógica y de potencia, especialmente en el uso de transistores BJT, elementos de protección y circuitos de conmutación.

Asimismo, la práctica contribuyó al desarrollo de habilidades de análisis, interpretación de diagramas, identificación de fallas y comprobación de circuitos electrónicos, conocimientos fundamentales para el diseño de sistemas de control y automatización en Ingeniería Mecatrónica.

11. Evidencias del proyecto

Se incluyen fotografías del diseño y simulación en Tinkercad, el diagrama electrónico de referencia y el montaje físico realizado sobre protoboard.

Este material permite documentar las diferentes etapas del desarrollo y complementar la descripción técnica del circuito implementado.





Puente H para control de motor de corriente continua

1. Descripción del proyecto

El presente proyecto consiste en el diseño, construcción y comprobación experimental de un circuito electrónico tipo Puente H, desarrollado para controlar el sentido de giro de un motor de corriente continua (DC).

El sistema se basa en una configuración electrónica de cuatro transistores de potencia que permite modificar la polaridad aplicada a las terminales del motor. Mediante la activación selectiva de diferentes pares de transistores, es posible cambiar el sentido de circulación de la corriente a través del motor y, en consecuencia, invertir su dirección de rotación.

Para el desarrollo del circuito se emplearon transistores TIP41C como elementos principales de conmutación, transistores 2N2222A en la etapa de control, resistencias para el acondicionamiento de las señales y diodos de protección para las trayectorias de corriente generadas por el motor.

El proyecto contempló el análisis del diagrama electrónico, la elaboración de una simulación en Tinkercad y la implementación física del circuito sobre una protoboard. Estas etapas permitieron relacionar el comportamiento teórico del sistema con su funcionamiento experimental.

2. Objetivo del proyecto

Diseñar e implementar un circuito Puente H capaz de controlar el sentido de giro de un motor de corriente continua mediante la conmutación electrónica de transistores.

Asimismo, comprender los principios de funcionamiento de los dispositivos semiconductores de potencia, analizar las trayectorias de corriente dentro del circuito y aplicar técnicas de simulación y montaje experimental para verificar el comportamiento de un sistema de control electromecánico.

3. Fundamento teórico

3.1. Funcionamiento del Puente H

El Puente H es una configuración electrónica utilizada para controlar motores de corriente continua. Su estructura está formada por cuatro elementos de conmutación distribuidos alrededor de la carga, formando una disposición similar a la letra H.

Su funcionamiento se basa en modificar la polaridad de alimentación aplicada al motor mediante la activación de pares de transistores ubicados en posiciones diagonales del circuito.

Cuando se activa un primer par diagonal, la corriente circula a través del motor en una dirección determinada, produciendo un sentido de giro. Al activar el par diagonal opuesto, se invierte la polaridad aplicada al motor y, por lo tanto, cambia su sentido de rotación.

Esta configuración permite implementar funciones de giro en ambos sentidos sin necesidad de invertir manualmente las conexiones físicas del motor.

3.2. Etapa de potencia

La etapa de potencia está constituida por cuatro transistores TIP41C, identificados en el diagrama como Q1, Q2, Q3 y Q4.

Estos dispositivos funcionan como elementos de conmutación encargados de establecer las trayectorias de corriente necesarias para controlar el motor.

La disposición de los transistores permite seleccionar diferentes combinaciones de conducción para modificar la polaridad aplicada a la carga.

3.3. Etapa de control

La etapa de control incorpora transistores 2N2222A, identificados como Q5 y Q6 en el diagrama, junto con resistencias y elementos de señalización.

Su función consiste en participar en el acondicionamiento y control de las señales que gobiernan la activación de la etapa de potencia.

Esta separación permite comprender la diferencia entre la sección encargada de generar las señales de control y la sección que maneja la corriente suministrada al motor.

3.4. Protección del circuito

El diagrama contempla diodos asociados a la etapa de potencia para proporcionar trayectorias de circulación a las corrientes transitorias generadas por el comportamiento inductivo del motor.

Estos elementos contribuyen a proteger los dispositivos semiconductores frente a las variaciones de tensión que pueden producirse durante los procesos de conmutación.

4. Componentes y materiales utilizados

* 4 transistores TIP41C: elementos principales de conmutación de la etapa de potencia.
* Transistores 2N2222A: utilizados en la etapa de control.
* Resistencias: empleadas para limitar y acondicionar las corrientes de control de los transistores.
* Diodos: incorporados como elementos de protección frente a corrientes transitorias del motor.
* Motor de corriente continua: elemento electromecánico cuya dirección de giro se controla mediante el Puente H.
* Diodos LED: utilizados como elementos visuales de señalización en el montaje.
* Pulsadores: elementos de mando para introducir señales de control.
* Protoboard: plataforma utilizada para realizar el montaje experimental.
* Cables de conexión: empleados para establecer las conexiones eléctricas entre los componentes.
* Fuente de alimentación: proporciona la energía necesaria para el funcionamiento de las diferentes etapas.

5. Herramientas de diseño y simulación

Tinkercad

Se utilizó Tinkercad como herramienta de diseño y simulación para representar las conexiones del circuito y visualizar la interacción entre los componentes electrónicos.

La plataforma permitió trabajar con una representación del sistema que incorpora un Arduino Uno, una protoboard, elementos de señalización y un motor de corriente continua.

La simulación facilitó el análisis de las conexiones y la comprensión de la relación entre las señales de control y el comportamiento del motor.

6. Desarrollo e implementación

6.1. Análisis del diagrama electrónico

Se realizó el análisis del esquema del Puente H para identificar la distribución de los transistores de potencia, los dispositivos de control, las resistencias y los diodos de protección.

Se estudió la función de cada componente y la relación entre las diferentes etapas del circuito.

6.2. Diseño y simulación

Se elaboró una representación del circuito en Tinkercad con el propósito de visualizar las conexiones y comprender la interacción entre los elementos electrónicos.

Esta etapa permitió analizar la organización general del sistema antes de realizar su implementación física.

6.3. Montaje en protoboard

Se llevó a cabo el montaje experimental utilizando una protoboard, colocando los transistores, resistencias, diodos, LED y pulsadores de acuerdo con el diseño establecido.

Se realizaron las conexiones entre las etapas de control y potencia, procurando mantener una distribución ordenada que facilitara la revisión y comprobación del circuito.

6.4. Integración de las etapas de control y potencia

Se integraron los elementos encargados de generar las señales de control con los transistores de potencia responsables de accionar el motor.

Durante esta etapa se analizó la importancia de establecer correctamente las conexiones para conseguir que los dispositivos de conmutación respondieran a las señales de mando.

6.5. Pruebas y verificación experimental

Se realizaron pruebas para comprobar el comportamiento del circuito y verificar la respuesta del motor ante las diferentes señales de control.

Durante el proceso se revisaron las conexiones y el funcionamiento de los componentes, realizando ajustes hasta conseguir el comportamiento esperado del sistema.

7. Principio de control del sentido de giro

El funcionamiento del Puente H se fundamenta en la activación alternada de pares diagonales de transistores.

Estado de control	Comportamiento esperado
Activación del primer par diagonal	Giro del motor en un sentido
Activación del segundo par diagonal	Giro del motor en sentido contrario
Transistores de potencia desactivados	Motor sin accionamiento eléctrico

La selección de los pares de conmutación determina la dirección de circulación de corriente a través del motor.

Es importante evitar la activación simultánea de los transistores de una misma rama, ya que podría producir un cortocircuito entre los terminales de alimentación.

8. Resultados y observaciones

El desarrollo experimental permitió estudiar el comportamiento de una configuración Puente H y comprender la función de los transistores como dispositivos de conmutación para el control de motores de corriente continua.

La simulación en Tinkercad proporcionó una representación visual de las conexiones, mientras que el montaje en protoboard permitió trabajar directamente con los componentes electrónicos y analizar su comportamiento físico.

Durante las pruebas fue necesario revisar la distribución de las conexiones y la respuesta de los transistores para conseguir el funcionamiento adecuado del sistema.

El proyecto permitió identificar la importancia de la correcta selección de las señales de control y de la coordinación entre los dispositivos de potencia para obtener la inversión del sentido de giro.

9. Conocimientos técnicos desarrollados

* Comprensión de la arquitectura y funcionamiento de un circuito Puente H.
* Principios de conmutación mediante transistores BJT.
* Aplicación de transistores TIP41C en etapas de potencia.
* Uso de transistores 2N2222A en circuitos de control.
* Interpretación de diagramas electrónicos.
* Análisis de trayectorias de corriente.
* Implementación de diodos de protección.
* Control de motores de corriente continua.
* Diseño y simulación de circuitos electrónicos en Tinkercad.
* Construcción y comprobación experimental de circuitos en protoboard.
* Integración de etapas de control y potencia.

10. Conclusión

El desarrollo del proyecto permitió comprender los principios de funcionamiento de un circuito Puente H y su aplicación en el control de motores de corriente continua.

Mediante el análisis del diagrama, la simulación en Tinkercad y la construcción experimental en protoboard, se estudiaron las funciones de los dispositivos semiconductores utilizados para controlar la dirección de circulación de corriente a través del motor.

La implementación permitió fortalecer conocimientos de electrónica analógica y de potencia, especialmente en el uso de transistores BJT, elementos de protección y circuitos de conmutación.

Asimismo, la práctica contribuyó al desarrollo de habilidades de análisis, interpretación de diagramas, identificación de fallas y comprobación de circuitos electrónicos, conocimientos fundamentales para el diseño de sistemas de control y automatización en Ingeniería Mecatrónica.

11. Evidencias del proyecto

Se incluyen fotografías del diseño y simulación en Tinkercad, el diagrama electrónico de referencia y el montaje físico realizado sobre protoboard.

Este material permite documentar las diferentes etapas del desarrollo y complementar la descripción técnica del circuito implementado.
