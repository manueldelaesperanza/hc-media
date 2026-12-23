# Healthspan Club · operación de RRSS (para cualquier sesión de Claude)

Este repo es la copia persistente de todo lo que produce Claude para @healthspanclub.es.
El espacio de trabajo de Claude se reinicia sin aviso: TODO lo que haga falta después
(scripts, imágenes, carruseles, reels, textos) se sube aquí en cuanto se genera.

- Metricool: brandId 7133099, zona Europe/Madrid. Instagram + Facebook (página 1302909262913530).
- Carruseles: autoPublish true, 10:00. Reels: autoPublish false (Manuel los publica a mano con música), 18:00; martes 10:00.
- Martes 18:00: "Healthspan Hoy" (noticia de la semana), carrusel tipográfico.
- Medios para Metricool: URLs públicas de este repo (raw.githubusercontent.com/manueldelaesperanza/hc-media/main/...).
  PROBADO el 31-oct-2026 con el carrusel 83: Metricool las acepta y las copia a static.metricool.com. Ya no hace falta Netlify.
- Imágenes: Claude las genera en el ChatGPT de Manuel (proyecto HEALTHSPAN CLUB, chat "Imágenes RRSS")
  desde el navegador integrado de la app de Claude, y las extrae por JavaScript (canvas → base64 en trozos).
- Estilo: fondo #141814, dorado #F2C14E, tipografía Outfit; 1080×1350 carruseles, 1080×1920 reels (12 s, 5 planos).
- Pérdida del 28-oct-2026: se perdieron scripts y medios de la quincena 26 oct–8 nov (carpetas 52–79).
  Metricool conserva sus copias; Manuel tiene HC_media_26oct-8nov.zip en su Mac.
- Plantillas: tools/hc_render.py (ver tools/README.md). Reel = 1 imagen vertical 2:3 arriba con fundido + 4 frases + cierre
  «SÍGUENOS PARA VIVIR MÁS», 2,4 s cada parte, 12 s. Carrusel 1080x1350: portada, diapositivas de texto y cierre.
- Estructura: carruseles/NN/{spec.json,caption.txt,slide_XX.jpg}, reels/NN/{spec.json,caption.txt,imagen.png,reel.mp4,portada.jpg}.
- Desde 31-oct: más reels (los reels llegan a ~3 veces más gente). El reparto de formatos se revisa cada viernes con las métricas.
- 02-nov-2026: quincena 9–22 nov (80–107) completa y programada en Metricool: 10 carruseles (autoPublish) + 16 reels
  (autoPublish false) + Healthspan Hoy 83. Vídeos desde raw.githubusercontent también funcionan en Metricool.
  Recordatorios de reels: send_later 15 min antes de cada uno. Pendiente: Healthspan Hoy 97 (mar 17), se elige el vie 13.
- Imágenes: tools/img_assemble.py reconstruye las imágenes de ChatGPT (canvas → JPEG base64 en trozos de 250k).
- 09-nov-2026: DUPLICADOS. En Metricool había una segunda tanda de la quincena 9–22 nov creada el 30-oct (ids 4110xxxxx),
  además de la buena (2-nov, ids 41430xxxx/41431xxxx + HH 412275778, la que coincide con este repo y las cifras verificadas).
  El 9-nov a las 10:00 se publicaron los DOS carruseles de Movember. Las 25 piezas pendientes de la tanda del 30-oct
  se pasaron a BORRADOR (draft) en Metricool, no se borraron. Antes de programar, comprobar siempre con getScheduledPosts
  que no hay piezas ya programadas en esas fechas.
- 13-nov-2026: Healthspan Hoy 97 (mar 17, 18:00) producido y programado (Metricool id 426648808) con la noticia A (CSIC mayores de 65),
  sin respuesta de Manuel. Quincena 23 nov–6 dic planificada: piezas 108–135 (21 reels, 5 carruseles, HH 111 y 125).
  Doc: https://claude.ai/artifact/DRsV8o27TxiEbHWeMMsjop · planes/quincena-2026-11-23.md, prompts-2026-11-23.md, tlw-manuel-2026-11-23.md.
  Pendiente: OK de Manuel + Mac conectado para generar las 26 imágenes; programar antes del dom 22 (revisar duplicados antes).
