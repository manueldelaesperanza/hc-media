#!/usr/bin/env python3
"""Textos de la quincena 7–20 dic 2026 (carpetas 136–163), según la línea editorial de las métricas
(doc https://claude.ai/artifact/L63asoJEe2mrFsKfLH1CLX).
Reels de 8 s: 4 frases de 2 s, sin cierre; el @ sale en la última. Primera frase: el gancho entre comillas.
Los Longevidad Hoy 139 y 153 se hacen aparte los viernes 4 y 11.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CTA = {"kind": "cta"}
P = {}
MOC = "¿Mito o ciencia?"


def R(n, date, beats, caption, imgpos=None):
    P[n] = dict(type="reel", date=date, beats=beats, caption=caption, imgpos=imgpos)


def C(n, date, slides, caption):
    P[n] = dict(type="carousel", date=date, slides=slides + [CTA], caption=caption)


# ---------- Lun 7 ----------
C("136", "2026-12-07T10:00:00", [
    {"kind": "cover", "kicker": "Guía de invierno", "title": "4 cosas que te hacen <g>resfriarte menos</g>", "sub": "Con estudios, no con remedios de la abuela. Guárdala."},
    {"kind": "text", "kicker": "1 · Duerme 7 horas", "big": "×4,2", "title": "más resfriados durmiendo menos de 6 h", "body": "A 164 adultos sanos se les puso el virus del resfriado en la nariz. Quienes dormían menos de 6 horas tuvieron 4,2 veces más probabilidad de resfriarse que quienes dormían más de 7.", "source": "Prather et al., Sleep, 2015"},
    {"kind": "text", "kicker": "2 · Muévete casi a diario", "big": "−43%", "title": "días con resfriado", "body": "En 1.002 adultos seguidos 12 semanas de otoño e invierno, quienes hacían ejercicio aeróbico 5 días o más por semana pasaron un 43% menos de días resfriados que los sedentarios.", "source": "Nieman et al., Br J Sports Med, 2011"},
    {"kind": "text", "kicker": "3 · Lávate las manos", "big": "−21%", "title": "infecciones respiratorias", "body": "Una revisión de 30 estudios en hogares, colegios y trabajos: los programas de lavado de manos redujeron un 21% las infecciones respiratorias.", "source": "Aiello et al., Am J Public Health, 2008"},
    {"kind": "text", "kicker": "4 · Vacúnate de la gripe", "title": "Si tienes 60 o más, <g>te toca</g>", "body": "La gripe no es un resfriado fuerte: tumba a cualquiera y sobrecarga el corazón. En España la vacuna se recomienda a partir de los 60 años y en grupos de riesgo."},
], """4 cosas que de verdad te hacen resfriarte menos este invierno. Ninguna es un suplemento.

1. Duerme 7 horas. En un estudio publicado en Sleep, a 164 adultos se les puso el virus del resfriado en la nariz. Los que dormían menos de 6 horas tuvieron 4,2 veces más probabilidad de resfriarse.
2. Muévete casi a diario. En 1.002 adultos, hacer ejercicio aeróbico 5 días o más por semana se asoció con un 43% menos de días resfriado.
3. Lávate las manos. En 30 estudios, los programas de lavado de manos redujeron un 21% las infecciones respiratorias.
4. Vacúnate de la gripe si tienes 60 o más, o estás en un grupo de riesgo.

Guárdalo para enero y envíaselo a quien se pasa el invierno con pañuelos. 🤧

#longevidad #resfriado #invierno #sueño #salud""")

R("137", "2026-12-07T18:00:00", [
    {"kicker": MOC, "title": "«Salir con el pelo mojado <g>te resfría</g>»"},
    {"title": "<g>A medias</g>", "sub": "El resfriado lo causa un virus, no el frío."},
    {"title": "Pies en agua fría: <g>13 de 90</g>", "sub": "Frente a 5 de 90 sin enfriarse."},
    {"title": "El frío <g>despierta</g> al virus", "sub": "Si ya lo llevas. Abrígate al salir."}],
"""«No salgas con el pelo mojado, que te resfrías». ¿Mito o ciencia? A medias.

El resfriado lo causa un virus: sin virus no hay resfriado, por mucho frío que pases. Pero el frío sí puede ayudarle. En un estudio publicado en Family Practice, 180 voluntarios metieron los pies en agua fría 20 minutos o los tuvieron en un barreño vacío. En los días siguientes se resfriaron 13 de los 90 que se enfriaron, frente a 5 de los 90 que no.

La explicación: el frío contrae los vasos de la nariz y baja las defensas locales, y un virus que ya llevabas encima aprovecha. Así que la abuela tenía algo de razón. 🧣

Envíaselo a quien te lo dice cada mañana.

#longevidad #resfriado #mitoociencia #invierno""")

