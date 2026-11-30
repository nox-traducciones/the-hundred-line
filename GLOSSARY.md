# Glosario

Términos fijos de la traducción, hecha desde el inglés oficial para que el subtítulo diga lo mismo que la voz que se escucha. La guía de estilo está en [STYLE.md](STYLE.md), y cómo habla y cómo se llama a cada personaje, en [characters/](characters).

## Reglas

- **G-2** Lo propio de este juego se decide aquí. Hasta que esté decidido, el término va a [PENDING.md](PENDING.md) con una propuesta. [IVA]
- **G-3** Un término de esta tabla se usa igual en todo el juego. `loc.py check` avisa cuando el original lo tiene y la traducción no (`glosario`). [Encargo §6]

G-1 (la traducción oficial de la serie) no se usa: The Hundred Line no tiene una traducción oficial al español.

## Nombres

Criterios de los nombres propios, términos, lugares, habilidades y objetos. [THL]

- **G-10** Si el nombre ya está en inglés en el juego (FB, QB, Leo Jr., Parallel Leap, Leap Suit), se deja como está. **Excepción: las habilidades con nombre en inglés se traducen al español**, para que no quede una palabra suelta en inglés en los menús (decidido 2026-10-27): ガトリングマックス *Gatling máxima*, デスドライブ *Pulsión de muerte*, ブラッドハンティング *Cacería de sangre*, シオンボム *Bomba Shion*. Lista completa en G-34.
- **G-11** Si el inglés inventó o cambió un nombre, se usa el del inglés:
  - Si es una marca o una palabra inventada, va en inglés tal cual: 蘇生マシーン → *Revive-O-Matic* (no *máquina de resurrección*); 我駆力刀 → *Infuser*; 〜の化神 → *Paragon*.
  - Si está hecho con palabras comunes, se traduce el nombre del inglés: 第二防衛学園 → *Penúltima Academia de Defensa* (*Second-to-Last*, no *Segunda*); 断罪 → *Juez* (*Judge*, no *Condena*).
  - Vale para lugares, objetos, trampas, habilidades, estados de combate, títulos y apodos. Ejemplos: *Luces mortales* (*Deadlights*, la habilidad que el japonés llama Death Drive), *A la caza* (*On the Hunt*).
  - Las categorías y los rótulos de la interfaz siguen al juego: *[Fármaco]*, *[Dispositivo defensivo]*, *Registro*, *Historial*.
- **G-12** Si el japonés es un nombre en romaji o japonés que el inglés conservó (*Shigure no Mai*, *Shin Senpuu Yaiba*), se deja en romaji.
- **G-13** Si el japonés es descriptivo, se traduce, siempre con una sola forma.
- **G-14** Lo que el juego escribe con letras latinas como término se deja así, con sus mayúsculas: *HUNDRED LINE*, *SAFETY*, *EXTREME & DESPAIR*, *Nice DEATH*, *HP*, *AP*, *BP*, *VOLTAGE*, *WAVE*, *ARMOR*, *ATK*, *MOVE*, *TL*, *PL*, *Lv*, *MAX*, *SIREI*, *NIGOU*, *QB*, *VS*.
  Las palabras japonesas comunes de origen inglés (プレゼント, リーダー, マシーン) y las siglas comunes (AI, DNA) se traducen como siempre.
  Las instrucciones y rótulos descriptivos que el japonés escribe en inglés por estilo (*Press Any Button*, *NO DATA*, *Auto Save*, *RANK*, *DAY*, *WIN/LOSE*) se traducen: son texto que hay que entender, no nombres.
  **Lo japonés que el inglés conservó se conserva igual**: romaji y palabras japonesas que el inglés dejó sin traducir (*Shigure no Mai*, *Shin Senpuu Yaiba*, *Sanshokupan*, *Jumonji*).
- **G-15** Los juegos de palabras se adaptan para que funcionen en español (STYLE E-20 y E-23).
- **G-16** Los nombres de los personajes van **como el inglés los escribe y los dice**: *Takumi*, *Hiruko*, *Takemaru*, *Darumi*, *Eito*, *Tsubasa*, *Gaku*, *Ima*, *Kako*, *Shouma*, *Nozomi*, *Kurara*, *Kyoshika*, *Yugamu*, *Moko*, *Kamyuhn*... Si el inglés usa el nombre de pila donde el japonés usa el apellido, va el nombre de pila (*Takumi*, no *Sumino*). Si inglés y japonés usan ambos el apellido, se deja el apellido.
- **G-17** Nombres completos en orden occidental, como el inglés: Takumi Sumino, Takemaru Yakushiji, Hiruko Shizuhara, Darumi Amemiya, Eito Aotsuki, Tsubasa Kawana, Gaku Maruko, Ima Tsukumo, Kako Tsukumo, Shouma Ginzaki, Nozomi Kirifuji, Kurara Oosuzuki, Kyoshika Magadori, Yugamu Omokage, Moko Mojiro, Eva, Shion, SIREI, NIGOU, Karua Kashimiya.
- **G-18** Etiquetas de quien habla y listas de la interfaz: como el juego en inglés. Las que el japonés escribe con apellido (澄野Ⅱ, 雫原？, 厄師寺＆銀崎) van como el inglés, con nombre de pila: *Takumi II*, *¿Hiruko?*, *Takemaru y Shouma*.
- **G-19** Invasores y lugares inventados se mantienen como el inglés: Futurum, V'ehxness, Dahl'xia, Kamyuhn, G'ie, Nyewgank, etc. Excepción: Retsnom pasa a *Ourtsnom* (juego de palabras, ver la tabla). Los apóstrofos se escriben como en el juego (*V'ehxness*, *Dahl'xia*, *G'ie*); pendiente confirmar en el juego que se ven bien.
- **G-20** **Nombre o apellido, como el inglés** (G-16): nombre de pila casi siempre (*Takumi*, también en la narración); apellido solo donde el inglés y el japonés lo usan. En la interfaz, igual que el juego: nombre completo en las etiquetas y listas (*Habitación de Takemaru Yakushiji*, la lista de sospechosos) y apellido en los objetivos y las decisiones, que hablan desde Takumi (*Hablar con Yakushiji*, *Buscar a Shizuhara*).
- **G-21** **Los honoríficos se localizan, nunca se transcriben** (STYLE E-31). Nada de -san, -kun, -chan, -sama, -sensei, -senpai ni -dono:

  | Honorífico | Quién lo usa | Español |
  |---|---|---|
  | さん, くん / 君 / クン, ちゃん | casi todos | se quitan: solo el nombre; el tono lo da cómo habla cada uno |
  | 先輩 | Ima, con todos | *Sr. / Srta.* + apellido (*Sr. Sumino*): su cortesía exagerada |
  | 殿 | Kyoshika, con todos | *Sir* / *Lady* + nombre de pila (*Sir Takumi*, *Lady Kako*), como el doblaje inglés, aunque el japonés use el apellido (澄野殿); decisión del usuario, 2026-11-03: no *don/doña* |
  | 先生 | a SIREI y NIGOU como docentes | *profesor* (*el profesor NIGOU*) |
  | 閣下 | a SIREI | *Su Excelencia* (*Su Excelencia SIREI*) |
  | 様 | los soldados a V'ehxness | *mi señora* (*mi señora V'ehxness*) |
  | サマ (en katakana) | Darumi a Hiruko y a Tsubasa | *Ama* (*la Ama Hiruko*; al llamarla, sin artículo: *Ama Hiruko*), como el inglés (*Mistress*) |
