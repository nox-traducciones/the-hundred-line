# Reglas técnicas

Lo que el juego necesita para que el texto no se rompa. Cada regla tiene un número para citarla, y la mayoría la controla `loc.py check` (el chequeo va entre paréntesis). Los mismos límites los revisa `thl.py check`, con la misma medida (`scripts/thlchecks.py`).

## Códigos y saltos

- **T-1** Los códigos de control quedan intactos y en el mismo orden que en el original: ni se traducen ni se mueve lo que está dentro de las llaves; solo se traduce el texto visible. Los reconoce la lista `codes` de `loc.json`. (`codigos`)
  - `{fc(color)texto}` pinta *texto* de un color y se cierra con `}`; es el más común.
  - `{chr}` y `%s` se muestran como un nombre, y `%d` como un número.
  - Los demás (`{ft1}`, `{fa0}`, `{fs72}`, `{image(...)}`, `{keyhelp(...)}`, `{sa(...)}`...) son de formato, imagen o botones: se copian tal cual.
  - Si el original ya trae los códigos desbalanceados, el aviso no cuenta.
- **T-2** Saltos de línea: en los mensajes de historia (`message/`) no se agregan, porque el motor parte el texto solo (los saltos manuales rompieron cajas, 2026-11-01). En la interfaz (`text/`) se respetan los del original. Se escriben como `\n` en los TSV. No hay saltos fijos (`fixed_break` es `null`).

## Espacio

- **T-3** La caja:
  - **Mensajes** (`message/`): la caja de diálogo admite 3 renglones de ~62 caracteres (unos 175 visibles, sin contar códigos); el inglés más largo mide 178. Con 4 renglones, la última palabra queda fuera de la caja (medido con capturas, 2026-11-03). El motor parte por palabras; una palabra que no cabe en lo que queda del renglón empieza en uno nuevo, y si es más larga que un renglón entero se corta letra por letra, cada 64 letras (captura del 2026-11-09). Un espacio de más antes de una palabra larga puede sumar un renglón. Si el español no cabe, se acorta conservando el sentido y la voz. (`caja`)
  - **Interfaz** (`text/`, con saltos en el original): el renglón más largo no pasa del ancho del renglón más largo del inglés (con un 10 % de margen). Se revisa en el juego (fase 7). (`ancho`)

## Caracteres

- **T-5** Las fuentes del menú (`commonfont.bin` y `commonfont2.bin`, dentro de `app_1.dx11.mvgl`) son japonesas: tienen á é í ó ú ñ ü ¿ ¡, pero más anchas que las demás letras. `scripts/thlfuente.py` las rehace con el ancho de las demás al instalar, en la copia de cada persona; las fuentes no se suben al repo. Las comillas son las rectas `"..."` (STYLE.md).

## Qué se traduce

- **T-6** No cuentan las líneas sin texto visible en el original (`excluded` en `scripts/hooks.py`, como `thl.py progress`). Una línea igual al inglés se guarda vacía en el TSV y el juego muestra el original (nombres, siglas, símbolos).
- **T-7** Solo se traduce el texto visible: los nombres internos (archivos, etiquetas) no se tocan.
- **T-8** Toda línea se traduce completa: ninguna queda vacía, igual al original ni con frases en inglés o japonés mezcladas. (`vacia`, `sin_traducir`, `ingles_mezclado`, `japones_mezclado`)
- **T-9** `patch_text01` pisa a `app_text01`: si un archivo está en los dos, el juego usa el de `patch`. `build.sh` pone la traducción en los dos (DECISIONS.md).