# ---------- Mar 8 ----------
R("138", "2026-12-08T10:00:00", [
    {"kicker": "Test", "title": "¿Subes <g>4 pisos</g> en menos de un minuto?"},
    {"title": "60 escalones, <g>sin parar</g>", "sub": "A paso rápido, sin correr."},
    {"title": "Menos de 45 s: <g>corazón en forma</g>", "sub": "Equivale a una buena prueba de esfuerzo."},
    {"title": "Más de 1,5 min: <g>revísate</g>", "sub": "El 58% tenía el corazón peor en la prueba."}],
"""¿Cuánto tardas en subir 4 pisos de escaleras? Hazlo hoy y cronométrate.

Cardiólogos del Hospital Universitario de A Coruña lo presentaron en el congreso de la Sociedad Europea de Cardiología: pidieron a 165 pacientes que subieran 4 tramos de escalera (60 escalones) a paso rápido, sin correr ni parar. Quienes tardaron menos de 40-45 segundos alcanzaron más de 9-10 METs en la prueba de esfuerzo, un nivel que en otros estudios se asocia a una mortalidad de un 1% al año o menos.

Quienes tardaron más de 1,5 minutos se quedaron por debajo de 8 METs, y el 58% tenía alteraciones en la función del corazón durante la prueba (frente al 32% de los que subieron en menos de un minuto).

No sustituye a una prueba médica, pero te da una pista gratis. 🏃

Envíaselo a quien siempre coge el ascensor.

#longevidad #corazon #test #escaleras #vo2max""")

# ---------- Mié 9 ----------
R("140", "2026-12-09T10:00:00", [
    {"kicker": MOC, "title": "«La vitamina C <g>evita los resfriados</g>»"},
    {"title": "<g>Mito</g>", "sub": "29 ensayos, 11.306 personas. Cochrane."},
    {"title": "Te resfrías <g>igual</g>", "sub": "Solo te dura un 8% menos."},
    {"title": "Mejor: <g>duerme y muévete</g>", "sub": "Y una naranja, sí, pero por gusto."}],
"""Un sobre de vitamina C en cuanto empieza el frío. ¿Evita los resfriados? Mito.

La revisión Cochrane de Hemilä y Chalker reunió 29 ensayos con 11.306 personas que tomaban vitamina C a diario. En la población general no bajó el número de resfriados. Lo único que hizo fue acortarlos un poco: un 8% en adultos, algo menos de un día al año.

La excepción fueron personas con un esfuerzo físico extremo, como maratonianos o soldados en el ártico: ahí sí se resfriaron la mitad. Si no es tu caso, lo que más protege es dormir 7 horas y moverte casi a diario. 🍊

Envíaselo a quien tiene un tubo de vitamina C en la mesilla.

#longevidad #vitaminac #resfriado #mitoociencia""")

R("141", "2026-12-09T18:00:00", [
    {"kicker": MOC, "title": "«La verdura congelada <g>es peor</g> que la fresca»"},
    {"title": "<g>Mito</g>", "sub": "UC Davis analizó 8 frutas y verduras."},
    {"title": "Mismas vitaminas, <g>a veces más</g>", "sub": "Se congela recién cogida."},
    {"title": "La «fresca» de 5 días <g>pierde</g>", "sub": "Usa el congelador sin culpa."}],
"""«La verdura congelada no alimenta igual». Mito.

Investigadores de la Universidad de California en Davis midieron las vitaminas de 8 frutas y verduras (brócoli, guisantes, espinacas, maíz, judías verdes, zanahorias, fresas y arándanos) frescas, congeladas y «frescas» guardadas 5 días en la nevera, como en casa. Lo publicaron en el Journal of Agricultural and Food Chemistry.

Las congeladas tenían cantidades parecidas de vitaminas a las frescas y, en varios casos, más que las que llevaban 5 días en la nevera. Se congelan a las pocas horas de cogerlas; la «fresca» del súper puede llevar días de viaje.

Un cajón de verdura congelada es la forma más fácil de comer verdura todos los días. 🥦

Envíaselo a quien cree que lo congelado es «comida de segunda».

#longevidad #verdura #nutricion #mitoociencia""")

# ---------- Jue 10 ----------
C("142", "2026-12-10T10:00:00", [
    {"kind": "cover", "kicker": "Guía práctica", "title": "Lee una etiqueta <g>en 30 segundos</g>", "sub": "Tres miradas y sabes si va al carro. Guárdala para el súper."},
    {"kind": "text", "kicker": "Mirada 1 · Ingredientes", "title": "El primero es <g>lo que más lleva</g>", "body": "Por ley, los ingredientes van ordenados de más a menos peso. Si el azúcar o un aceite refinado están entre los tres primeros, ya sabes de qué es el producto.", "source": "Reglamento (UE) 1169/2011"},
    {"kind": "text", "kicker": "Mirada 2 · Azúcar", "big": "5 g", "title": "por 100 g o menos: bajo", "body": "Mira la columna «por 100 g», no «por ración». Más de 22,5 g de azúcar por 100 g es mucho. Hasta 5 g es bajo."},
    {"kind": "text", "kicker": "Mirada 3 · Sal y grasa saturada", "title": "Sal: <g>1,5 g</g> es mucho", "body": "Por 100 g: más de 1,5 g de sal es alto y hasta 0,3 g es bajo. Grasa saturada: más de 5 g es alto y hasta 1,5 g es bajo.", "source": "Umbrales de la Food Standards Agency (Reino Unido)"},
    {"kind": "text", "kicker": "El atajo", "title": "Menos de <g>5 ingredientes</g> que reconozcas", "body": "Cuanto más corta y entendible es la lista, más cerca está de la comida real. Y lo más sano del súper casi nunca lleva etiqueta."},
], """Cómo leer una etiqueta en 30 segundos, con tres miradas.

1. Ingredientes: por ley van de más a menos cantidad. Si el azúcar está entre los tres primeros, el producto es sobre todo azúcar.
2. Azúcar por 100 g (no por ración): más de 22,5 g es mucho; hasta 5 g es bajo.
3. Sal y grasa saturada por 100 g: más de 1,5 g de sal es alto; más de 5 g de grasa saturada, también.

El atajo: menos de 5 ingredientes que reconozcas. Y recuerda que lo más sano del súper casi nunca lleva etiqueta. 🛒

Guárdalo para tu próxima compra y envíaselo a quien hace la lista en casa.

#longevidad #nutricion #etiquetas #supermercado #comidareal""")