- 13-nov-2026 (tras corte de conversación): quincena 23 nov–6 dic (108–135) COMPLETA y programada en Metricool:
  5 carruseles (autoPublish) + 21 reels (autoPublish false). Ids 4267677xx–426792481. HH 111 (mar 24) y 125 (mar 1) pendientes
  de la noticia de los viernes 20 y 27. Recordatorios de reels con send_later (16:45Z / 08:45Z).
  img_assemble.py: ahora el trozo más reciente gana y descarta trozos viejos (antes mezclaba imágenes de la misma clave).
  ChatGPT con el panel oculto: los temporizadores en segundo plano se ralentizan; avanzar la cola a mano con __tick/__wt.

## 18 nov 2026 · Rebrand a Hope Longevity (@hope.longevity)
- tools/hc_render.py ahora pinta la marca Hope Longevity: logo horizontal arriba (assets/hope/), logo principal en el cierre, ocre #C99A3E y fondo #121612, pill "SÍGUENOS · @hope.longevity".
- Re-render de todo lo programado del 18 nov al 6 dic: 9 carruseles (98-130) y 27 reels (99-135). Los ficheros canónicos (slide_XX.jpg, reel.mp4, portada.jpg) están rebrandeados; para Metricool se usan copias *_hl.* (URL nueva, sin caché).
- Las 36 publicaciones de Metricool actualizadas con la media nueva. El carrusel del 18 nov pasó de 10:00 a 12:00 para no salir con la marca vieja.
- Corrección el mismo día: los SVG del logo en negativo salían con el hueso oscurecido (Chromium aplicaba el ahorro de color al imprimir a PDF; se arregla con `print-color-adjust: exact`). Logos de assets/hope/ regenerados, todo re-renderizado y Metricool actualizado de nuevo con copias *_hl2.* (slide_XX_hl2.jpg, reel_hl2.mp4, portada_hl2.jpg). Para futuros renders, la media de Metricool debe apuntar a *_hl2.* o a un nombre nuevo.
- Los recordatorios de reels envían reels/NN/reel.mp4, que ya es la versión nueva. Los de los reels 99-107 todavía mencionan instagram.com/healthspanclub.es: el usuario es ahora @hope.longevity.
- Brand assets de Hope Longevity: pack en el brandbook (Design System) y zip entregado a Manuel.

## 20 nov · Viernes: noticia + métricas
- 111 (mar 24, 18:00): propuesta A (Gaesser y Sallis, Mayo Clin Proc nov 2026, DOI 10.1016/j.mayocp.2026.10.010: sedentarismo +46–163% de mortalidad frente a la peor dieta +3–20%; +2.000 pasos −25–50%) y B (Cell Metabolism, 16 nov, UCSD: centenarios y bacterias BSH; en ratones). A ya renderizada en carruseles/111 con la etiqueta «LONGEVIDAD HOY» (el nombre de la serie, pendiente de Manuel).
- Metricool no deja programar sin el OK explícito de Manuel (el clasificador lo bloqueó). Recordatorio en la nube el lunes 23 a las 11:00.
- Métricas IG 13–19 nov: 11 seguidores (igual), 200 visualizaciones (256 la semana anterior); mediana de alcance de los reels 6 (antes 9; en octubre 16) y de los carruseles 6 (antes 4,5). Lo mejor: los mitos de la sal marina y el azúcar moreno (13 cada uno). Visionado medio de los reels: unos 3 s. FB irrelevante. Meta Ads sin campañas en Metricool.
- Propuesto: @delaesperanza como colaborador en las publicaciones (pendiente del OK).
- 20 nov, 09:10: Manuel eligió la B. Quedó programada en Metricool (uuid 6127936851351652560, 24 nov a las 18:00, IG+FB, autoPublish), con las imágenes hl111b_0N.jpg. La A se guarda en spec_A.json y caption_A.txt por si sirve para la 125 (1 dic). La etiqueta sigue siendo «LONGEVIDAD HOY» porque Manuel no dijo nada en contra.