- **G-22** **Apodos:** como el inglés, traducidos y escritos como apodos, con el epíteto en mayúscula (*señor Salvador Viajero en el Tiempo*, *señor Cara de Pez*, *señorita Actitud de Monstruo*). Si el japonés no tiene tratamiento, solo el apodo (*¡Por fin te encontré, Espectro!*).
- **G-23** **Las habilidades se traducen al español** (decisión del 2026-10-27): el nombre del inglés, traducido (*Side Slash* → *Tajo lateral*, *Hellfire* → *Fuego infernal*). Una misma habilidad se escribe igual en todos los menús, tutoriales y diálogos.
- **G-24** Rótulos de la interfaz (menús, opciones, categorías): como el juego en inglés, traducidos al español.
- **G-25** **Siglas y abreviaturas**, como el japonés: **HP**, **AP**, **BP**, **VOLTAGE**, **WAVE**, **VR**, **Lv** (con o sin punto, como el japonés: *Lv2* en habilidades, *Lv.1* en batallas), **MAX**, **TL**, **PL**, **QB**.
  Las etiquetas del combate que el japonés escribe en inglés quedan en inglés: **ARMOR**, **ATK**, **MOVE**, **END**. *WIN/LOSE* se traducen (*VICTORIA* / *DERROTA*; el encabezado partido 勝 / 利条件 → *V* / *ictoria*).
  Si el japonés escribe en inglés un rótulo de la interfaz y el inglés oficial lo dejó igual, queda igual: **ON** / **OFF**, *Normal Enemy*, *Boss Enemy*, *Architecture*, *Barrier Device*, *Person*, *Vehicle*. Solo se traducen las instrucciones y rótulos de la lista de G-14.
  Si el japonés usa la palabra común en katakana dentro de una frase (アーマー), se traduce (*armadura*).
  Sin sigla: *Unidad de Defensa Especial* y *Complejo Residencial de Tokio* (el japonés no las abrevia).
  Siglas comunes, en español: **ADN**, **IA**, **OVNI**.
- **G-26** **Líneas temporales:** el japonés usa la sigla **TL** con un nombre: se escribe igual (*la TL de la Caza*). Nombres con mayúscula y siempre la misma forma (tabla «Líneas temporales»).

## Criterios por tipo de texto

[THL]