R("143", "2026-12-10T18:00:00", [
    {"kicker": MOC, "title": "«Para el corazón <g>solo vale el cardio</g>»"},
    {"title": "<g>Mito</g>", "sub": "12.591 adultos seguidos unos 10 años."},
    {"title": "Menos de 1 h de pesas: <g>−40–70%</g>", "sub": "De infartos e ictus."},
    {"title": "Suma <g>2 días de fuerza</g>", "sub": "Sin dejar de caminar."}],
"""«Las pesas son para el músculo; para el corazón, cardio». Mito.

Un estudio publicado en Medicine & Science in Sports & Exercise siguió a 12.591 adultos durante unos 10 años. Quienes entrenaban fuerza menos de 1 hora a la semana tuvieron entre un 40% y un 70% menos de infartos, ictus y muertes cardiovasculares que quienes no la entrenaban. Y el efecto se vio con independencia del ejercicio aeróbico que hicieran.

No hace falta vivir en el gimnasio: dos sesiones cortas por semana ya cuentan. Lo ideal es sumar las dos cosas, fuerza y cardio. 🏋️

Envíaselo a quien solo sale a correr.

#longevidad #fuerza #corazon #mitoociencia #pesas""")

# ---------- Vie 11 ----------
R("144", "2026-12-11T10:00:00", [
    {"kicker": "Test", "title": "Levántate de una silla <g>5 veces</g> sin manos"},
    {"title": "Brazos cruzados, <g>cronométrate</g>", "sub": "De sentado a de pie, 5 veces seguidas."},
    {"title": "Los más lentos: <g>casi el doble</g>", "sub": "De mortalidad. 28.036 personas, BMJ."},
    {"title": "Se entrena: <g>sentadillas</g>", "sub": "La fuerza de piernas se gana a cualquier edad."}],
"""Siéntate en una silla, cruza los brazos y levántate 5 veces lo más rápido que puedas. ¿Cuánto tardas?

Es una de las pruebas que usan los geriatras. Una revisión publicada en el BMJ reunió estudios con 28.036 personas: el cuarto más lento en esta prueba tuvo casi el doble de mortalidad que el cuarto más rápido. La misma revisión encontró lo mismo con la fuerza de agarre y la velocidad al caminar.

Lo bueno es que la fuerza de piernas se entrena a cualquier edad: sentadillas, subir escaleras y levantarse de la silla sin apoyar las manos. 🪑

Hazlo con tus padres y envíaselo.

#longevidad #test #fuerza #envejecimientosaludable""")

R("145", "2026-12-11T18:00:00", [
    {"kicker": MOC, "title": "«El agua con gas <g>descalcifica</g> los huesos»"},
    {"title": "<g>Mito</g>", "sub": "2.538 adultos, estudio Framingham."},
    {"title": "Con gas: <g>sin efecto</g>", "sub": "La que sí se asoció con menos hueso: la cola."},
    {"title": "Bebe la que <g>te guste</g>", "sub": "Y la cola, mejor de vez en cuando."}],
"""«El agua con gas descalcifica los huesos». Mito.

En el estudio Framingham, investigadores de la Universidad de Tufts midieron la densidad de los huesos de 2.538 adultos y lo que bebían. Lo publicaron en el American Journal of Clinical Nutrition. Las bebidas con gas que no eran cola no se asociaron con menos hueso.

La que sí: la cola. Las mujeres que tomaban cola a diario tenían menos densidad en la cadera, tanto con la normal como con la light. Los autores apuntan al ácido fosfórico y a que la cola desplaza a la leche.

Así que el agua con gas, tranquilo. 🫧

Envíaselo a quien pide agua con gas y le dicen que se va a quedar sin huesos.

#longevidad #huesos #aguacongas #mitoociencia""")