## 23 nov · Reels con música y publicación automática
- Manuel pidió que Claude ponga música a los reels y los publique directamente con Metricool. La música sintetizada le pareció «cutre», así que ahora se usa música real de dominio público.
- La música es de FreePD.com (CC0: uso comercial permitido, sin atribución). Se descarga del repo github.com/SoundSafari/CC0-1.0-Music, carpeta freepd.com. Para bajar solo algunos archivos: clon con --filter=blob:none y `git checkout HEAD --pathspec-from-file`. Nunca usar `ls-tree -l`, porque descarga todo.
- Cada pista se elige por el tema del reel (lista en musica/freepd/CREDITOS.txt). tools/music_cut.py recorta 12 s y normaliza a −15 LUFS. El vídeo final queda en reels/NN/reel_pd.mp4.
- La biblioteca de audio de Instagram por Metricool (audioConfiguration) no funciona: el token no tiene permiso.
- Los 21 reels del 109 al 135 están en Metricool con reel_pd.mp4 y autoPublish true (IG y FB).
- Los recordatorios de reels que aún saltan ya no envían archivos. Solo comprueban en Metricool que el reel anterior se publicó y avisan si falló.
- Para los reels nuevos: elegir la pista de FreePD según el tema, generar reel_pd.mp4 y programar con autoPublish true.

## 27 nov · Viernes: noticia, métricas y quincena 7–20 dic
- 125 (mar 1, 18:00): propuesta A (Mayo Clin Proc, ya renderizada en carruseles/111/spec_A.json + caption_A.txt) o B (INE MNP 2025, 18 nov: esperanza de vida 84,05, +0,04). Reserva: Yale, Nature Medicine (51 estudios, edad epigenética; publicado en agosto). Sin el OK de Manuel no se programa.
- Métricas IG 20–26 nov: 11 seguidores, 168 visualizaciones (200 antes). Mediana de alcance: reels 7 (antes 6), carruseles 4 (antes 6). Lo mejor: bici 16, nudillos 12. Meta Ads: sin campañas. Propuesta: prueba de anuncios con el mejor mito semanal; falta que Manuel diga el presupuesto.
- Quincena 7–20 dic (136–163) planificada en el doc https://claude.ai/artifact/QgxBqDzqni2dgeY3YoAfD3. Prompts en planes/prompts-2026-12-07.md. Incluye TLW (7 reels del retiro + 2 carruseles) y 4 guiones de Manuel.

