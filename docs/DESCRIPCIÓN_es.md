# krunner-py-wk 1.3.1: descripción

## Análisis

krunner-py-wk lleva py-wk, el lector del Wiktionary inglés del autor, a KRunner, el lanzador de KDE Plasma 6. Se escribe `wk` y una palabra, y aparecen sus entradas: una por cada categoría gramatical de cada lengua, con la línea del lema y las primeras definiciones. Hasta la versión 1.0.1 se llamó krunner-py-wtk, como py-wk se llamaba py-wtk.

Los requisitos eran los de krunner-py-words, el runner del diccionario latino del autor: resultados mientras se escribe, los mismos que dan la ventana y la línea de comandos de py-wk, con sus ajustes, y acciones para copiar, abrir en línea y cambiar los ajustes. La diferencia es que Wiktionary está en la red. KRunner no podía quedarse esperando una página, ni había que pedir una por cada letra escrita. Hacía falta también poder limitar las lenguas en la propia consulta (`@la`, `@Spanish`) y sugerir otras páginas cuando una palabra no tiene la suya.

Fue desarrollado por Nicolas Vaughan, profesor asociado de Literatura de la Facultad de Artes y Humanidades de la Universidad de los Andes (Bogotá, Colombia), en noviembre de 2026. Es software libre, bajo la Licencia Pública General de GNU, versión 3 o posterior, como py-wk. El contenido de las entradas es de Wiktionary y sus autores, bajo la licencia CC BY-SA 4.0. El software y el contenido libres que usa, con sus autores y licencias, están en [TERCEROS_es.md](TERCEROS_es.md).

## Diseño

Son cuatro módulos de Python. `krunner_py_wk.py` es el runner: implementa la interfaz `org.kde.krunner1` de D-Bus (Actions, Match, Run). `lookup.py` convierte las entradas de py-wk en resultados breves y no sabe nada de D-Bus, así que se prueba solo. `runner_settings.py` guarda los ajustes en `~/.config/krunner-py-wk/settings.ini`, y `settings_dialog.py` es la ventana que los cambia. `install.py` escribe los tres archivos que necesitan KRunner, D-Bus y el menú; `uninstall.py` los quita.

La decisión principal fue responder de forma asíncrona. Si la consulta se respondió hace un momento, sus resultados están en memoria y vuelven enseguida. Si no, el runner espera una pausa breve en la escritura (350 milisegundos); una consulta que la tecla siguiente ya reemplazó nunca se envía, y solo la última se busca, en un hilo aparte. Las páginas quedan además en la caché en disco de py-wk.

Cada resultado es una categoría gramatical de una lengua: la palabra, la lengua y la categoría, la línea del lema y las primeras definiciones, en texto con estilo, escapado. Copiar se lleva todas las definiciones.

## Implementación

Está escrito en Python 3.14 o posterior, con dbus-python y PyGObject para D-Bus y Tkinter para la ventana de ajustes. El runner tiene unas 970 líneas de Python; con las pruebas y las herramientas de publicación, unas 3500.

### Las entradas

El runner pide a py-wk su presentación breve de la entrada y la corta en partes, siguiendo su índice: la línea del lema y las definiciones numeradas. Las subacepciones se pliegan en la acepción a la que pertenecen, como en “inflection of x:”. Las definiciones largas se cortan en una palabra entera, con puntos suspensivos.

### La red

Un error de red se muestra como una nota y no se recuerda, para que la consulta siguiente lo intente otra vez. Una palabra sin página da las páginas cuyo título empieza como ella.

### El cambio de nombre

`install.py` quita los tres archivos de krunner-py-wtk, solo si nombran su servicio, su programa o su carpeta, y detiene el runner viejo; los ajustes viejos pasan una vez a la carpeta nueva.

### Paquete y publicación