# ---------- Sáb 12 ----------
C("146", "2026-12-12T10:00:00", [
    {"kind": "cover", "kicker": "The Longevity Check-Up", "title": "Las 6 pruebas que dicen <g>cómo envejeces</g>", "sub": "Lo que mide la ciencia de la longevidad, en una sola mañana en Madrid."},
    {"kind": "text", "kicker": "1 y 2", "title": "Edad biológica y <g>composición corporal</g>", "body": "Un reloj epigenético estima cuánto ha envejecido tu cuerpo por dentro a partir de tu ADN. Una DEXA mide tu músculo, tu grasa visceral y tus huesos con precisión de densitometría."},
    {"kind": "text", "kicker": "3 · VO₂ máx", "big": "×5", "title": "mortalidad con la peor forma física", "body": "En 122.007 pruebas de esfuerzo, quienes tenían la peor forma cardiorrespiratoria tuvieron unas 5 veces más mortalidad que la élite. Más que el tabaco o la diabetes.", "source": "Mandsager et al., JAMA Netw Open, 2018"},
    {"kind": "text", "kicker": "4 · Analítica de longevidad", "title": "Más de <g>75 biomarcadores</g>", "body": "Metabolismo, ApoB y Lp(a), inflamación, hormonas, tiroides, vitaminas: lo que una analítica de rutina no mira."},
    {"kind": "text", "kicker": "5 y 6", "title": "HRV y <g>fuerza de agarre</g>", "body": "La variabilidad cardíaca muestra cómo te recuperas y cómo duermes. Y cada 5 kg menos de fuerza de agarre se asoció con un 16% más de mortalidad en 139.691 personas.", "source": "Leong et al., Lancet, 2015"},
    {"kind": "text", "kicker": "Y después", "title": "Un informe médico y <g>tu plan de 12 meses</g>", "body": "Lo revisas en persona con el equipo médico y te llevas un protocolo de entrenamiento, sueño y alimentación hecho con tus datos. Toda la información, en el enlace de la bio."},
], """Las 6 pruebas que mejor dicen cómo estás envejeciendo, y por qué cada una.

1. Edad biológica con un reloj epigenético: cuánto ha envejecido tu cuerpo por dentro.
2. DEXA: músculo, grasa visceral y huesos.
3. VO₂ máx: en 122.007 pruebas de esfuerzo, la peor forma física se asoció con unas 5 veces más mortalidad que la mejor (JAMA Network Open).
4. Analítica de más de 75 biomarcadores, con ApoB y Lp(a).
5. Variabilidad cardíaca (HRV): recuperación, sueño y estrés.
6. Fuerza de agarre: cada 5 kg menos, un 16% más de mortalidad en 139.691 personas (The Lancet).

Son las 6 pruebas del Longevity Check-Up de Hope Longevity, en una mañana en Madrid, con informe médico y tu plan de 12 meses. Toda la información, en el enlace de la bio. 🧬

Guárdalo y envíaselo a quien dice que «está perfecto» sin haberse medido nunca.

#longevidad #checkup #edadbiologica #vo2max #madrid""")

R("147", "2026-12-12T18:00:00", [
    {"kicker": MOC, "title": "«Los frutos secos <g>engordan</g>»"},
    {"title": "<g>Mito</g>", "sub": "31 ensayos clínicos. Am J Clin Nutr."},
    {"title": "<g>No subió</g> el peso", "sub": "Ni la cintura, con un puñado al día."},
    {"title": "Un puñado, <g>sin sal</g>", "sub": "Y en lugar de otro picoteo."}],
"""«Los frutos secos, ni tocarlos, que engordan». Mito.

Un metaanálisis publicado en el American Journal of Clinical Nutrition reunió 31 ensayos clínicos en los que se añadían frutos secos a la dieta. Las dietas con frutos secos no hicieron subir el peso, el índice de masa corporal ni la cintura.

Tienen muchas calorías, sí, pero sacian, parte de su grasa no se absorbe y suelen ocupar el lugar de otro picoteo peor. La clave: un puñado al día (unos 30 g), natural o tostado y sin sal. 🥜

Envíaselo a quien aparta las nueces del plato.

#longevidad #frutossecos #nutricion #mitoociencia""")

# ---------- Dom 13 ----------
R("148", "2026-12-13T10:00:00", [
    {"kicker": MOC, "title": "«Si levantas pesas <g>te pondrás enorme</g>»"},
    {"title": "<g>Mito</g>", "sub": "Metaanálisis de hombres y mujeres que entrenan."},
    {"title": "Ganan <g>fuerza</g>, no volumen", "sub": "En proporción, igual que ellos."},
    {"title": "A partir de los 40, <g>pesas</g>", "sub": "Músculo y hueso que no quieres perder."}],
"""«No quiero levantar pesas, que me pongo enorme». Mito.

Un metaanálisis publicado en el Journal of Strength and Conditioning Research comparó a hombres y mujeres con el mismo entrenamiento de fuerza. En proporción, las mujeres ganaron músculo de forma parecida a los hombres y fuerza en el tren superior incluso más. Pero en cantidad absoluta, mucho menos: sin la testosterona de un hombre, ponerse «enorme» lleva años de trabajo buscándolo a propósito.

Lo que sí consiguen las pesas: más fuerza, huesos más densos y un músculo que a partir de los 40 se pierde cada año si no lo trabajas. 💪

Envíaselo a quien siempre se queda en la cinta.

#longevidad #fuerza #mujeresfuertes #pesas #mitoociencia""")

R("149", "2026-12-13T18:00:00", [
    {"kicker": MOC, "title": "«Los lácteos enteros <g>engordan</g>»"},
    {"title": "<g>Mito</g>", "sub": "Revisión de 16 estudios. Eur J Nutr."},
    {"title": "11 de 16: <g>menos obesidad</g>", "sub": "Con más lácteo entero."},
    {"title": "Entera o desnatada, <g>la que te guste</g>", "sub": "Sin azúcar añadido, eso sí."}],
"""«Toma la leche desnatada, que la entera engorda». Mito.

Una revisión publicada en el European Journal of Nutrition analizó 16 estudios sobre lácteos enteros y peso. En 11 de ellos, quienes tomaban más lácteos enteros tenían menos obesidad o ganaron menos peso con los años.

Son estudios observacionales, así que no demuestran que los lácteos enteros adelgacen. Pero la idea de que te van a engordar no se sostiene. Lo que sí conviene vigilar es el azúcar de los yogures y batidos. 🥛

Envíaselo a quien compra desnatado por miedo.

#longevidad #lacteos #nutricion #mitoociencia""")

