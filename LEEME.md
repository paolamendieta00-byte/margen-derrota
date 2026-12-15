# El margen de la derrota: experimento en oTree

Mendieta, Morocho y Silva. Universidad de Cuenca.

Este proyecto programa la sesión descrita en la propuesta, sección 3.5, en el orden en que la viven los participantes.

## 1. Contenido

| Archivo | Qué es |
|---|---|
| `settings.py` | Configuraciones de sesión, pagos, idioma y sala del laboratorio |
| `margen/__init__.py` | Lógica del experimento: emparejamiento, asignación por bloques, pagos y exportación |
| `margen/*.html` | Pantallas que ven los participantes |
| `margen/piloto.csv` | Puntajes del piloto (columnas `r1` y `torneo`). **Por ahora son simulados**, hay que reemplazarlos con los datos reales del piloto |
| `margen/tests.py` | Bots que recorren la sesión completa para comprobar que todo funciona |
| `_rooms/laboratorio.txt` | Etiquetas de los 26 cubículos (`cubiculo01` a `cubiculo26`) |

## 2. Configuraciones de sesión

| Nombre | Para qué sirve |
|---|---|
| `margen_principal` | Estudio principal. Rondas de 3 minutos. El rival se sortea de `piloto.csv` |
| `margen_piloto` | Sesiones piloto. Rondas de 3 minutos. El rival se sortea entre los demás participantes de la misma sesión |
| `margen_demo` | Demostración para la presentación. Rondas de 40 segundos y piloto simulado |

Los parámetros se cambian en `settings.py`, dentro de `SESSION_CONFIG_DEFAULTS`, o en la página de creación de la sesión:

- `ventana = 2`: diferencia admitida en la ronda 1 para sortear al rival.
- `min_rivales = 5`: si un puntaje tiene menos rivales posibles, la ventana se amplía solo para ese puntaje.
- `corte_estrecha = 2`: una derrota de 1 o 2 sumas es estrecha y una de 3 o más es amplia.
- `participation_fee = 3`, `pago_pieza = 0.50`, `pago_torneo = 1.00`, `pago_creencia = 1.00`.

## 3. Secuencia de pantallas

1. **Bienvenida**: confirmación del consentimiento y sexo.
2. **Instrucciones generales**.
3. *Espera*: el investigador da la orden de empezar.
4. **Instrucciones de la ronda 1**, con pregunta de comprensión. No se avanza hasta responder bien.
5. **Ronda 1**: sumas por pieza, con temporizador.
6. **Elección inicial**: pieza o comparación del mismo puntaje con un rival del piloto. Incluye pregunta de comprensión.
7. **Lotería** de Eckel y Grossman.
8. **Instrucciones del torneo**, con pregunta de comprensión.
9. **Ronda 2**: torneo obligatorio.
10. *Espera*: el programa sortea el rival, calcula el margen, clasifica el resultado y asigna T0 o T1 por bloques.
11. **Resultado del torneo**:
    - T0: «No ganó esta ronda. Usted resolvió 8 sumas correctamente.»
    - T1: agrega «Su rival resolvió 10. Usted perdió por 2 sumas.»
12. **Elección para la ronda 3**: pieza o torneo. Es la variable dependiente.
13. **Creencia** sobre el cuartil (incentivada) y **atribución** a la habilidad y a la suerte.
14. **Ronda 3**.
15. **Cuestionario**: edad, carrera, semestre y margen recordado.
16. **Pago**: se sortea una de las cuatro decisiones y se suman la asistencia, la lotería y la creencia.

## 4. Probarlo en su computadora

Requisitos: Python 3.9 o superior.

```
pip install otree
cd margen_derrota
otree devserver
```

Abra `http://localhost:8000` y elija **Demostración (rondas de 40 segundos)**. oTree muestra un enlace para cada participante; ábralos en pestañas distintas y avance con todos, porque las pantallas de espera aguardan a que todos lleguen.

Para comprobar todo el flujo con participantes simulados:

```
otree test margen_principal 26
```

## 5. Publicarlo en internet (enlace para la profesora)

### Opción gratuita: Render