## 30 nov · Línea editorial según las métricas y quincena 7–20 dic
- Manuel (30 nov, 11:13): ya no hay que pedirle aprobación para las noticias ni los calendarios. Todo se decide por métricas, propias y de cuentas parecidas que funcionan.
- Estudio: analisis/reels_2026.csv (54 reels, 30 sep–29 nov). Mediana de alcance de los reels: 18 en octubre, 7 en noviembre. Funcionan los mitos de comida y bebida cotidiana (vino 107, aceite 67, huevos 66), los mitos de gimnasio famosos (creatina 53) y los tests caseros. No funcionan los hábitos suaves (comer despacio, siesta, leer: 3–4).
- Doc de la línea editorial: https://claude.ai/artifact/L63asoJEe2mrFsKfLH1CLX (datos, cuentas de referencia, reglas, cambios de la quincena, KPIs de los viernes, fuentes).
- Reglas: por quincena 10–11 mitos de comida, 4–5 de gimnasio, 4 tests, 2 de temporada; primera frase con el gancho entre comillas; «Envíaselo a…» en todos los textos; 5 carruseles para guardar; secuelas de los mejores temas.
- Reels de 8 s desde el 7 dic: 4 frases de 2 s, sin cierre, con @hope.longevity en la última (spec: "seg": 2.0, "outro": false). Del 1 al 6 dic siguen de 12 s: comparación A/B el 11 y el 18 dic.
- Quincena 136–163: textos en planes/contenido_136_163.py (cifras comprobadas en las fuentes), prompts actualizados en planes/prompts-2026-12-07.md, música en musica/freepd/137.wav … 163.wav (8 s, lista en CREDITOS.txt).
- Pendiente: imágenes en el ChatGPT de Manuel (el Mac se desconectó a los pocos minutos el 30 nov), render, Metricool con autoPublish (comprobar duplicados antes). Longevidad Hoy 139 y 153: los elijo yo los viernes 4 y 11.
- 1 dic 09:47–09:55: el Mac volvió y arranqué la cola de imágenes en el chat «Imágenes RRSS» (script en la página: window.__q / __res / __log / __next; las imágenes salen como 'IMGNNN:data:…' y se sacan con tools/extract_imgs.py desde tool-results). Guardadas: 136, 142, 146, 154. Generadas en ChatGPT pero sin bajar: 158 y 137 (son las últimas del chat). El Mac se desconectó a las 09:55 con 138 en marcha. Siguiente intento: 12:00.
- 1 dic 17:30–17:45: Manuel conectó el Mac. Las 26 imágenes de 136–163 hechas en ChatGPT (la cola siguió sola durante la mañana; 140, 159 y 160 se rehicieron). Bajada por trozos: el puente corta las respuestas a ~262.000 caracteres, así que window.__c(k,i) devuelve 'PARTk.i/n:…:END' de 245.000 y se rellena hasta 120.000 para que no entre en el contexto; tools/extract_imgs.py junta los trozos.
- Render: 5 carruseles (hl136…hl158) y 21 reels de 8 s con música (reel_pd.mp4). Nuevo "imgpos" en la spec del reel para fotos con el motivo abajo (152, 155, 157, 162: "50% 92%").
- Metricool: 26 publicaciones del 7 al 20 dic, IG+FB, autoPublish, sin duplicados (ids 449708543–449712735). Pendiente: Longevidad Hoy 139 (8 dic) y 153 (15 dic), los viernes 4 y 11.

## 4 dic · Viernes: Longevidad Hoy y métricas
- Longevidad Hoy 139 (mar 8 dic 18:00, IG+FB, autoPublish, id 453724445): ultraprocesados y músculo (Akkaya et al., UCSF, RSNA 2 dic 2026; 3.214 adultos del Osteoarthritis Initiative, 61 años; preliminar, observacional). Elegida sin consultar, según la línea editorial (comida cotidiana + fuerza).
- Métricas 27 nov–3 dic: alcance de los reels 1–16 (mediana ~5; el mejor, tenis con 16; proteína 7, baño 10). Tiempo medio 0,7–3,8 s. Envíos y guardados: 0. Carruseles: 4–5 de alcance (rutina en casa 15 visualizaciones). Sin campañas de Meta Ads.
- Siguiente prueba: reels de 8 s desde el 7 dic; comparación el 11 y el 18 dic. Si no mejora, probar Trial Reels (se muestran solo a no seguidores) en la quincena del 21 dic.

## 11 dic · Viernes: métricas, Longevidad Hoy 153 y quincena 21 dic–3 ene
- Prueba de duración: reels de 12 s (30 nov–6 dic) mediana de alcance 4; reels de 8 s (7–10 dic) mediana 12. Se quedan los 8 s.
- Pico: «Abuelos que cuidan nietos» (5 dic) 118 de alcance y «Pelo mojado» 28. Lo familiar y lo que «dice la abuela» funciona → serie «Lo que dice tu abuela» en la quincena de Navidad.
- Carruseles: 4–5 de alcance, sin cambios. Envíos y guardados siguen en 0. Sin Meta Ads.
- Longevidad Hoy 153 (mar 15 dic 18:00, id 463551860): snacks salados en la adolescencia y enfermedad inflamatoria intestinal (Guo et al., Gut, dic 2026; 111.999 niños escandinavos).
- Quincena 164–191: planes/contenido_164_191.py (21 reels de 8 s, 5 carruseles; serie abuela, secuelas de vino y huevos, 4 tests, propósitos), prompts en planes/prompts-2026-12-21.md, música musica/freepd/165…191.wav. Longevidad Hoy 167 (22 dic) y 181 (29 dic) se eligen los viernes 18 y el 23 dic.
- Imágenes 164–191 hechas en ChatGPT (cola runner2.js, 26/26 sin fallos, ~08:14–08:40 UTC). Render: 5 carruseles (hl164, hl172, hl178, hl186, hl190) y 21 reels de 8 s con música. imgpos: 166 "50% 80%"; 182, 184, 187, 191 "50% 92%". Música 180 cambiada a New Hero in Town (Cha-Cha Ender dura 4,9 s y cortaba el reel).
- Metricool: 26 publicaciones del 21 dic al 3 ene, IG+FB, autoPublish, sin duplicados previos (ids 463592424–463594728).

