# krunner-py-wk 1.1: descripción

## Análisis

krunner-py-wk lleva py-wk, el lector del Wiktionary inglés del autor, a KRunner, el lanzador de KDE Plasma 6. Se escribe `wk` y una palabra, y aparecen sus entradas: una por cada categoría gramatical de cada lengua, con la línea del lema y las primeras definiciones. Hasta la versión 1.0.1 se llamó krunner-py-wtk, como py-wk se llamaba py-wtk.

Los requisitos eran los de krunner-py-words, el runner del diccionario latino del autor: resultados mientras se escribe, los mismos que dan la ventana y la línea de comandos de py-wk, con sus ajustes, y acciones para copiar, abrir en línea y cambiar los ajustes. La diferencia es que Wiktionary está en la red. KRunner no podía quedarse esperando una página, ni había que pedir una por cada letra escrita. Hacía falta también poder limitar las lenguas en la propia consulta (`@la`, `@Spanish`) y sugerir otras páginas cuando una palabra no tiene la suya.

Fue desarrollado por Nicolas Vaughan, profesor asociado de Literatura de la Facultad de Artes y Humanidades de la Universidad de los Andes (Bogotá, Colombia), en noviembre de 2026. Es software libre, bajo la Licencia Pública General de GNU, versión 3 o posterior, como py-wk. El contenido de las entradas es de Wiktionary y sus autores, bajo la licencia CC BY-SA 4.0. El software y el contenido libres que usa, con sus autores y licencias, están en [TERCEROS_es.md](TERCEROS_es.md).

## Diseño

Son cuatro módulos de Python. `krunner_py_wk.py` es el runner: implementa la interfaz `org.kde.krunner1` de D-Bus (Actions, Match, Run). `lookup.py` convierte las entradas de py-wk en resultados breves y no sabe nada de D-Bus, así que se prueba solo. `runner_settings.py` guarda los ajustes en `~/.config/krunner-py-wk/settings.ini`, y `settings_dialog.py` es la ventana que los cambia. `install.py` escribe los tres archivos que necesitan KRunner, D-Bus y el menú; `uninstall.py` los quita.

La decisión principal fue responder de forma asíncrona. Si la consulta se respondió hace un momento, sus resultados están en memoria y vuelven enseguida. Si no, el runner espera una pausa breve en la escritura (350 milisegundos); una consulta que la tecla siguiente ya reemplazó nunca se envía, y solo la última se busca, en un hilo aparte. Las páginas quedan además en la caché en disco de py-wk.

Cada resultado es una categoría gramatical de una lengua: la palabra, la lengua y la categoría, la línea del lema y las primeras definiciones, en texto con estilo, escapado. Copiar se lleva todas las definiciones.

## Implementación

Está escrito en Python 3.14 o posterior, con dbus-python y PyGObject para D-Bus y Tkinter para la ventana de ajustes. El runner tiene unas 970 líneas de Python; con las pruebas, unas 1.300.

### Las entradas

El runner pide a py-wk su presentación breve de la entrada y la corta en partes, siguiendo su índice: la línea del lema y las definiciones numeradas. Las subacepciones se pliegan en la acepción a la que pertenecen, como en «inflection of x:». Las definiciones largas se cortan en una palabra entera, con puntos suspensivos.

### La red

Un error de red se muestra como una nota y no se recuerda, para que la consulta siguiente lo intente otra vez. Una palabra sin página da las páginas cuyo título empieza como ella.

### El cambio de nombre

`install.py` quita los tres archivos de krunner-py-wtk, solo si nombran su servicio, su programa o su carpeta, y detiene el runner viejo; los ajustes viejos pasan una vez a la carpeta nueva.

## Validación

Hay 19 pruebas en `tests/`, con unittest. Revisan la lectura de una consulta (la palabra y las lenguas con `@`), el recorte de las definiciones largas, las entradas sacadas de una página presentada (categorías, líneas del lema, subacepciones, lenguas), las sugerencias para una palabra sin página, la memoria de las consultas recientes y que los errores de red no se recuerden, los resultados del runner (y que de una ráfaga de teclas solo se busque la última consulta) y el archivo de ajustes, con sus valores equivocados. No necesitan la red: usan una página hecha para ellas.

Se comprobó también a mano: el runner respondió por D-Bus como le pregunta KRunner y se usó en KRunner mismo.

## Plataforma

Funciona en Linux con KDE Plasma 6, cuyo KRunner admite runners por D-Bus; se usa en Fedora 45. Necesita Python 3.14 o posterior, py-wk (una carpeta con su código, junto a la del runner), python3-dbus y python3-gobject, y python3-tkinter para la ventana de ajustes. Necesita internet para las palabras que no estén en la caché de py-wk.

## Ambiente

Fue desarrollado en Fedora con KDE Plasma 6 y Python 3.14. El código está en GitHub (https://github.com/nivaca/krunner-py-wk), donde se publican las versiones, cada una con un ZIP del programa. Se instala con `python3 install.py [--py-wk CARPETA]`, que escribe el complemento de KRunner, el servicio `io.github.nivaca.PyWkKRunner` de D-Bus y la entrada del menú, y reinicia KRunner; `python3 uninstall.py` los quita. Los ajustes viven en `~/.config/krunner-py-wk/settings.ini`. No tiene paquete para Fedora ni depósito en Zenodo.