Desde la 1.2 hay un RPM, que se compila en Copr con el paquete de py-wk como dependencia; su servicio de D-Bus le da al runner la carpeta `/usr/share/py-wk`. Como el paquete de py-wk pide Python 3.15, el del runner solo se compila para Fedora 45 y posteriores. Las herramientas de publicación son las de krunner-py-words: `tools/release.py` corre las pruebas, hace el RPM firmado y un ZIP del código, firma cada archivo y comprueba cada firma solo con la clave publicada (`tools/sign_release.py`); manda el RPM fuente a Copr y espera su compilación, y solo entonces pone la etiqueta firmada, publica la versión en GitHub y la guarda en Zenodo (`tools/zenodo.py`).

## Validación

Hay 52 pruebas en `tests/`, con unittest. Las 22 del runner revisan la lectura de una consulta (la palabra y las lenguas con `@`), el recorte de las definiciones largas, las entradas sacadas de una página presentada (categorías, líneas del lema, subacepciones, lenguas), las sugerencias para una palabra sin página, la memoria de las consultas recientes y que los errores de red no se recuerden, los resultados del runner (y que de una ráfaga de teclas solo se busque la última consulta), el archivo de ajustes, con sus valores equivocados, que la versión sea la del spec y que una palabra que empieza por guion llegue a `py-wk-gui` como palabra y no como opción. No necesitan la red: usan una página hecha para ellas. Las otras 30 revisan las herramientas de publicación: las firmas, lo que queda en `dist/` (y que en `build/` no quede ningún paquete viejo) y el depósito para Zenodo, con un Zenodo simulado y una clave hecha para las pruebas. `tools/test.py` las corre a la vez, cada archivo en un proceso propio, en unos seis segundos; el `%check` del RPM corre las del runner con el py-wk instalado.

Se comprobó también a mano: el runner respondió por D-Bus como le pregunta KRunner y se usó en KRunner mismo; el RPM se compiló aquí y se revisó su contenido.

### Auditoría de seguridad

A fines de 2026 se auditó el runner junto con py-wk. KRunner recibe todo texto escapado con `html.escape`, la dirección que se abre es siempre la de la entrada en el Wiktionary y `Run` solo acepta los resultados de la última respuesta. Lo único que falló era más un error que un peligro: Intro le pasaba a `py-wk-gui` la palabra antes que sus opciones, así que un sufijo como *-ism* se leía como opción y la ventana no se abría. Ahora `window_command` pone las opciones primero y la palabra después de `--`. Los caracteres de control que pudiera traer una página los quita py-wk al leerla.

## Plataforma

Funciona en Linux con KDE Plasma 6, cuyo KRunner admite runners por D-Bus; se usa en Fedora 45. Necesita Python 3.14 o posterior, py-wk (su paquete, del proyecto nivaca/py-wk de Copr, para Fedora 45 y posteriores, o una carpeta con su código, junto a la del runner), python3-dbus y python3-gobject, y python3-tkinter para la ventana de ajustes. Necesita internet para las palabras que no estén en la caché de py-wk.

## Ambiente

Fue desarrollado en Fedora con KDE Plasma 6 y Python 3.14. El código está en GitHub (https://github.com/nivaca/krunner-py-wk), donde se publican las versiones: desde la 1.2, el RPM firmado, un ZIP del código, las firmas, `SHA256SUMS` y la clave pública. El RPM se compila en Copr (nivaca/krunner-py-wk), y cada versión desde la 1.2 se guarda en Zenodo (DOI 10.5281/zenodo.24988124). Se instala con `sudo dnf copr enable nivaca/krunner-py-wk` y `sudo dnf install krunner-py-wk`, o, desde el código, con `python3 install.py [--py-wk CARPETA]`, que escribe el complemento de KRunner, el servicio `io.github.nivaca.PyWkKRunner` de D-Bus y la entrada del menú, y reinicia KRunner; `python3 uninstall.py` los quita. Los ajustes viven en `~/.config/krunner-py-wk/settings.ini`. Las pruebas se corren con `python3 tools/test.py`.