# ---------- Lun 14 ----------
R("150", "2026-12-14T10:00:00", [
    {"kicker": "Test", "title": "Tu pulso, <g>1 minuto después</g> de un esfuerzo"},
    {"title": "Sube escaleras y <g>mide el pulso</g>", "sub": "Para, espera 1 minuto y vuelve a medir."},
    {"title": "Baja 12 o menos: <g>el doble de riesgo</g>", "sub": "2.428 adultos, NEJM."},
    {"title": "Más de 12: <g>buena señal</g>", "sub": "Y mejora con ejercicio aeróbico."}],
"""¿Cuánto baja tu pulso en el minuto después de un esfuerzo? Es una de las mejores pistas de cómo está tu corazón.

En un estudio de la Cleveland Clinic publicado en el New England Journal of Medicine, se midió a 2.428 adultos tras una prueba de esfuerzo. Aquellos cuyo pulso bajaba 12 latidos o menos en el primer minuto tuvieron el doble de riesgo de morir en los 6 años siguientes, incluso teniendo en cuenta su edad, su forma física y otros factores.

Pruébalo: sube unas escaleras a buen ritmo, mide el pulso (con el reloj o en la muñeca), quédate quieto un minuto y vuelve a medir. La recuperación mejora con ejercicio aeróbico regular. ⌚

No sustituye a una prueba médica. Envíaselo a quien vive pegado a su reloj.

#longevidad #corazon #test #pulso""")

R("151", "2026-12-14T18:00:00", [
    {"kicker": MOC, "title": "«Después de las cenas, <g>un detox</g>»"},
    {"title": "<g>Mito</g>", "sub": "Revisión en J Hum Nutr Diet."},
    {"title": "<g>Ningún ensayo</g> lo respalda", "sub": "Ni elimina toxinas ni adelgaza a largo plazo."},
    {"title": "Ya tienes <g>hígado y riñones</g>", "sub": "Ayúdales: agua, sueño y comida real."}],
"""Tras una semana de cenas, el zumo detox. ¿Funciona? Mito.

Una revisión publicada en el Journal of Human Nutrition and Dietetics buscó las pruebas de las dietas detox. No encontró ningún ensayo clínico bien hecho que demuestre que eliminan toxinas. Además, casi nunca dicen qué toxinas son ni miden si desaparecen. El peso que se pierde en unos días es sobre todo agua, y vuelve.

Tu cuerpo ya tiene su propio sistema de limpieza: hígado y riñones, que funcionan solos. Lo que les ayuda es beber agua, dormir bien, moverte y volver a la comida de siempre al día siguiente. 🍋

Envíaselo a quien ya tiene preparado el plan detox de enero.

#longevidad #detox #navidad #mitoociencia""")

# ---------- Mar 15 ----------
R("152", "2026-12-15T10:00:00", [
    {"kicker": MOC, "title": "«El jamón ibérico es <g>grasa buena</g>»"},
    {"title": "<g>A medias</g>", "sub": "Su grasa se parece a la del aceite de oliva."},
    {"title": "Pero es <g>carne procesada</g>", "sub": "Cada 50 g al día, +18% de cáncer de colon."},
    {"title": "En Navidad, <g>con medida</g>", "sub": "Un plato para compartir, no a diario."}],
"""«El jamón ibérico es sano, su grasa es como la del aceite de oliva». A medias.

Es verdad que la grasa del ibérico de bellota tiene mucho ácido oleico, el mismo del aceite de oliva. Pero el jamón sigue siendo carne curada, y la Agencia Internacional de Investigación sobre el Cáncer (IARC) clasificó en 2015 la carne procesada en el grupo 1: la que tiene pruebas suficientes de causar cáncer colorrectal. Según su análisis, cada 50 g diarios de carne procesada se asocian a un 18% más de riesgo. Además, lleva mucha sal.

En Navidad, disfrútalo: un plato para compartir en los días señalados. El problema es el bocadillo de cada día. 🐖

Envíaselo a quien dice que el jamón «no cuenta».

#longevidad #jamon #navidad #nutricion #mitoociencia""")

