# Plan

## Decisiones

- **Variante:** español neutro (*tú*/*ustedes*, sin regionalismos de ningún país), con frases enteras naturales.
- **Original:** el inglés oficial de Steam, para que los subtítulos coincidan con el doblaje inglés (desde 2026-10-27; la versión basada en el japonés se retiró el 2026-11-03).
- **Otra versión de apoyo:** el japonés, solo para género, sujeto omitido y trato (E-1). Va en `support` de `loc.json` (campo `ja`).
- **Terminología:** glosario propio ([GLOSSARY.md](GLOSSARY.md)); nombres como en el doblaje inglés.
- **Pruebas:** en el juego de Steam, con el instalador (Windows y Linux / Steam Deck).
- **Sin spoilers:** los documentos, los commits y el chat nombran días, rutas o archivos, nunca hechos de la historia.
- **Contenido del repo:** solo nuestra traducción, por ID de línea, y las herramientas; el inglés y el japonés los extrae cada uno de su juego.

## Fases

THL es anterior al kit: lo adoptó la skill `loc-adopt` (2026-11-23). Las fases de antes (por sección del juego) están en DECISIONS.md.

### Fase 0. Decisiones

- [x] Variante, original, versión de apoyo y contenido del repo.
- [x] Base de STYLE.md y GLOSSARY.md.
- [x] Repo en GitHub con las reglas comunes.

### Fase 1. Prueba técnica

- [x] Extraer los archivos del juego: `scripts/extract.sh` (inglés y japonés, en `build/`).
- [x] Adaptador: `scripts/kit_adapter.py export` (formato común) y los hooks sobre los TSV de `translation/`.
- [x] Ida y vuelta idéntica: `build.sh` y el instalador, sin diferencias; los hooks del kit leen y escriben sin cambios.
- [x] Caracteres: tildes, ñ y ¿¡ en las fuentes del menú, con el mismo ancho (`scripts/thlfuente.py`).
- [x] Límites: cajas de 3 renglones de ~62 caracteres y ancho de renglón (TECH.md, T-3), con la misma medida en `thl.py check` y `loc.py check` (`scripts/thlchecks.py`, `check()` en `scripts/hooks.py`).

### Fase 2. Inventario y costo

- [x] Volumen por sección: 140.590 líneas con texto.

### Fase 3. Glosario y fichas

- [x] Glosario: en el formato del kit (un término por fila, reglas G-), con la lista de antes del kit. Los términos que el juego no cumple, en PENDING.md.
- [ ] Fichas de personajes: la base, con lo ya decidido, está en `characters/`; falta el perfilador (`loc-profiler`), antes de corregir cada sección.
- [x] DECISIONS.md y PENDING.md al día.
- [x] STYLE.md y TECH.md con los números del kit (E-, T-).

### Fase 4. Set de oro

> 22 de 22 (oro-003)

Obligatorio: sin él, `loc.py prepare` no arma lotes.

- [x] Elegir con el usuario los casos reales (al menos uno de cada tipo; mejor dos o tres).
- [x] Aprobarlo (`loc.py golden approve`).
- [x] Probar a los agentes (`loc.py golden prepare`, traductor, revisor y corrector, `loc.py golden score`) hasta que pase.

### Fase 5. Piloto

- [x] Traducción por bloques con las skills propias de THL (antes del kit).

### Fase 6. Traducción

- [x] Interfaz
- [x] Historia
- [x] Secundarias
- [x] Lectura de calidad completa (siete pasadas, [REVISION.md](REVISION.md)).

### Fase 7. Prueba en el juego

- [x] Prueba de la 0.9.0: [#86](https://github.com/nox-traducciones/the-hundred-line/issues/86).
- [ ] Verificar que el juego arranca con el parche y que tildes, ñ y ¿¡ se ven bien.
- [ ] Jugar y completar las pruebas de TESTS.md (local), incluidos los renglones más anchos que el inglés (avisos `ancho` de la interfaz).

### Fase 8. Entrega

- [x] Instalador para Windows y Linux / Steam Deck, con respaldo y desinstalación.
- [x] `project.json` completo.
- [x] CHANGELOG.md y versiones 0.x de prueba (hasta la 0.9.0).
- [ ] Versión 1.0, después de la fase 7.