## 18 dic · Viernes: métricas y Longevidad Hoy 167
- Reels 11–17 dic (11, todos de 8 s): mediana de alcance 8 (semana anterior 12). Picos: «Pesas en mujeres» 98, «Jamón ibérico» 39, «Leche entera» 21. Flojos: pulso 2, detox 3, gambas 3, AOVE 3. Funciona el mito cotidiano con polémica o identidad (mujeres y fuerza, jamón, leche entera); los tests de reloj y el marisco, no. Envíos y guardados: 0.
- Carruseles 4–16 dic: alcance 3–8 (mejor, «Las 6 pruebas que mejor dicen cómo envejeces» del 12 dic, el del Check-Up, con 8 y 3 guardados). Sin cambios.
- Meta Ads: sin campañas (no hay presupuesto aprobado).
- Longevidad Hoy 167 (mar 22 dic 18:00, IG+FB, autoPublish, id 474066972): calidad de la dieta y ultraprocesados (Wang et al., Harvard, European Heart Journal, 13 dic 2026; >203.000 adultos). Alternativa descartada: revisión de Gaesser y Sallis (Mayo Clinic Proceedings, nov 2026, moverse pesa más que la dieta), de hace 5 semanas; queda como reserva.
- Para la quincena 4–17 ene: más mitos de comida española y de fuerza en mujeres; menos tests con reloj. Probar Trial Reels con 2–3 piezas.

## 2026-12-23 (miércoles) · Cierre de año

- Longevidad Hoy 181 (mar 29 dic 18:00, IG+FB, autoPublish, id 481921887): la FDA aprueba el análisis Galleri (15 dic). Reserva: guía de prevención ACC/AHA de diciembre de 2026. Descartado: estudio IARC sobre la hora del ejercicio (débil).
- Revisión del trimestre (28 sep–22 dic):
  - HC Instagram: 88 reels, mediana de alcance 18 (oct) → 8 (nov) → 6 (dic). 76 carruseles con mediana de 5–7. Seguidores de 2 a 14. Envíos 0, guardados 1. Mejores: abuelos y nietos 119, vino 107, pesas en mujeres 99, pata coja 96, AOVE 67, huevos 66.
  - TLW Instagram: 23 reels, mediana de alcance 179 (más de 10 veces HC). Seguidores de 31 a 65. Mejores: la finca 424, vídeo completo 406 (7.313 reproducciones), 5 pilares 267.
  - Meta Ads: 0 € en ambas marcas. Cuenta personal de Manuel: no está en Metricool.
  - Conclusión: las imágenes reales de personas reales (TLW) superan con mucho a los reels de texto con imagen de IA de HC. Propuesta: grabaciones reales, Manuel a cámara y Trial Reels. Formatos que ganan: familia, tests para hacer en casa, fuerza en mujeres y mitos de comida española.
  - Pendiente para Manuel: los textos de los reels de TLW todavía dicen «Más de 75 biomarcadores».
- Quincena 4–17 ene preparada (192–219): planes/contenido_192_219.py (26 piezas; LH 195 y 209 se eligen los viernes 1 y 8 ene), planes/prompts-2027-01-04.md y música de 21 reels. Faltan las imágenes (requieren el Mac enlazado), el render y la programación.
- Recordatorios de 2027: propuestos a Manuel, pendientes de su visto bueno.