# ---------- Mié 16 ----------
C("154", "2026-12-16T10:00:00", [
    {"kind": "cover", "kicker": "Guía de regalos", "title": "6 regalos que <g>suman años de vida</g>", "sub": "Con estudios detrás. Guárdala para estas Navidades."},
    {"kind": "text", "kicker": "1 · Unas mancuernas", "big": "−40–70%", "bigsize": 180, "title": "infartos e ictus", "body": "Menos de 1 hora de fuerza por semana ya se asoció con entre un 40% y un 70% menos de infartos e ictus en 12.591 adultos.", "source": "Liu et al., Med Sci Sports Exerc, 2019"},
    {"kind": "text", "kicker": "2 · Una bici para ir a trabajar", "big": "−41%", "title": "mortalidad", "body": "En 264.337 británicos, ir en bici al trabajo se asoció con un 41% menos de mortalidad y un 46% menos de enfermedad cardiovascular.", "source": "Celis-Morales et al., BMJ, 2017"},
    {"kind": "text", "kicker": "3 · Clases de baile", "big": "−76%", "title": "riesgo de demencia", "body": "En 469 mayores de 75 años seguidos 5 años, bailar con frecuencia fue la actividad física asociada con menos demencia.", "source": "Verghese et al., NEJM, 2003"},
    {"kind": "text", "kicker": "4 · Un buen libro", "big": "23", "title": "meses más de vida", "body": "En 3.635 adultos de más de 50 años seguidos 12 años, quienes leían libros vivieron de media 23 meses más que quienes no.", "source": "Bavishi et al., Soc Sci Med, 2016"},
    {"kind": "text", "kicker": "5 y 6", "title": "Naturaleza y <g>una revisión</g>", "body": "Una escapada al campo: 2 horas a la semana en la naturaleza se asociaron con mejor salud en 19.806 personas (White et al., Sci Rep, 2019). Y una revisión de longevidad para saber desde dónde empiezas."},
], """6 regalos de Navidad que suman años de vida (y tienen estudios detrás):

1. Unas mancuernas: menos de 1 hora de fuerza por semana, entre un 40% y un 70% menos de infartos e ictus.
2. Una bici para ir a trabajar: un 41% menos de mortalidad en 264.337 británicos.
3. Clases de baile: bailar a menudo fue la actividad física asociada con menos demencia en mayores de 75 años.
4. Un buen libro: los lectores de libros vivieron de media 23 meses más.
5. Una escapada a la naturaleza: 2 horas a la semana se asociaron con mejor salud.
6. Una revisión de longevidad para saber desde dónde empiezas.

Son estudios observacionales, salvo pocos casos: muestran asociación, no garantía. Pero mejor que otro jersey, seguro. 🎁

Guárdalo y envíaselo a quien todavía no sabe qué regalar.

#longevidad #regalos #navidad #regalossaludables""")

R("155", "2026-12-16T18:00:00", [
    {"kicker": MOC, "title": "«Las gambas <g>disparan el colesterol</g>»"},
    {"title": "<g>A medias</g>", "sub": "300 g diarios durante 3 semanas."},
    {"title": "LDL <g>+7%</g>, HDL <g>+12%</g>", "sub": "Y los triglicéridos, −13%."},
    {"title": "En Navidad, <g>tranquilo</g>", "sub": "Cuidado con las salsas, no con la gamba."}],
"""«Nada de gambas, que tengo el colesterol alto». A medias.

Las gambas tienen mucho colesterol, pero casi nada de grasa saturada. En un ensayo de la Universidad Rockefeller publicado en el American Journal of Clinical Nutrition, 18 adultos sanos comieron 300 g de gambas al día durante 3 semanas. Su LDL («colesterol malo») subió un 7%, pero el HDL subió un 12% y los triglicéridos bajaron un 13%. En conjunto, la relación entre colesterol malo y bueno no empeoró.

Y 300 g diarios es muchísimo más que unas gambas en Nochebuena. Si tienes una hipercolesterolemia, sigue lo que te diga tu médico; si no, el problema suele estar en la mayonesa y los rebozados. 🦐

Envíaselo a quien se pasa las cenas pelando gambas para los demás.

#longevidad #colesterol #navidad #marisco #mitoociencia""")

# ---------- Jue 17 ----------
R("156", "2026-12-17T10:00:00", [
    {"kicker": MOC, "title": "«Si no llegas al fallo, <g>no creces</g>»"},
    {"title": "<g>Mito</g>", "sub": "Metaanálisis en Sports Medicine."},
    {"title": "Músculo <g>parecido</g> sin llegar", "sub": "Quedarte a 1-3 repeticiones basta."},
    {"title": "Menos fatiga, <g>más constancia</g>", "sub": "Y menos riesgo de lesión."}],
"""«Si no llegas al fallo, la serie no cuenta». Mito.

Un metaanálisis publicado en Sports Medicine comparó entrenar hasta el fallo muscular (no poder hacer ni una repetición más) con parar antes. El aumento de músculo fue parecido en los dos casos.

Lo que importa es acercarse: quedarte a 1-3 repeticiones del fallo da casi el mismo resultado, con menos fatiga, más calidad en cada repetición y menos riesgo de lesión. Sobre todo si empiezas o pasas de los 50. 🏋️

Envíaselo a quien acaba cada serie temblando.

#longevidad #fuerza #gimnasio #hipertrofia #mitoociencia""")

R("157", "2026-12-17T18:00:00", [
    {"kicker": MOC, "title": "«Freír con aceite de oliva <g>es malo</g>»"},
    {"title": "<g>Mito</g>", "sub": "10 aceites calentados hasta 240 °C."},
    {"title": "El virgen extra, <g>el más estable</g>", "sub": "Menos compuestos dañinos que los demás."},
    {"title": "Fríe con <g>AOVE</g>", "sub": "Y no lo reutilices muchas veces."}],
"""«El aceite de oliva virgen extra no es para freír, que se quema». Mito.

En un estudio publicado en Acta Scientific Nutritional Health, investigadores australianos calentaron 10 aceites de cocina, hasta 240 °C y durante horas. El aceite de oliva virgen extra fue el más estable: el que menos compuestos dañinos formó. Lo que mejor predijo la estabilidad no fue el punto de humo, sino la resistencia a la oxidación, gracias a sus antioxidantes y su grasa monoinsaturada.

Así que fríe con aceite de oliva virgen extra, a temperatura media y sin reutilizarlo muchas veces. 🫒

Envíaselo a quien guarda el virgen extra solo para la ensalada.

#longevidad #aceitedeoliva #aove #cocina #mitoociencia""")

