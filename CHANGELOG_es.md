# Registro de cambios

Los cambios notables de krunner-py-wk (llamado krunner-py-wtk hasta la
1.0.1). Las versiones publicadas, con sus archivos, están en
[GitHub](https://github.com/nivaca/krunner-py-wk/releases).
Cada entrada conserva el nombre que tenía su versión.

## Sin publicar

## 1.3.1 — 2027-01-01

- La documentación, revisada en español y en inglés: redacción más sucinta y
  algunas erratas.
- `tools/release.py --keep-in-dist`, el último paso de una publicación,
  borra también los ZIP y los .tar.gz que versiones anteriores dejaron
  sueltos en `build/` (`OLD_IN_BUILD`): `build/` ya no guarda versiones
  viejas. `build/rpm/` y `build/release/` no se tocan.

## 1.3 — 2026-12-29

- Enter sobre una entrada cuya palabra empieza por un guion, como el
  sufijo `-ism`, vuelve a abrir la ventana de py-wk: el lanzador
  (`window_command`) le da a `py-wk-gui` primero sus opciones y la palabra
  después de `--`, de modo que nunca se toma por una opción (antes la
  ventana no se abría: “unrecognized arguments: -ism”). Pruebas en
  `tests/test_runner.py`.
- El depósito de Zenodo lleva el código de la etiqueta en un `.zip`
  (`krunner-py-wk-VERSIÓN-source.zip`, hecho con `git archive`), con su
  firma, un `SHA256SUMS` firmado y la clave pública; antes era un `.tar.gz`.
  `dist/` ya no guarda una copia: el ZIP de la versión, que se guarda allí,
  tiene los mismos archivos. `tools/zenodo.py` sigue aceptando un depósito
  con `.tar.gz`, como los borradores de antes.

## 1.2 — 2026-12-08

- **Un paquete RPM para Fedora**, en Copr (`sudo dnf copr enable
  nivaca/krunner-py-wk && sudo dnf install krunner-py-wk`, que trae
  también py-wk), para Fedora 45 y posteriores. Instala para todos los
  usuarios los mismos tres archivos que `install.py`, y usa el py-wk de
  `/usr/share/py-wk`.
- **Cada versión firmada**: el RPM (por dentro y con una firma aparte,
  `.asc`), el ZIP del código, `SHA256SUMS` y su firma, y la etiqueta, con
  la clave cuya parte pública está en `packaging/RPM-GPG-KEY-krunner-py-wk`.
  `tools/release.py` publica una versión: las pruebas, el RPM en Copr
  primero, luego la etiqueta firmada, la versión en GitHub y el depósito en
  Zenodo; `tools/sign_release.py` comprueba cada firma solo con la clave
  publicada.
- `tools/test.py` corre las pruebas a la vez, cada archivo en un proceso
  propio; una prueba comprueba que la versión del runner sea la del spec.
- Las versiones se publican solo en GitHub; el repositorio de Codeberg ya
  no se mantiene al día.
- La licencia está en `LICENSE` (era `LICENCE.txt`).
- `docs/THIRD-PARTY.md` y `docs/TERCEROS_es.md` listan el software y el
  contenido libres que usa el runner, con sus autores y licencias.
- `docs/DESCRIPTION.md` cuenta cómo se hizo el runner, y
  `docs/DESCRIPCIÓN_es.md` lo describe, en español.

## 1.1 — 2026-11-21

- **Nuevo nombre, krunner-py-wk**, después de que py-wtk pasara a
  llamarse py-wk: el runner es `krunner_py_wk.py`, su servicio de D-Bus
  `io.github.nivaca.PyWkKRunner`, su complemento de KRunner `py-wk`, sus
  ajustes `~/.config/krunner-py-wk/settings.ini`, y el prefijo habitual
  es `wk` (era `wtk`); `--py-wk` indica la carpeta de py-wk.
- Encuentra py-wk en una carpeta llamada `py-wk`, `py-wtk` o `py-wkt`
  junto a la suya, y carga el paquete `pywk`.
- `install.py` quita los archivos de krunner-py-wtk y detiene ese runner;
  sus ajustes pasan una vez a la carpeta nueva.

## 1.0.1 — 2026-11-17

- Requiere Python 3.14 o posterior: con un Python más viejo, el runner y
  el diálogo de configuración se detienen con un mensaje. El README
  también lo dice.
- El zip `krunner-py-wtk-1.0.1.zip` contiene el programa completo, que se
  instala con `python3 install.py [--py-wtk FOLDER]`. Es la primera
  versión publicada.

## 1.0 — 2026-11-05

- Primera versión: py-wtk, el Wiktionary inglés, en KRunner (KDE Plasma
  6). Tras el prefijo `wtk`, una palabra da un resultado por cada
  categoría gramatical en cada lengua, con la línea del lema y las
  primeras definiciones; `@la` o `@Spanish` restringen las lenguas, y una
  palabra sin página da las páginas cuyo título empieza como ella.
- Enter abre la entrada en la ventana de py-wtk. Las acciones copian la
  entrada con todas sus definiciones, la abren en Wiktionary y abren la
  configuración.
- Wiktionary está en la red, así que el runner espera una breve pausa en
  la escritura y hace la consulta desde un hilo aparte; las páginas
  quedan en la caché en disco de py-wtk, y los últimos resultados, en
  memoria.
- Una ventana de configuración (`wtk ?`, el menú de aplicaciones o
  `python3 settings_dialog.py`) para el prefijo, las lenguas, el número
  de resultados y el número de definiciones, que se guardan en
  `~/.config/krunner-py-wtk/settings.ini`.
- `install.py` y `uninstall.py`, y pruebas que no necesitan la red.
- Esta versión no se etiquetó ni se publicó.
