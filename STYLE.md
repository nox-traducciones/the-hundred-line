# Guía de estilo

Reglas de traducción de este juego. Cada regla tiene un número para que los revisores la citen en sus hallazgos. Las reglas técnicas (códigos, saltos, cajas, caracteres) están en [TECH.md](TECH.md); los términos fijos, en [GLOSSARY.md](GLOSSARY.md), y cómo habla cada personaje, en su ficha de [characters/](characters).

Los números son los de la plantilla del kit. Una regla borrada deja su número libre, no se lo da a otra.

Al final de cada regla se indica de dónde sale:
- **[Encargo §N]**: el encargo de 11 secciones, cuyo resumen está en el METHOD.md del kit.
- **[THL]**: la guía de estilo de The Hundred Line de antes del kit.
- **[IVA]**: una decisión del usuario en *SMT IV: Apocalypse*, que vale para cualquier juego.
- **[DECISIONS fecha]**: una decisión de este proyecto.

Aquí no se agrega ninguna regla sin fuente.

## Base

- **E-1** La base es el **inglés oficial**: cada línea se traduce frase por frase, con el mismo sentido y un largo parecido al de la voz, para que el subtítulo coincida con el doblaje inglés. Si el inglés agrega, quita o cambia algo respecto del japonés, se sigue el inglés (la voz lo dice así). El japonés original (campo `ja` del lote; `thl.py export` lo muestra como `JP:`) solo ayuda a resolver lo que el inglés deja ambiguo: género, sujeto omitido, trato (tú/usted) y registro. [THL] [DECISIONS 2026-10-27]
- **E-2** Naturalidad antes que literalidad. Fidelidad: no se añade ni se quita información. Calidad literaria: ritmo, sin repeticiones y sin sinónimos artificiales. Base en el inglés no es calco del inglés: la frase tiene que leerse natural en español, con el mismo sentido y un largo parecido a la voz. Si el inglés tiene un giro que en español no se entiende (*play into their hands*, *every chance*, *where you're coming from*), se busca el giro equivalente; no se traduce palabra por palabra ni se reescribe tan libre que se aleje de la voz. Nada de giros calcados del inglés. [Encargo §1] [THL]
- **E-3** No se agregan palabras que el original no dice. Si el original no lo dice y el español no lo necesita, no se añade. Al corregir, se cambia lo mínimo. [THL]
- **E-4** Se lee el contexto: quién habla, a quién y qué pasó antes. Si algo es ambiguo, se señala; nunca se inventa contexto. [Encargo §7]
- **E-5** Se cambia solo con motivo: error, literalidad, artificialidad, fluidez, intención, localización, inconsistencia o género. Lo que ya está bien se deja, y no se inventan errores para justificar un cambio. [Encargo §10, §11]
- **E-6** Se traduce **frase por frase**: si se cambia una palabra, se revisa que el resto de la oración siga concordando y suene natural. [THL]

## Español neutro

- **E-10** Español neutro y natural, nunca literal: como lo diría una persona en una conversación equivalente, comprensible en toda América y sin regionalismos marcados de ningún país (tampoco chilenismos). [THL]
- **E-11** El plural es siempre *ustedes*, nunca *vosotros*:
  - Verbos en 3.ª persona del plural; pronombres *los/las*, *les* y *se* (*se lo dije*).
  - Posesivo *su*, o *de ustedes* si *su* queda ambiguo.
  - Imperativo con el subjuntivo (*descansen*, *vayan*, *esperen*). Si la frase queda ambigua con *ellos*, se reformula.
  - Cuando el destinatario es un grupo, el pronombre concuerda: *se los ruego*, *se los garantizo*, *se los dejo a ustedes*. *Se lo* queda para uno solo o cuando *se* es otra persona (*se lo conté a todos*).

  [THL]
- **E-12** Vocabulario regional que se evita, con su forma neutra según el contexto y el registro del personaje: [THL]

  | Evitar | Usar |
  |---|---|
  | vale | está bien, de acuerdo, bueno, okey (según el tono) |
  | echar de menos | extrañar |
  | menudo (*menudo punto ciego*) | qué, vaya |
  | venga (ánimo) | vamos, anda |
  | tío/tía (= amigo) | amigo, viejo (casual) u omitir; *tío* (pariente) se mantiene |
  | guay, mola | genial, increíble, me encanta |
  | coger | tomar, agarrar, atrapar |
  | pillar | atrapar, entender, sorprender |
  | ordenador | computadora |
  | móvil | teléfono |
  | pasta (dinero) | dinero |
  | majo/maja | simpático, agradable |
  | gilipollas | idiota, imbécil |
  | joder | maldición, mierda, rayos (según la intensidad del original) |
  | enfadarse | enojarse |
  | pulsar (un botón) | presionar |
  | mando (de consola) | control |
  | ratón (de la computadora) | mouse |
  | vídeo | video |
  | castellano (nombre del idioma) | español |
  | bombona | cartucho, tanque, garrafa (según el objeto) |
  | destripe (spoiler) | spoiler |
  | gafas | lentes, anteojos |
  | bañador | traje de baño |
  | nevera | refrigerador |
  | mono/mona (= bonito) | lindo, tierno |
  | fardar | presumir |
  | motero | motociclista |
  | tragaperras | tragamonedas |
  | cristal (el material) | vidrio |
  | aparcamiento, aparcar | estacionamiento, estacionar |
  | jersey | suéter |
  | auriculares | audífonos |
  | seta | hongo |
  | coche | auto |
  | cubo de basura | bote de basura |
  | pendientes (joya) | aretes |
  | marcapáginas | separador |
  | ambientador | aromatizante |
  | taquilla (armario) | casillero |
  | diana (de dardos) | tablero de dardos |
  | pista (de tenis) | cancha |
  | chaval | chico |
  | judía (legumbre) | frijol |
  | megafonía | altavoz |
- **E-13** Tampoco van regionalismos latinoamericanos marcados: *¿ya?* por «¿sí?», *fome*, *lata*, *plata* por «dinero», *tomar desayuno*, *chido*, *bacán*, *boludo*, *wey*, *pana*, *harto* por «mucho» o «muy», *po*, *cachai*, *recién*, *qué onda*, *nomás*. Con otro sentido son español general: *bandeja de plata* (el metal), *estar harto de* («cansado de»), *¿Ya?* por *Already?*. [THL; usuario 2026-11-30]

## Localización y voz

- **E-20** Modismos, juegos de palabras, humor, sarcasmo, referencias culturales e insultos llevan un equivalente natural; no se conserva lo literal por fidelidad a las palabras. *idiot*, *moron*, *dullard* → *idiota*, *imbécil*; *tonto* solo para un *silly* o *dumb* suave, como adjetivo. [Encargo §2] [THL]
- **E-21** Cada personaje habla como en el original: formalidad, vocabulario, humor, trato y peculiaridades (tuteo o *usted*, jerga, tics, cortes, registro, grosería, cómo habla de sí mismo). No todos hablan igual; tiene que sonar espontáneo, no a texto traducido ni demasiado formal. Una frase que se entiende pero suena a otro personaje está mal: se corrige igual. Lo de cada uno está en su ficha ([characters/](characters)), y se comprueba también con las líneas vecinas. [Encargo §3] [THL]
- **E-22** Los tics van según el inglés: cortes, tartamudeos (*N-No*), jerga, muletillas y groserías. Las groserías no se suavizan ni se intensifican: igualan la intensidad del original. Las risas fijas de cada personaje están en su ficha. [THL]
- **E-23** Frases delicadas (juegos de palabras, muletillas, referencias, acertijos y minijuegos de palabras): se traducen desde el inglés, igual que el resto, para que el subtítulo no desentone con el doblaje inglés; el japonés queda como apoyo. Llevan una solución provisional y se anotan en [PENDING.md](PENDING.md). No se agregan datos que el inglés no tiene, y los nombres siguen el glosario. [THL] [DECISIONS 2026-10-27]

## Trato

- **E-30** *Tú* por defecto entre estudiantes; *usted* solo si la ficha del personaje lo dice (en general, si habla formalmente en japonés). El trato depende de **con quién habla**: si trata de usted a alguien es porque le tiene más respeto. Se mantiene igual entre dos personajes durante todo el juego. El plural es siempre *ustedes* (E-11). [THL] [decisión del usuario, 2026-11-03]
- **E-31** Los honoríficos japoneses (*-san*, *-sama*, *-kun*, *-chan*, *-sensei*, *-senpai*, *-dono*) no se conservan, aunque los traiga el original o la versión en inglés: se localizan según la tabla de honoríficos de [GLOSSARY.md](GLOSSARY.md) (G-21), siguiendo lo que el inglés hace con ellos. Apoyarse en el japonés no es japonizar la traducción. [THL] (`loc.py check`: `honorifico`)

## Género

- **E-40** Género y concordancia, con prioridad máxima:
  - Se revisan artículos, adjetivos, pronombres y participios.
  - El género no se deduce por el nombre ni se asume masculino: sale de la ficha de cada personaje.
  - Si hay duda, la línea queda pendiente.

  [Encargo §4] [THL]
- **E-41** Si una misma línea la dicen personajes de distinto género, no puede marcar el género de quien habla: *¡Qué cansancio!*, no *Estoy cansado*. [IVA]
- **E-42** Los nombres que el juego inserta (`{chr}`, `%s`: personaje, objeto, cantidad) van sin artículo ni participios con género, con fórmulas como *Obtuviste: X.* [IVA]

## Gramática y formato

- **E-50** Gramática, ortografía, puntuación, mayúsculas, tiempos y preposiciones según las convenciones actuales; se evitan las construcciones posibles pero poco naturales. [Encargo §5]
- **E-51** *y* → *e* ante el sonido /i/ (*e Ima*, *e Hiruko*, *e hijo*); *o* → *u* ante /o/ (*u otro*), también al inicio de la oración. [THL]
- **E-52** Signos de apertura obligatorios: `¿` y `¡`. Si la línea continúa una frase de la anterior (empieza en minúscula), el signo de apertura va en la anterior. [THL]
- **E-53** `?!` del inglés → `¡¿...?!`. Varios signos de cierre llevan la misma cantidad de apertura: `¡¡FUERA!!`. [THL]
- **E-54** Puntos suspensivos: tres puntos `...` (como el original), sin espacio antes. Sin espacios dobles ni espacio antes de un signo. [THL]
- **E-55** Tartamudeo: `P-Por favor`, con la mayúscula repetida si la palabra la lleva. La letra que se repite es la inicial de la palabra en español que sigue, nunca la del inglés: *Y-You mean...?* → *¿Q-Quieres decir...?*, no *¿Y-Quieres...?*. [THL, #78; usuario 2026-11-30]
- **E-56** Gritos en MAYÚSCULAS, como el inglés. [THL]
- **E-57** Porcentajes: el número va pegado al signo, sin espacio (*50%*, no *50 %*). [THL]
- **E-58** Comillas: siempre rectas `"..."` (no `«»` ni `“”`; TECH.md, T-5). Donde el inglés o el japonés (「」, 『』) las usan para una cita; las que agrega solo uno de los dos, solo si aclaran que alguien cita o dice algo. El punto final va **fuera** de las comillas (`"...lo que yo diga".`); `?`, `!` y `...` van dentro si son de lo citado. [THL]
- **E-59** Mayúsculas: los lugares y las salas (*la sala de guerra*, *la cafetería*, *el patio de la escuela*, *el estacionamiento*, *el garaje*) y los términos comunes del juego (*llamas eternas*, *muro de fuego*, *muerte del mundo*, *caza de invasores*, *caja de bendiciones*) van en minúscula a media frase; mayúscula solo al inicio de oración o en etiquetas de menú y mapa. Nombres propios (Última Academia de Defensa, Complejo Residencial de Tokio, Unidad de Defensa Especial, Satélite Artificial, Dios, Día N) se quedan con mayúscula. [decisión del usuario, 2026-11-04]
- **E-62** Separador decimal: punto, como el inglés («daño x2.5», «1.7 billones» por *1.7 trillion*). [IVA]
- **E-63** Medidas en sistema métrico (*168 cm*, sin unidades imperiales, como el japonés); si el inglés da una medida aproximada, se aproxima igual («three feet» → «unos 90 centímetros»). [IVA] [THL]

## Método

- **E-60** Se revisa en siete pasadas: fidelidad, naturalidad, localización, gramática, género (aparte, al final), consistencia y lectura final (METHOD.md del kit; antes del kit, [REVISION.md](REVISION.md) y `.claude/skills/traducir-bloque/METODO-REVISION.md`). [Encargo §9] [THL]
- **E-61** El glosario manda: nombres, habilidades y términos no se cambian por gusto, y lo que debe quedar sin traducir no se traduce. Una inconsistencia se señala, no se corrige por cuenta propia. [Encargo §6]