# ---------- Vie 18 ----------
C("158", "2026-12-18T10:00:00", [
    {"kind": "cover", "kicker": "Guía de Navidad", "title": "Lo más sano de <g>tu mesa de Navidad</g>", "sub": "Cinco cosas que ya pones y que suman. Guárdala."},
    {"kind": "text", "kicker": "1 · Pescado", "big": "−36%", "title": "muertes coronarias", "body": "Una o dos raciones de pescado azul a la semana se asociaron con un 36% menos de muertes por enfermedad coronaria.", "source": "Mozaffarian y Rimm, JAMA, 2006"},
    {"kind": "text", "kicker": "2 · Aceite de oliva virgen extra", "big": "−31%", "title": "infartos, ictus y muertes cardiovasculares", "body": "En el ensayo español PREDIMED, la dieta mediterránea con aceite de oliva virgen extra redujo un 31% los eventos cardiovasculares frente a una dieta baja en grasa.", "source": "Estruch et al., NEJM, 2018"},
    {"kind": "text", "kicker": "3 · Frutos secos", "big": "−28%", "title": "eventos cardiovasculares", "body": "En el mismo ensayo, la dieta mediterránea con 30 g de frutos secos al día los redujo un 28%. Pon un cuenco en lugar de otro aperitivo.", "source": "Estruch et al., NEJM, 2018"},
    {"kind": "text", "kicker": "4 y 5 · Verdura y legumbre", "title": "Lombarda, cardo, <g>lentejas</g>", "body": "Comer 800 g de fruta y verdura al día se asoció con un 31% menos de mortalidad en 95 estudios (Aune et al., Int J Epidemiol, 2017). La lombarda, el cardo y unas lentejas el día 26 también cuentan."},
], """Lo más sano de tu mesa de Navidad ya lo tienes en casa:

1. Pescado: una o dos raciones de pescado azul por semana, un 36% menos de muertes coronarias (JAMA).
2. Aceite de oliva virgen extra: en el ensayo español PREDIMED, un 31% menos de infartos, ictus y muertes cardiovasculares.
3. Frutos secos: 30 g al día, un 28% menos en el mismo ensayo.
4 y 5. Verdura y legumbre: 800 g de fruta y verdura al día se asociaron con un 31% menos de mortalidad. La lombarda y el cardo cuentan.

Pon el plato sano primero y deja que los turrones lleguen después. 🎄

Guárdalo y envíaselo a quien cocina estas Navidades.

#longevidad #navidad #dietamediterranea #nutricion""")

R("159", "2026-12-18T18:00:00", [
    {"kicker": MOC, "title": "«Las agujetas son <g>ácido láctico</g>»"},
    {"title": "<g>Mito</g>", "sub": "Med Sci Sports Exerc, 1983."},
    {"title": "Cuesta abajo: <g>agujetas</g>", "sub": "Sin subir el lactato."},
    {"title": "Son <g>microrroturas</g>", "sub": "Y se reparan solas en 2-3 días."}],
"""«Tengo agujetas, son cristales de ácido láctico». Mito.

En un experimento clásico publicado en Medicine & Science in Sports & Exercise, unos voluntarios corrieron 45 minutos en llano y otros cuesta abajo. Correr en llano subió el lactato en sangre, pero no dio agujetas. Correr cuesta abajo dio agujetas sin que subiera el lactato.

El lactato desaparece de la sangre en menos de una hora tras el ejercicio. Las agujetas aparecen 1 o 2 días después y vienen de pequeñas lesiones en el músculo, sobre todo cuando lo frenas al bajar o al bajar un peso. Se reparan solas y el músculo vuelve más fuerte. No hace falta beber agua con azúcar. 🦵

Envíaselo a quien sigue con lo de los cristales.

#longevidad #agujetas #ejercicio #mitoociencia""")

# ---------- Sáb 19 ----------
R("160", "2026-12-19T10:00:00", [
    {"kicker": "Test", "title": "¿Cuánto tardas en caminar <g>400 metros</g>?"},
    {"title": "A buen paso, <g>sin correr</g>", "sub": "Una vuelta a una pista de atletismo."},
    {"title": "Los más lentos: <g>×3–4</g>", "sub": "Más mortalidad en 6 años. 70 a 79 años."},
    {"title": "Hazlo con <g>tus padres</g>", "sub": "Y salid a caminar juntos."}],
"""¿Cuánto tardas en caminar 400 metros? En los mayores es una de las mejores pistas sobre cómo van a envejecer.

En un estudio de los Institutos Nacionales de Salud de EE. UU., publicado en JAMA, cerca de 2.700 personas de 70 a 79 años caminaron 400 metros lo más rápido que podían sin correr. En los 6 años siguientes, el cuarto más lento tuvo de 3 a 4 veces más riesgo de morir que el cuarto más rápido. Quienes no pudieron completar la prueba también tuvieron más mortalidad y más discapacidad.

Es una prueba de cómo están corazón, pulmones y piernas a la vez. Y caminar más rápido se entrena caminando. 🚶

Envíaselo a tus padres y salid a caminar juntos estas fiestas.

#longevidad #caminar #test #envejecimientosaludable""")