1. Cree una cuenta en GitHub (https://github.com) y un repositorio **público** llamado `margen-derrota`.
2. En el repositorio elija **Add file → Upload files** y arrastre **el contenido** de la carpeta `margen_derrota` (no el zip): `settings.py`, `requirements.txt`, `render.yaml`, `Procfile`, `LEEME.md` y las carpetas `margen`, `_rooms` y `_static`. Guarde con **Commit changes**.
3. Cree una cuenta en Render (https://render.com) entrando con GitHub.
4. En Render elija **New → Blueprint**, seleccione el repositorio `margen-derrota` y escriba una contraseña para `OTREE_ADMIN_PASSWORD`. Pulse **Deploy**. La instalación tarda unos 5 minutos.
5. El enlace queda como `https://margen-derrota.onrender.com` (Render puede añadir letras si el nombre ya existe).

Qué verá la profesora: al abrir el enlace aparece la página de demostración. Elige **Demostración (rondas de 40 segundos)** y luego **Split-screen view**, que muestra a varios participantes en la misma pestaña para recorrer la sesión completa. El panel de administración pide usuario `admin` y la contraseña definida en el paso 4.

Limitaciones del plan gratuito: el servidor se duerme tras 15 minutos sin uso y tarda cerca de un minuto en despertar, y los datos se borran cuando se duerme. Sirve para revisar y presentar el prototipo, no para sesiones reales.

### Opción de pago: oTree Hub y Heroku

Es la que recomienda oTree para sesiones reales por internet. Cuesta unos 10 dólares al mes y se puede apagar al terminar. Cree una cuenta en oTree Hub (https://www.otreehub.com), conecte una cuenta de Heroku y suba `margen_derrota.otreezip`.

### Sesiones reales en el laboratorio, gratis

Una computadora del laboratorio funciona como servidor:

```
pip install otree
cd margen_derrota
set OTREE_PRODUCTION=1
set OTREE_ADMIN_PASSWORD=unaclave
otree prodserver 8000
```

Con `ipconfig` obtenga su dirección IPv4 (por ejemplo `192.168.1.20`). Las demás computadoras abren `http://192.168.1.20:8000/room/laboratorio`.

## 6. Uso en el laboratorio

1. Antes de cada sesión, en el panel de administración, vaya a **Rooms → Laboratorio de computación → Create session**, elija `margen_principal` y el número de asistentes.
2. En cada computadora abra el enlace de la sala con su etiqueta, por ejemplo `.../room/laboratorio?participant_label=cubiculo07`. Así los datos y los pagos quedan identificados por cubículo.
3. Desde **Monitor** siga quién terminó cada pantalla. Las pantallas de espera se liberan solas cuando todos llegan. Si alguien se queda atascado, use **Advance slowest participants**.
4. La pestaña **Report** muestra la asignación por bloques, los resultados de cada cubículo y el total en efectivo a entregar.
5. Al terminar, en **Data** descargue `margen (custom export)`. Es la base lista para el análisis, con una fila por persona y la variable `volver_a_competir`.

## 7. Del piloto al estudio principal

1. Corra las dos sesiones piloto con `margen_piloto`.
2. Exporte los datos y arme `piloto.csv` con dos columnas: `r1` (variable `s1`) y `torneo` (variable `s2`).
3. Reemplace `margen/piloto.csv` y revise en **Report** cuántos puntajes tienen menos de 5 rivales.
4. Ajuste `ventana` y `corte_estrecha` según la simulación descrita en la sección 3.3 y regístrelos antes del estudio principal.

## 8. Variables principales de la exportación

| Variable | Significado |
|---|---|
| `s1`, `s2`, `s3` | Sumas correctas en la ronda 1, el torneo y la ronda 3 |
| `eleccion_inicial` | `pieza` o `comparar` (disposición inicial a competir) |
| `loteria` | Lotería elegida, de 1 (más segura) a 6 (más riesgosa) |
| `rival_torneo`, `margen` | Puntaje del rival y margen (rival menos propio) |
| `tipo` | `gana`, `empate`, `estrecha` o `amplia` |
| `bloque`, `tratamiento` | Bloque de aleatorización y condición (0 = T0, 1 = T1) |
| `volver_a_competir` | 1 si eligió torneo en la ronda 3 (variable dependiente) |
| `creencia`, `cuartil_real` | Cuartil que cree y cuartil real según el piloto |
| `atrib_habilidad`, `atrib_suerte` | Atribución del resultado, de 1 a 5 |
| `margen_recordado`, `margen_recordado_num` | Verificación de la manipulación |
| `errores_comprension` | Respuestas incorrectas en las preguntas de comprensión |
| `ventana_usada`, `n_candidatos` | Ventana efectiva y número de rivales posibles |