- **G-30** **Nombres de rutas** (lista de rutas y galería de finales; *X Route*): *Ruta* + nombre, en minúscula salvo los nombres propios, igual en las dos listas: *Ruta de la rebelión*, *Ruta de la madurez*, *Ruta de la Caja de la Dicha*, *Ruta SF*.
- **G-31** **Títulos de la galería de finales** (*001: X Route: Y*): *001 Ruta X: Y*, con la ruta igual que en la lista de rutas y el título traducido del japonés (los juegos de palabras, rehechos en español).
- **G-32** **Decisiones** (分岐選択 / 選択; *Decide: X* / *Yes, No*): la pregunta como el inglés. Las opciones, acciones concretas, no *Sí / No*: si el inglés solo dice *Yes / No*, se toma la acción del japonés con el objeto de la pregunta (*¿Matar a Eito?* / *Matarlo* / *No matarlo*; *¿Luchar contra los monstruos extraños?* / *¡Luchar!* / *No hacer nada*). Opciones con el mismo japonés y otro objeto: pronombre según a quién se refiere (*Matarlo / Matarla*); 断る: *Negarse* (algo que se ofrece) / *Rechazarla* (una confesión); motivo en `review/ignore.csv`.
- **G-33** **Diagrama de la selección de capítulo** (・自由行動 / ・バトル / ・探索 / ・END：N / 分岐選択：Q; *Free Time / Battle / Exploration / Ending N / Decide: X*): *・Tiempo libre*, *・Combate*, *・Exploración*, *・Final N*, *・Decisión: ¿pregunta?* con la pregunta exacta de la decisión; cada opción, *¿pregunta?* y la opción en el renglón siguiente. El diagrama repite exactamente el texto del juego: *Decisión: pregunta* y, en cada opción, *pregunta / opción*. 正解 / 不正解 (diagrama de los juicios; el inglés pone el nombre del culpable): *Respuesta correcta* / *Respuesta incorrecta*: como el japonés, el diagrama no revela al culpable.
- **G-34** **Habilidades cuyo nombre japonés es katakana inglés** (*Gatling Max, Impact Stab, Side Slash, Death Drive...*): se traducen, con el nivel como el japonés (*Estocada de impacto Lv2*, *MAX*): Acelerar, Desacelerar, Cuchilla de aire, Buster vengador, Armadura de contraataque, Disparo loco, Francotirador de energía, Gatling máxima, Lluvia curativa, Fuego infernal, Estocada de impacto, Impulso asesino, Desastre necro, Puñetazo Omega, Apocalipsis Oosuzuki, Pesadilla Oosuzuki, Toque venenoso, Lluvia espiritual, Tajo lateral, Último grito, Pulsión de muerte, Cacería de sangre, Bomba Shion; el estado プッシュ, *Empuje*. *Shigure no Mai* y *Shin Senpuu Yaiba* siguen en romaji (G-12).
- **G-35** **Nombres de habilidades en kanji** (el inglés los reinventó: *Judge / Jury / Executioner*...): el nombre del inglés, traducido: 断罪 / 審判 / 処罰 *Juez / Jurado / Verdugo*, 紅の連刃 *Asalto carmesí*, 蒼焔の終撃 *Bombardeo azur*, 鉄心 *Acorazado*; los gritos de Yakushiji y Amemiya como el inglés (*¡Fuera de mi camino!*, *¡Homicidio!*); 鬱： *Bajón:*. Habilidades de Amemiya y Shizuhara (*Cranial Fracture, Homicide!, Low: Kill Me Now...*): *Fractura craneal*, *¡Homicidio!*, *Bajón: Mátame ya...*, *Castigo justo* (G-11). Técnicas de Kyoshika: en romaji las que el inglés dejó así; las demás, el nombre del inglés traducido (*Corte Jumonji*, *Ira de Susanoo*), sin los prefijos 壱ノ型〜終ノ型.
- **G-36** **Habilidades de especialista** (特異科目, *Specialist Skill*; 特異〜, *Special X*): *habilidad de especialista*; *X especial*, con juegos de palabras de materias escolares: 特異復習 *Repaso especial* / 特異復讐 *Revancha especial* (en japonés suenan igual), 特異休み *Ausencia especial*, 特異プロレス *Lucha libre especial*, 特異体育 *Gimnasia especial*, 特異非行 / 特異道徳 *Mala / Buena conducta especial*, 特異バイブス *Vibra especial*, 特異引きこもり *Encierro especial*, 特異保健 *Salud especial*, 特異工作 *Taller especial*, 特異武士道 *Bushido especial*.
- **G-37** **Descripciones de habilidades y objetos:** formato del japonés, sin punto final: una frase y luego las etiquetas por renglón (*Usuario: Aturdimiento*, *Objetivo: Ataque -1, Sangrado*, *Aliados: +3 HP, cura de fatiga y de estados alterados*, *Perforación de armadura*, *Antiaéreo +2*). Categoría entre corchetes: *[Fármaco]*, *[Dispositivo defensivo]*.
- **G-38** **Descripciones de menús y opciones** (〜します / 〜できます): en 3.ª persona: *Abre el mapa completo.*, *Ajusta el brillo.*, *Activa o desactiva los subtítulos.*
- **G-39** **Tablero de exploración** (すごろく; el inglés, *You find...*, en segunda persona): como el japonés: Takumi narra en primera persona (*Encontré una colmena*) y nombra a los demás por el apellido, también en las fichas (*Yakushiji*; *Ima* y *Kako* por el nombre); las opciones en infinitivo y en un renglón (*Estirar la mano.*); los avisos como en la interfaz (*Obtuviste: X.*, *Perdiste: X.*, *[chr] sufrió heridas. HP -10*); puntos de control con el lugar del mapa y la zona entre paréntesis (*Costa (sur)*, *Túneles (oeste)*); pasivas *BP & Plantas UP* (UP como el japonés).
- **G-40** **Objetivos de la guía** (〜しよう; *Go to X / Talk to X*): en infinitivo, con el lugar como en el mapa: *Ir a la cafetería (P1)*, *Hablar en el pasillo P1*, *Ir a ver la Sala de Guerra (P3)*. Con baños y habitaciones, como el mapa: *Ir al baño de hombres P1 (norte)*, *Hablar en la habitación de Yakushiji (azotea)*, *Ir a mi habitación (azotea)*.
- **G-41** **Pisos y lugares del mapa** (１階・廊下, １階・北側男子トイレ, 屋上; *1F Hallway*): *Pasillo P1*, *Pasillo P1 (este)*, *Baño de hombres P1 (norte)*, *Azotea*; en la otra escuela, *Penúltima Academia - X*.
- **G-42** **Condiciones de victoria y derrota:** victoria en imperativo (*Derrota a...*, *Alcanza a... con la trampa de veneno*); derrota con *Muere X*, *Aniquilan a todos los aliados*, *Destruyen el generador de barrera*.
- **G-43** **Mejoras de la tienda** (X 取得 / 【X】が使用可能になる / 使用回数; *Learn X / Unlock X / Max Uses*): *Obtener X* / *X disponible* / *Usos*.
- **G-44** **Perfiles** (*168 cm (5' 6") / April 16*): *168 cm*, *16 de abril* (sin unidades imperiales, como el japonés; STYLE E-63).
- **G-45** **Nombres de canciones** (galería de música): en inglés, tal cual: son títulos de obras (*Hundred Days*, *Hundred Line*).
- **G-46** **Cursos:** 高校 = *preparatoria* (*último año de preparatoria*, 高校３年), 中学 = *secundaria* (*tercero de secundaria*).

## Cómo se arma

1. El terminólogo revisa los candidatos (los términos de sistema del juego) y propone las filas: *por decidir* si hace falta una decisión.
2. Las filas decididas entran a la tabla. Las *por decidir* van a [PENDING.md](PENDING.md) para que las decida el usuario (G-2).

## Términos

Por sección. *Decidido* por el usuario (G-2); las de antes del kit, sin fecha. La primera columna es el original en inglés, tal como lo escribe el juego; `loc.py` lee toda tabla cuya cabecera empiece por `| Inglés |`. La nota trae el japonés (JP) y el uso. Las filas sin término en inglés no las lee `loc.py`.

### Lugares e instituciones

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Last Defense Academy | Última Academia de Defensa | Decidido (G-2) | JP 最終防衛学園. Nota 1. |
| Second-to-Last Defense Academy | Penúltima Academia de Defensa | Decidido (G-2, G-11) | JP 第二防衛学園. Hace par con la *Última*, como en inglés; en el mapa, *Penúltima Academia*. Nota 1. |
| Special Defense Unit | Unidad de Defensa Especial | Decidido (G-2) | JP 特防隊. Sin sigla (*SDU*): el japonés no usa ninguna (G-25). |
| Tokyo Residential Complex | Complejo Residencial de Tokio | Decidido (G-2) | JP 東京団地. Sin sigla (*TRC*). |
|  | Oficina del Complejo Residencial de Tokio | Decidido (G-2) | JP 東京団地事務局; el inglés dice *(administrative announcement)*: *Les habla la Oficina del Complejo Residencial de Tokio*. |
| Artificial Satellite | Satélite Artificial | Decidido (G-2) | JP 人工天体. |
| War Room | sala de guerra | Decidido (G-2) | JP 作戦室. |
| Defense Room | sala de defensa | Decidido (G-2) | JP 防衛室. |
| Courtyard | patio | Decidido (G-2) | JP 中庭. Nota 2. |
| Schoolyard | patio de la escuela | Decidido (G-2) | JP 校庭. Nota 2. |
| Morgue | morgue | Decidido (G-2) | JP 安置室 / 死体安置室. Femenino: *la morgue*. |
| Anti-Sponsor Alliance | Alianza Antipatrocinador | Decidido (G-2) | JP ＶＳ主催者同盟. |
| sponsor | patrocinador | Decidido (G-2) | JP 主催者 (del juego de matanza). |
| Bio Lab | laboratorio biológico | Decidido (G-2) | JP 生物薬品室. |
| Metal Shop | taller metalúrgico | Decidido (G-2) | JP 工作技術室. |
| Rec Room | sala de recreo | Decidido (G-2) | JP 娯楽室. |
| Library | biblioteca | Decidido (G-2) | JP 図書室. |
| Entrance Hall | vestíbulo | Decidido (G-2) | JP 玄関ホール. |
| Training Room | sala de entrenamiento | Decidido (G-2) | JP 訓練室. |
| VR Training Room | sala de entrenamiento VR | Decidido (G-2) | JP VR訓練室. |
| Garage | garaje | Decidido (G-2) | JP ガレージ. |
|  | Portón de la escuela | Decidido (G-2) | JP 校門; el inglés no lo traduce. |
| Kamukura General Hospital | Hospital General Kamukura | Decidido (G-2, G-12, G-13) | JP 神座総合病院. Nombre en romaji, lo descriptivo traducido. |
| Leisure Lounge | sala de descanso | Decidido (G-2) | JP リラックスルーム. Como el mapa; nunca *sala de relajación*. |

### Objetos y sistemas

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Revive-O-Matic | Revive-O-Matic | Decidido (G-2, G-11) | JP 蘇生マシーン. *el Revive-O-Matic*. Nota 3. |
| Gift-O-Matic | Gift-O-Matic | Decidido (G-2, G-11) | JP プレゼントマシーン. *el Gift-O-Matic*. Nota 3. |
| Ration-O-Matic | Ration-O-Matic | Decidido (G-2, G-11) | JP 調理マシーン / 自動調理マシーン. *el Ration-O-Matic*. Nota 3. |
| Candy-O-Matic | Candy-O-Matic | Decidido (G-2, G-11) | JP キャンディマシーン. *el Candy-O-Matic*. Nota 3. |
| Holy Jumonji Sword | Espada Sagrada Jumonji | Decidido (G-2) | JP 聖十文字刀. |
| Fireboy | Fireboy | Decidido (G-2, G-10) | JP ファイヤーボーイ. |
| FB | FB | Decidido (G-2, G-10) | JP ＦＢ. |
| Parallel Leap Machine | dispositivo PL | Decidido (G-2) | JP ＰＬ装置 (*PLM*). |
| Parallel Leap | Parallel Leap | Decidido (G-2, G-10) | JP パラレリープ (escrito completo). En inglés como el japonés (*dispositivo de Parallel Leap*). En la forma corta, *PL*; ＰＬする (*leap*), *hacer un PL*. |
| Leap Suit | Leap Suit | Decidido (G-2, G-10) | JP リープスーツ (el inglés, *leap suit*). En inglés como el japonés. |
| Blood Space | Blood Space | Decidido (G-2, G-10) | JP ブラッドスペース. ＢＳ波 (ブラッドスペースウェーブ; el inglés, *waves*): *ondas BS* (*Blood Space Wave*). |
| Undying Flames | llamas eternas | Decidido (G-2) | JP 消えない炎. |
| Wall of Fire | muro de fuego | Decidido (G-2) | JP 炎の壁. |
| Boxes of Blessings | Caja de la Dicha | Decidido (G-2) | JP サイワイの箱. Conserva el par *saiwai/wazawai*. |
| Box of Calamity | Caja de la Desdicha | Decidido (G-2) | JP ワザワイの箱. |
| QB Liquid | QB Liquid | Decidido (G-2, G-10) | JP ＱＢリキッド. En inglés como el japonés. |
| Infuser | Infuser | Decidido (G-2, G-11) | JP 我駆力刀. En inglés: *el Infuser*. |
| hemoanima | hemoánima | Decidido (G-2) | JP 我駆力. En femenino como *ánima*: *la hemoánima*. |
| cryptoglobin | criptoglobina | Decidido (G-2) | JP 異血. |
| Invaders | invasores | Decidido (G-2) | JP 侵校生. |
| Invader Hunt | Caza de Invasores | Decidido (G-2) | JP 侵校生ハント. |
| Futurans | futuranos | Decidido (G-2) | JP フトゥールム人. |
| World Death | Muerte del Mundo | Decidido (G-2) | JP 世界死. |
| Artificial Class Armor | armadura de clase artificial | Decidido (G-2) | JP 人工学生鎧. Como en la interfaz. |
| artificial substitutes | arma de clase artificial | Decidido (G-2) | JP 人工学生兵器. Como en la interfaz. |
| Surface-to-Air Artillery | cañón antiaéreo | Decidido (G-2) | JP 地対空防衛砲. Como en la interfaz. |
| mutual bloodlust | sed de sangre mutua | Decidido (G-2) | JP 相思相殺 (Yugamu, juego con 相思相愛). Como el inglés; donde el inglés lo explica con otra frase, se sigue esa frase. |
| Retsnom | Ourtsnom | Decidido (G-2, G-19) | JP ノモケバ (バケモノ al revés). *monster* al revés → *monstruo* al revés, para que funcione el juego de palabras. |
| Day 100 | Día 100 | Decidido (G-2) | JP 100日目. |
| Nose Glasses | Lentes con nariz | Decidido (G-2) | JP 鼻メガネ (regalo). El acertijo de letras de su ruta forma *LENTES CON NARIZ*, con las letras alternadas entre las dos notas como el inglés. |
| blessings stand alone | La dicha va sola | Decidido (G-2) | JP 『サイワイは孤独なり』 (pista del libro antiguo). Entre comillas simples: *'La dicha va sola'*; la historia usa la misma frase. |
| secret weapon | arma secreta | Decidido (G-2) | JP 最終兵器 (Shion): *El arma secreta, Shion*, *el arma secreta ???*. |
| Shion Bomb | Bomba Shion | Decidido (G-2, G-10) | JP シオンボム. La habilidad y el arma: *la Bomba Shion*. |
| Strategic Materials | materiales estratégicos | Decidido (G-2) | JP 戦略物資 = 防壁装置 + 薬品 (*Traps + Enhancements*): *dispositivos defensivos + fármacos*. |
| Poison Trap | trampa de veneno | Decidido (G-2) | JP 毒兵器. |
| Barrier Generator | generador de barrera | Decidido (G-2) | JP バリア装置. |
| Time Reversal | retroceso temporal | Decidido (G-2) | JP 時戻し. |
| killing game | juego de matanza | Decidido (G-2) | JP コロシアイ, como el inglés. デスゲーム: *juego mortal*. |
| entrance exam | examen de ingreso | Decidido (G-2) | JP 転入試験. |
| divine blood | sangre divina | Decidido (G-2) | JP 神の血. Así le dicen en el planeta; 異血 sigue siendo *criptoglobina*. |
| Exodus Project | Proyecto Éxodo | Decidido (G-2, G-11) | JP 人類移住計画. |
| Anti-Exodus Faction | Facción Anti-Éxodo | Decidido (G-2) | JP 人類移住計画反対派. Como en la historia. |
| commanding officer | oficial al mando | Decidido (G-2) | JP 司令官 (Ima en el cuerpo de SIREI). Como el inglés; distinto de *comandante* (部隊長). |
| Pukette | Vomitana | Decidido (G-2) | JP ゲロ奈 (apodo de Kawana; vómito + Kawana). ゲロゲロゲロ奈: *Vomi-vomi-vomitana*. |
| Gantz | Gantz | Decidido (G-2) | JP ガンシ / ガンツ (Darumi confunde シ y ツ). Como el inglés: en el Día 1 no hay chiste (*trajes ajustados y armas de energía comprimida*); en la ruta s00, *Gants* y *¡Es con zeta! ¡Gantz!*. |
| Little Black Riding Hood | Caperucita Negra | Decidido (G-2, G-11) | JP 黒頭巾 (apodo de un invasor; también *Hoodie*). Apodo, como el inglés. |
| Paragon of Nature | Paragon de la Naturaleza | Decidido (G-2, G-11) | JP 自然の化神 (Eva). |
| sound truck | camión de propaganda | Decidido (G-2) | JP 街宣車 (ruta s15). |
| Livor Mortis Code | código de livor mortis | Decidido (G-2) | JP 死斑番号 (ruta s15). |
| complete death | muerte total | Decidido (G-2) | JP 完死 (ruta s15). |
| rescue request transmitter | transmisor de petición de rescate | Decidido (G-2) | JP 救援要請発信装置 (ruta s15). |
| rescue ship | nave de rescate | Decidido (G-2) | JP 救護艇 (ruta s15). |
| Gammaphiel | Gammaphiel | Decidido (G-2, G-11) | JP ガンマフィール (ruta s15). Anestésico; como el inglés. |
| collapse disease | enfermedad del desmayo | Decidido (G-2) | JP 昏倒病 (ruta s15). Nombre formal: *síndrome psicógeno de desmayo súbito*. |
| Baby Jar | Baby Jar | Decidido (G-2, G-11) | JP 赤子ジャー (ruta s15). Como el inglés. |
| Kako G | Kako G | Decidido (G-2) | JP 過子Ｇ (ruta s15). |
| G'ie | G'ie | Decidido (G-2, G-19) | JP ギィ (ruta s15). |
| Dolmenic Cognitive Reconstruction Therapy | Terapia de Reconstrucción Cognitiva Dolménica | Decidido (G-2) | JP ドルメン式断層認知再構築療法. Las formas cortas, como el inglés de cada línea. |
| Second Coming | Segunda Venida | Decidido (G-2) | JP 神の再臨. *la Segunda Venida*. |
| Maiden | Doncella | Decidido (G-2) | JP 巫女 (Kamyuhn), donde el inglés dice *Maiden*. |
| priestess | sacerdotisa | Decidido (G-2) | JP 巫女 (Kamyuhn), donde el inglés dice *priestess*. |
| Futsalians | futsalianos | Decidido (G-2) | JP フットサル (Yakushiji confunde フットサル / フトゥールム). |
| Seacukey Bananash | Pepimar Bananash | Decidido (G-2) | JP ナーマコリアンバナナッシュ (Ima). |
| Wicked Illusory Skypiercer Fang | Colmillo Ilusorio Malvado Perforacielos | Decidido (G-2) | JP 天突き穿つ幻想の邪牙. |
| Hemoanima Training Harness | Arnés de Entrenamiento de Hemoánima | Decidido (G-2) | JP 我駆力養成ギプス. |
| Mojiro's Pit | Foso de Mojiro | Decidido (G-2) | JP 虎の穴 (Mojiro). |
| Heart-Pounding Special Defense Unit Secret Training Camp | Campamento Secreto de Entrenamiento Palpitante de la Unidad de Defensa Especial | Decidido (G-2) | JP ドキッ★我駆力まみれの特防隊ヒミツ夏合宿. |
| Apocalyptic Maiden of Destruction | Doncella Apocalíptica de la Destrucción | Decidido (G-2) | Apodo de lucha de Mojiro. |
| Bogus Rocket | Cohete falso | Decidido (G-2, G-11) | JP 謎のロケット (enemigo). Nombre que cambió el inglés. |
| Moko Monster | Moko Monstruo | Decidido (G-2, G-11) | JP バケモノ喪白もこ (enemigo). Nombre que cambió el inglés. |
| Life Rekindled | Vida reavivada | Decidido (G-2, G-11) | JP 命の灯火. |
| Will Entrusted | Voluntad encomendada | Decidido (G-2, G-11) | JP ねがいの残響. |
| Power of Friendship | Poder de la amistad | Decidido (G-2, G-11) | JP 絆の力. |
| Last Defense Academy 2nd Scenario | Segundo escenario de Hundred Line | Decidido (G-2) | JP 真相解明編 (ruta). |

### Cargos y títulos

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Team Leader | líder | Decidido (G-2) | JP リーダー. |
| Supreme Commander | Comandante Suprema | Decidido (G-2) | JP 大将軍 (V'ehxness). *Comandante Supremo* solo si es genérico o se refiere a otro. |
| commander | comandante | Decidido (G-2) | JP 部隊長. |
| Squad N Commander | comandante de la N.ª Unidad | Decidido (G-2) | JP 第Ｎ部隊長 (ruta s15): *Tercera*, *Cuarta*, *Décima*. 時戻しの部隊長: *el comandante del retroceso temporal*. |
| Paragon of X | Paragon de X | Decidido (G-2, G-11) | JP 〜の化神. *Paragon* en inglés y en masculino aunque sea mujer (*V'ehxness, el Paragon de la Esperanza*). |
| God of the planet | Dios del planeta | Decidido (G-2, G-13) | JP 星の神. |
| God | Dios | Decidido (G-2, G-13) | JP 神 (de los invasores). Con mayúscula cuando lo nombran los invasores. |
| Paragon of Indomitability | Paragon de lo Indomable | Decidido (G-2, G-11) | JP 不撓の化神 (Valla-Garzo). Nombres de los comandantes como el inglés. |
| Paragon of Salvation | Paragon de la Salvación | Decidido (G-2, G-11) | JP 救済の化神 (Szanshin). |
| Blood of my bond, release! | ¡Vínculo de sangre, libérate! | Decidido (G-2) | JP ∞態 (el grito). Como sustantivo, lo que diga el inglés de cada línea (*forma de batalla*, *battle form*). |
| Takky | Takky | Decidido (G-2) | JP たっくん (Karua → Takumi). Apodo, como el inglés. |
| Sister Dearest | querida hermana | Decidido (G-2) | JP 妹ちゃん (Ima → Kako). *mi querida hermana* si el inglés dice *my*; siempre así, nunca *queridísima*. |
| Brother Dearest | querido hermano | Decidido (G-2) | JP お兄ちゃん (Kako → Ima). Siempre así, nunca *queridísimo*. |
| Honorable Sirei | Su Excelencia SIREI | Decidido (G-2, G-21) | JP ＳＩＲＥＩ閣下. |
| Mr. Sirei | profesor SIREI | Decidido (G-2, G-21) | JP ＳＩＲＥＩ先生. En la etiqueta de quien habla, *Profesor SIREI*. |
| Mr. Nigou | profesor NIGOU | Decidido (G-2, G-21) | JP ＮＩＧＯＵ先生. En la etiqueta de quien habla, *Profesor NIGOU*. |
| Mistress Hiruko | Ama Hiruko | Decidido (G-2, G-21) | JP 比留子サマ. *la Ama Hiruko*; al llamarla, sin artículo. |
| Mistress Tsubasa | Ama Tsubasa | Decidido (G-2, G-21) | JP つばさサマ. *la Ama Tsubasa*. |
| Overlord V'ehxness | mi señora V'ehxness | Decidido (G-2, G-21) | JP ヴェシネス様. |
| Class 1 | Grupo 1 | Decidido (G-2) | JP 第１組 (las dos academias, ruta s15). |
| Class 2 | Grupo 2 | Decidido (G-2) | JP 第２組. |

### Líneas temporales

G-26.

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Mystery timeline | TL del Misterio | Decidido (G-2, G-26) | JP 推理ＴＬ. |
| Invader Hunt timeline | TL de la Caza | Decidido (G-2, G-26) | JP ハントＴＬ. También *Hunt timeline*. |
| Hunt-Mystery timeline | TL Caza-Misterio | Decidido (G-2, G-26) | JP ハント推理. |
| Serial Killer timeline | TL del Asesino en Serie | Decidido (G-2, G-26) | JP 殺人鬼ＴＬ. |
| Box of Calamity timeline | TL de la Caja de la Desdicha | Decidido (G-2, G-26) | JP ワザワイの箱のＴＬ. |
| Coming-of-Age timeline | TL de la Madurez | Decidido (G-2, G-26) | JP 青春ＴＬ. |
| Wrong Guess timeline | TL del Error | Decidido (G-2, G-26) | JP ハズレＴＬ. |
| Right Guess timeline | TL del Acierto | Decidido (G-2, G-26) | JP アタリＴＬ. |
| Zombie timeline | TL Zombi | Decidido (G-2, G-26) | JP ゾンビＴＬ. |
| Killer-Zombie timeline | TL Asesino Zombi | Decidido (G-2, G-26) | JP 殺鬼ゾンビ. |
| Steady-Fundamental timeline | TL SF (Steady-Fundamental) | Decidido (G-2, G-26) | JP ＳＦＴＬ (ステディ・ファンダメンタル). |
| Retsnom timeline | TL de Ourtsnom | Decidido (G-2, G-26) | JP ノモケバのＴＬ. |

### Interfaz

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| time travel | viaje en el tiempo | Decidido (G-2) | JP タイムリープ. Palabra común, no nombre del juego. |
| HUNDRED LINE | HUNDRED LINE | Decidido (G-2, G-14) | En el inglés, *Last Defense Academy*: como el japonés, en mayúsculas en las etiquetas; *Hundred Line* / *Hundred Line 2* en las frases (ハンドレッドライン, el juego y sus partes). |
| SAFETY | SAFETY | Decidido (G-2, G-14) | En el inglés, *Safety*: como el japonés, en mayúsculas. |
| EXTREME & DESPAIR | EXTREME & DESPAIR | Decidido (G-2, G-14) | En el inglés, *Extreme & Despair*: como el japonés, en mayúsculas. |
| Report Card | Registro | Decidido (G-2) | JP 名簿. |
| End Turn | Terminar turno | Decidido (G-2) | JP ターン終了. Como en el menú. |
| End Exploration | Terminar exploración | Decidido (G-2) | JP 探索終了. |
| Move Up | Movimiento + | Decidido (G-2) | JP 移動力アップ. Son estados, no *subir* y *bajar*. |
| Move Down | Movimiento - | Decidido (G-2) | JP 移動力ダウン. |
| Attack Up | Ataque + | Decidido (G-2) | JP 攻撃力アップ. |
| Attack Down | Ataque - | Decidido (G-2) | JP 攻撃力ダウン. |
| Armor Piercing | Perforación de armadura | Decidido (G-2) | JP アーマー貫通. Decisión del usuario (2026-11-30), como ya lo usa el juego. |
| Nice! Kills | Nice DEATH | Decidido (G-2, G-14) | JP ナイスDEATH. |
| Act | Actuar | Decidido (G-2) | JP 行動 (comando de combate; el inglés a veces dice *Movement*, por error). |
| Check Movement | Confirmar acción | Decidido (G-2) | JP 行動確認. |
| Transcript | Historial | Decidido (G-2) | JP ログ / バックログ. |
| Teleport | viaje rápido | Decidido (G-2) | JP ファストトラベル. |
| Enraged | Enfurecido | Decidido (G-2) | JP 挑発 (estado; *Enrage*, el efecto: *enfurecer*). |
| Defensive Battle | batalla defensiva | Decidido (G-2) | JP 防衛戦. |
| Offensive Battle | batalla de recuperación | Decidido (G-2) | JP 奪還戦. |
| Surprise Attack | ataque sorpresa | Decidido (G-2) | JP 奇襲戦. |
| Literacy | Lectura | Decidido (G-2) | JP 読解力 (atributo). |
| Mobility | Iniciativa | Decidido (G-2) | JP 行動力 (atributo). |
| Inherited Power | Poder heredado | Decidido (G-2) | JP 受け継いだ遺志 (estado). |
| Linguistics | Lengua | Decidido (G-2) | JP 国語 (calificación). |
| Math | Matemáticas | Decidido (G-2) | JP 数学. |
| Science | Ciencias | Decidido (G-2) | JP 理科. |
| Social Studies | Estudios sociales | Decidido (G-2) | JP 社会. |
| Specialist Skill | habilidad de especialista | Decidido (G-2) | JP 特異科目 (G-36). |
| Special Vibes | Vibra especial | Decidido (G-2) | JP 特異バイブス. |
| Special Shut-In | Encierro especial | Decidido (G-2) | JP 特異引きこもり. |
| Special Health | Salud especial | Decidido (G-2) | JP 特異保健. |
| Special Crafting | Taller especial | Decidido (G-2) | JP 特異工作. |
| Special Bushido | Bushido especial | Decidido (G-2) | JP 特異武士道. |
| Last Resort | Último recurso | Decidido (G-2) | JP 決死必殺. |
| Special Attack | Ataque especial | Decidido (G-2) | JP 必殺我駆力. Poder del ataque: *Poder del ataque especial* (必殺技の攻撃力). |
| Voltage Gained | Tasa de obtención de VOLTAGE | Decidido (G-2) | JP VOLTAGE獲得率. |
| Flight +2 | Antiaéreo +2 | Decidido (G-2) | JP 飛行特効＋2 (error del inglés): daño extra contra enemigos voladores. |
| Support | Apoyo | Decidido (G-2) | JP 応援 (estado). |
| Counter Strike | Contragolpe | Decidido (G-2) | JP 反撃の構え (estado). |
| Early Strike | Ataque anticipado | Decidido (G-2) | JP 迎撃の構え (estado). |
| Null X | Inmunidad a X | Decidido (G-2) | JP 〜無効. |
| Intercept | Intercepción | Decidido (G-2) | JP 迎撃 (mecánica). |
| Attack Potion | Poción de ataque | Decidido (G-2) | JP 攻撃ノ薬. La categoría sigue siendo *[Fármaco]*. |
| Agility Potion | Poción de agilidad | Decidido (G-2) | JP 俊敏ノ薬. |
| Defense Potion | Poción de defensa | Decidido (G-2) | JP 守備ノ薬. |
| Desperation Potion | Poción de desesperación | Decidido (G-2) | JP 決死薬. |
| Power Panacea | Panacea poderosa | Decidido (G-2) | JP 全快薬. |
| Metal Fence | Valla metálica | Decidido (G-2) | JP 鉄柵. La categoría sigue siendo *[Dispositivo defensivo]*. |
| Electrified Fence | Valla electrificada | Decidido (G-2) | JP 帯電柵. |
| Explosive Mine | Mina explosiva | Decidido (G-2) | JP 爆発装置. |
| Spring Trap | Trampa de resorte | Decidido (G-2) | JP 跳躍装置. |
| Mounted Turret | torreta montada | Decidido (G-2) | JP 大砲台. La habilidad: *Construir torreta montada*. |
| Support Tower | torre de apoyo | Decidido (G-2) | JP 支援塔. La habilidad: *Construir torre de apoyo*. |
| Kurara Bomb | bomba Kurara | Decidido (G-2) | JP くらら爆弾. |
| Class Weapon | arma de clase | Decidido (G-2) | JP 学生兵器. |
| Student Activities | actividades estudiantiles | Decidido (G-2) | JP 学究活動. |
| Free Time | tiempo libre | Decidido (G-2) | JP 自由行動. |
| Plants | plantas | Decidido (G-2) | JP 植物 (素材). |
| Textiles | textiles | Decidido (G-2) | JP 繊維. |
| Minerals | minerales | Decidido (G-2) | JP 鉱石. |
| Machines | máquinas | Decidido (G-2) | JP 機械. |
| Preferred Items | lista de deseos | Decidido (G-2) | JP 欲しいもの. |
| Bond Rank | rango de vínculo | Decidido (G-2) | JP 絆ランク. |
| Bonding Events | eventos de vínculo | Decidido (G-2) | JP 絆イベント. |
| Bonding Episodes | episodios de vínculo | Decidido (G-2) | JP 絆エピソード. |
| affinity | afinidad | Decidido (G-2) | JP 好感度. |
| Reading Study | estudio en la biblioteca | Decidido (G-2) | JP 読書学習. |
| Simple Exploration | exploración rápida | Decidido (G-2) | JP 簡易探索. |
| Open Exploration | exploración libre | Decidido (G-2) | JP 自由探索. |
| Checkpoint | punto de control | Decidido (G-2) | JP チェックポイント. |
| Treasure Chest Space | casilla de cofre | Decidido (G-2) | JP 宝箱マス. |
| Key Item | objeto clave | Decidido (G-2) | JP キーアイテム. |
| Story Lock | Bloqueo de historia | Decidido (G-2) | JP シナリオロック. *Bloqueo de historia 1*. |
| save data | datos de guardado | Decidido (G-2) | JP セーブデータ. Nunca *partida guardada*: *partida* es 周回; ニューゲーム, *Nueva partida*. |
| Stun | Aturdimiento | Decidido (G-2) | JP スタン (estado alterado, 状態異常). |
| Bleed | Sangrado | Decidido (G-2) | JP 出血. |
| Brainwashed | Lavado de cerebro | Decidido (G-2) | JP 洗脳. |
| Fatigue | Fatiga | Decidido (G-2) | JP 疲労. |
| near death | en agonía | Decidido (G-2) | JP 瀕死. |
| Defensive Stance | Postura defensiva | Decidido (G-2) | JP 守備体勢. |
| Reflect | Reflejo | Decidido (G-2) | JP 反射. |
| Darumarr | Darumarr | Decidido (G-2, G-11) | JP ダルマー. *los Darumarr*. |
| Tubrilla | Tubrilla | Decidido (G-2, G-11) | JP タブゴリラ. *los Tubrillas*. |
| V'ehxness Corps Soldier | guardia de V'ehxness | Decidido (G-2) | JP ヴェシネス衛兵. *guardias de V'ehxness*. |

### Según el contexto

Términos con una palabra inglesa común: valen solo en el contexto que dice la nota, así que no van en las tablas (`loc.py` avisaría en cada línea que tenga la palabra).

- 周回 (selección de capítulo; *timeline*): *partida* (*Cambiar de partida*). En la historia, *timeline* es *línea temporal*.
- 体育 (la calificación; *Gym*): *Educación física*. El lugar es otra cosa.
- 第１ (las dos academias, ruta s15; *#1*): *la Primera*.
- 第２ (ruta s15; *#2*): *la Segunda* (Penúltima Academia = la Segunda).
- 反撃 (la mecánica; *Counter*): *Contraataque*. Los estados 反撃の構え / 迎撃の構え siguen siendo *Contragolpe* / *Ataque anticipado*.
- 成績 (*Grades*): *calificaciones*; en etiquetas cortas, *Notas*.
- 孤立 (estado alterado; *lone*): *Aislado*.
- バトル (*Battle*): *Combate* en rótulos, en el diagrama y en la selección de capítulo (*Combate: lo básico*); *batalla* en acciones (*Repetir batalla*, *Modo de batalla*).
- 要石 (*stone*): *piedra sagrada*.
- 人魂 (*ghost*): *fuego fatuo*.
- 特攻服 (Yakushiji; *jacket*): *chaqueta de pandillero*.
- 特攻隊長 (Yakushiji; *Charging Captain*): *capitán de choque*; el juego con 特攻 queda en *de choque*.
- 寄生蜂 (*parasitic wasp*): *avispa parásita* (las abejas del patrocinador, *abejas*).
- 混沌軍 (*rebellion*): *la rebelión*.
- 設置型兵器 (*traps*): *armas instalables*.
- 肉離れ (Kyoshika lo cree una enfermedad que deja solo el esqueleto; *migraine*): *migraña*, como el inglés (*migraine* / *my grain*: *Mi grano... mi grano...*).
- メダル (botín del tablero: 銅のメダル, 金のメダル; *token*): *ficha* (*ficha de bronce*, *ficha de oro*), como los objetos *Ficha de bronce BP*.
- マス (*space*): *casilla* (del tablero y de la cuadrícula de combate).
- 消火レベル / 消火Lv (*Firefighting / Extinguisher Level*): *nivel de extinción* / *Lv de extinción*.
- 倍率 / 獲得倍率 / 変換倍率 (tablero; *chance*): *tasa*: *Tasa de [material] +10%*, *Tasa de obtención de todos los materiales*, *Aumenta la tasa de conversión de BP y plantas*.
- 照準カーソル (*cursor*): *mira* (*Velocidad de la mira*, *Mover la mira*).
- 資材 (*materials*): *materiales*.
- 特効薬 (*special medicine*): *la cura* (*Preparar la cura*, *Ruleta de la cura*).
- 底なし沼 / 流砂 (*quicksand*): *pantano sin fondo* / *arenas movedizas*.
- 死神 / 疫病神 (Ima, Kako, Kyoshika sobre Takumi; *grim reaper / jinx*): *dios de la muerte* / *ave de mal agüero*.
- 蒟蒻って文字にしてあげる (amenaza de Hiruko) / 文字通り (*double-helix / DNA*): *te retuerzo el cuerpo hasta dejarlo como una doble hélice*; SIREI: *ADN quiere decir "¡Ay, Dios, nooo!"*; igual en las rutas.
- 異常でーす → 以上でーす (SIREI, error de tipeo): como el inglés: *¡Y esos son los hechos del caso, su señoría!*
- 偽大鈴木 = Ｘ (ruta s15; *the false Kurara = X*): *X*, con la sigla igual que el japonés.
- ギャフンと言わせる (*seeing stars*): *hacerle ver estrellas*; Gaku: *¡Ahora el que ve estrellas soy yo...!*
- 飛行 (estado; *Flight*): *Vuelo*.
- プッシュ (estado; *Push*): *Empuje* (G-34), como en el juego.

## Notas

1. **Última Academia de Defensa.** 最終防衛学園. Al nombrarla, revisar la frase (artículos y preposiciones: *de la Última Academia de Defensa*). La otra escuela es la *Penúltima Academia de Defensa* (第二, *Second-to-Last*): el par *Última / Penúltima* es el del inglés.
2. **Patio / Patio de la escuela.** 中庭 y 校庭 son dos lugares distintos; los nombres siguen a los del mapa del juego. En diálogo, *patio de la escuela* nunca se acorta a *patio*.
3. **Máquinas.** Nombres de marca cómicos del inglés: se dejan en inglés y en masculino (*el Revive-O-Matic*, *el Gift-O-Matic*). Cuando el inglés las describe (*this gift machine*), se describe en español (*esta máquina de regalos*).