R("161", "2026-12-19T18:00:00", [
    {"kicker": "Dato de Navidad", "title": "Nochebuena, el día <g>con más infartos</g>"},
    {"title": "<g>+37%</g> de infartos", "sub": "283.014 infartos en Suecia, 16 años. BMJ."},
    {"title": "El pico: <g>hacia las 22:00</g>", "sub": "Comida, alcohol, estrés y emociones."},
    {"title": "Ante un dolor en el pecho, <g>112</g>", "sub": "Aunque estés en plena cena."}],
"""Nochebuena es el día del año con más infartos. No es un mito.

Un estudio publicado en el BMJ analizó los 283.014 infartos registrados en Suecia durante 16 años. En Nochebuena hubo un 37% más de infartos que en un día normal, con el pico hacia las 10 de la noche. Los mayores de 75 y las personas con diabetes o enfermedad cardíaca fueron los más afectados.

Los autores apuntan a una mezcla de comida copiosa, alcohol, estrés y emociones fuertes. Disfruta la cena, pero no lo dejes todo para una noche. Y si tú o alguien en la mesa nota dolor u opresión en el pecho, no esperes a mañana: llama al 112. ❤️

Envíaselo a quien prepara la cena de Nochebuena.

#longevidad #corazon #nochebuena #navidad""")

# ---------- Dom 20 ----------
R("162", "2026-12-20T10:00:00", [
    {"kicker": MOC, "title": "«El azúcar pone <g>hiperactivos</g> a los niños»"},
    {"title": "<g>Mito</g>", "sub": "16 ensayos a doble ciego. JAMA."},
    {"title": "<g>Sin efecto</g> en la conducta", "sub": "Ni siquiera en niños con TDAH."},
    {"title": "Lo que cambia es <g>la fiesta</g>", "sub": "Y lo que esperan ver los padres."}],
"""«No le des más dulces, que luego no hay quien le pare». Mito.

Un metaanálisis publicado en JAMA reunió 16 ensayos a doble ciego en los que los niños tomaban azúcar o un placebo sin que nadie supiera cuál. El azúcar no cambió su conducta ni su atención, tampoco en niños con TDAH.

Lo que sí cambia: la fiesta, los primos y la emoción. En otro experimento, las madres a las que se les dijo que sus hijos habían tomado azúcar los vieron más hiperactivos, aunque les habían dado placebo. Eso no hace al azúcar inocente: los dulces, con medida, por los dientes y por todo lo demás. 🍭

Envíaselo a quien culpa al roscón de la locura de las fiestas.

#longevidad #azucar #niños #navidad #mitoociencia""")

R("163", "2026-12-20T18:00:00", [
    {"kicker": MOC, "title": "«La edad biológica <g>se puede rejuvenecer</g>»"},
    {"title": "<g>A medias</g>", "sub": "43 hombres sanos, 8 semanas de hábitos."},
    {"title": "<g>−3,2 años</g> frente al control", "sub": "En un reloj epigenético. Estudio piloto."},
    {"title": "Primero, <g>mídela</g>", "sub": "Luego cambia lo que depende de ti."}],
"""¿Se puede rejuvenecer la edad biológica? A medias.

En un estudio piloto publicado en Aging, 43 hombres sanos de 50 a 72 años siguieron 8 semanas un programa de dieta, ejercicio, sueño y relajación, o siguieron igual. Al final, el reloj epigenético de los que cambiaron de hábitos marcaba 3,2 años menos que el del grupo control.

Hay que leerlo con calma: es un estudio pequeño, corto y sin repetir en grupos grandes. Pero va en la misma línea que muchos otros: la edad biológica no es un destino fijo y responde a lo que haces. 🧬

Para cambiarla, primero hay que medirla. Envíaselo a quien ya está pensando en sus propósitos de 2027.

#longevidad #edadbiologica #epigenetica #propositos""")


# Fotos con el motivo abajo: encuadre más bajo para que no lo tape el degradado.
for _k in ("152", "155", "157", "162"):
    P[_k]["imgpos"] = "50% 92%"


def main():
    for n, d in P.items():
        base = ROOT / ("carruseles" if d["type"] == "carousel" else "reels") / n
        base.mkdir(parents=True, exist_ok=True)
        spec = {"type": d["type"], "image": None}
        if d["type"] == "carousel":
            spec["slides"] = d["slides"]
            if (base / "portada.jpg").exists(): spec["image"] = "portada.jpg"
        else:
            spec["beats"] = d["beats"]
            spec["seg"] = 2.0
            spec["outro"] = False
            if d.get("imgpos"): spec["imgpos"] = d["imgpos"]
            if (base / "imagen.jpg").exists(): spec["image"] = "imagen.jpg"
        spec["publish"] = d["date"]
        (base / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
        (base / "caption.txt").write_text(d["caption"].strip() + "\n")
    print(len(P), "piezas")


if __name__ == "__main__":
    main()
