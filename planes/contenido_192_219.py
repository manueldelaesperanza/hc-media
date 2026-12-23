#!/usr/bin/env python3
"""Textos de la quincena 4–17 ene 2027 (carpetas 192–219): vuelta a la rutina, fuerza y mitos de enero.
Línea editorial de las métricas (revisión trimestral del 23 dic):
- Lo que más alcance da: familia y abuelos (119), vino (107), pesas en mujeres (99), pata coja (96),
  AOVE (67), huevos (66), jamón (40). Mitos cotidianos con debate y tests para hacer en familia.
- Lo que no funciona: tests con reloj, marisco, temas técnicos sin gancho.
- Reels de 8 s (4 frases de 2 s).
Los Longevidad Hoy 195 (mar 5) y 209 (mar 12) se hacen aparte con la noticia de esa semana.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CTA = {"kind": "cta"}
P = {}
MOC = "¿Mito o ciencia?"
ABU = "Lo que dice tu abuela"


def R(n, date, beats, caption, imgpos=None):
    P[n] = dict(type="reel", date=date, beats=beats, caption=caption, imgpos=imgpos)


def C(n, date, slides, caption):
    P[n] = dict(type="carousel", date=date, slides=slides + [CTA], caption=caption)


# ---------- Lun 4 ----------
C("192", "2027-01-04T10:00:00", [
    {"kind": "cover", "kicker": "Antes de empezar el año", "title": "4 pruebas para hacerte <g>en casa</g>", "sub": "Sin aparatos y en cinco minutos. Apunta tus resultados y repítelas en abril."},
    {"kind": "text", "kicker": "1 · Equilibrio", "big": "10 s", "title": "a la pata coja", "body": "En 1.702 adultos de 51 a 75 años, quienes no aguantaron 10 segundos tuvieron un 84% más de riesgo de morir en los 7 años siguientes.", "source": "Araujo et al., Br J Sports Med, 2022"},
    {"kind": "text", "kicker": "2 · Fuerza, equilibrio y flexibilidad", "big": "0–10", "title": "sentarte y levantarte del suelo", "body": "Empiezas con 10 puntos y restas uno por cada apoyo. En 4.282 adultos seguidos unos 12 años, sacar de 0 a 4 se asoció con 6 veces más riesgo de muerte cardiovascular que sacar un 10.", "source": "Araújo et al., Eur J Prev Cardiol, 2025"},
    {"kind": "text", "kicker": "3 · Fuerza de piernas", "big": "×2", "title": "levantarte 5 veces de una silla", "body": "Brazos cruzados y lo más rápido que puedas. En una revisión con 28.036 personas, el cuarto más lento tuvo casi el doble de mortalidad que el más rápido.", "source": "Cooper et al., BMJ, 2010"},
    {"kind": "text", "kicker": "4 · Grasa abdominal", "big": "< 0,5", "title": "tu cintura entre tu altura", "body": "Mide la cintura a la altura del ombligo y divídela entre tu altura. Por debajo de 0,5 es lo deseable: la cintura, menos de la mitad de tu altura.", "source": "Ashwell et al., Obes Rev, 2012"},
], """4 pruebas para hacerte en casa antes de empezar el año. Sin aparatos y en cinco minutos.

1. Pata coja 10 segundos: quienes no aguantaron tuvieron un 84% más de riesgo de morir en 7 años (1.702 adultos).
2. Sentarte y levantarte del suelo sin apoyos: de 0 a 10 puntos. Sacar de 0 a 4 se asoció con 6 veces más riesgo de muerte cardiovascular (4.282 adultos).
3. Levantarte 5 veces de una silla con los brazos cruzados: el cuarto más lento tuvo casi el doble de mortalidad (28.036 personas).
4. Tu cintura entre tu altura: por debajo de 0,5 es lo deseable.

Son estudios observacionales: no son un diagnóstico, pero te dicen desde dónde partes. Apunta tus resultados y repítelas en abril. 📋

Guárdalo y hazlas en familia.

#longevidad #test #propositos #fuerza #equilibrio""")

R("193", "2027-01-04T18:00:00", [
    {"kicker": "Enero sin alcohol", "title": "Un mes sin beber, <g>¿sirve de algo?</g>"},
    {"title": "<g>Sí</g>, y se nota en un mes", "sub": "94 bebedores moderados lo probaron."},
    {"title": "Resistencia a la insulina <g>−26%</g>", "sub": "Y bajaron tensión y peso."},
    {"title": "Lo difícil es <g>febrero</g>", "sub": "Beber menos, todo el año."}],
"""Un mes sin alcohol, ¿sirve de algo? Sí.

En un estudio del University College de Londres publicado en BMJ Open, 94 personas que bebían de forma moderada dejaron el alcohol durante un mes y se compararon con 47 que siguieron bebiendo. Quienes lo dejaron redujeron su resistencia a la insulina un 26%, su tensión arterial alrededor de un 6% y su peso un 1,5%, y esos cambios no se explicaban por la dieta ni el ejercicio.

No fue un ensayo aleatorizado, pero el mensaje es claro: el cuerpo responde rápido. La clave es lo que pasa después: beber menos el resto del año. 🍷

¿Te apuntas a enero sin alcohol? Envíaselo a quien brinda contigo.

#longevidad #alcohol #enerosinalcohol #propositos""")

# ---------- Mar 5 ----------
R("194", "2027-01-05T10:00:00", [
    {"kicker": MOC, "title": "«A los 90 <g>ya no se gana músculo</g>»"},
    {"title": "<g>Mito</g>", "sub": "Lo probaron en una residencia."},
    {"title": "8 semanas de pesas: <g>+174% de fuerza</g>", "sub": "Con 90 años de media."},
    {"title": "Nunca es tarde <g>para la fuerza</g>", "sub": "Empieza con supervisión."}],
"""«Con 90 años ya no se gana músculo». Mito.

En un estudio de la Universidad de Tufts publicado en JAMA, 10 residentes de una residencia, de 90 años de media, entrenaron fuerza de piernas con cargas altas durante 8 semanas. Los 9 que terminaron ganaron de media un 174% de fuerza, aumentaron el músculo del muslo y caminaron más rápido.

Nunca es tarde para entrenar fuerza. A cualquier edad, con técnica, progresión y, si hay problemas de salud, con supervisión. 💪

Envíaselo a tus padres o a tus abuelos.

#longevidad #fuerza #abuelos #envejecimientosaludable #mitoociencia""")

# ---------- Mié 6 (Reyes) ----------
R("196", "2027-01-06T10:00:00", [
    {"kicker": "Día de Reyes", "title": "«No le des roscón, <g>que se pone hiperactivo</g>»"},
    {"title": "<g>Mito</g>", "sub": "16 estudios lo comprobaron a ciegas."},
    {"title": "El azúcar <g>no cambió su conducta</g>", "sub": "Ni sabiendo quién lo tomaba."},
    {"title": "Lo que sí cambia: <g>la fiesta</g>", "sub": "Y lo que esperan los padres."}],
"""«No le des más roscón al niño, que se pone hiperactivo». Mito.

Un metaanálisis publicado en JAMA reunió 16 estudios en los que niños tomaban azúcar o un edulcorante sin que ellos, sus padres ni los investigadores supieran cuál. El azúcar no cambió su conducta ni su rendimiento. Los autores no descartan un efecto pequeño en algunos niños, pero no el que solemos ver.

Lo que sí alborota es el contexto: fiestas, regalos, primos y pocas horas de sueño. Y en otros estudios, los padres que creían que su hijo había tomado azúcar lo veían más inquieto. 👑

El azúcar tiene otros motivos para moderarlo, pero este no es uno. Envíaselo a quien vigila el roscón de los niños.

#longevidad #reyes #roscon #mitoociencia #familia""")

R("197", "2027-01-06T18:00:00", [
    {"kicker": "Después de las fiestas", "title": "¿Cuánto <g>se engorda</g> en Navidad?"},
    {"title": "Menos de lo que crees: <g>0,4 kg</g>", "sub": "De media, en 195 adultos."},
    {"title": "El problema: <g>no se pierde</g>", "sub": "Seguía ahí al año siguiente."},
    {"title": "Vuelve a tu rutina <g>mañana</g>", "sub": "Sin dietas de castigo."}],
"""¿Cuánto se engorda en Navidad? Menos de lo que crees, pero se queda.

Un estudio de los Institutos Nacionales de Salud de EE. UU. publicado en el New England Journal of Medicine pesó a 195 adultos antes, durante y después de las fiestas. De media ganaron solo 0,37 kg, muy lejos de los 2 kg que se suelen decir. La mala noticia: ese peso no se perdió en los meses siguientes, y fue la mitad de lo que ganaron en todo el año.

Así que nada de dietas de castigo. Vuelve mañana a tus horarios, a caminar y a la comida de siempre. 🎁

Envíaselo a quien ya ha empezado la operación enero.

#longevidad #navidad #reyes #peso #habitos""")

# ---------- Jue 7 ----------
C("198", "2027-01-07T10:00:00", [
    {"kind": "cover", "kicker": "Para ellas", "title": "Mujeres y pesas: <g>5 razones con datos</g>", "sub": "El reel de «no quiero ponerme enorme» fue de los más vistos del año. Aquí va la segunda parte."},
    {"kind": "text", "kicker": "1 · Más beneficio con menos tiempo", "big": "−19%", "title": "mortalidad en mujeres", "body": "En 412.413 adultos, entrenar fuerza cada semana se asoció con un 19% menos de mortalidad en mujeres y un 11% en hombres.", "source": "Ji et al., JACC, 2024"},
    {"kind": "text", "kicker": "2 · Huesos", "title": "La densidad ósea <g>sube</g>", "body": "En el ensayo LIFTMOR, 101 mujeres posmenopáusicas con osteopenia u osteoporosis entrenaron con cargas altas 2 veces por semana durante 8 meses. Su densidad en la columna mejoró, mientras que en el grupo control bajó, y sin fracturas.", "source": "Watson et al., J Bone Miner Res, 2018"},
    {"kind": "text", "kicker": "3 · Con poco basta", "big": "30–60", "title": "minutos a la semana", "body": "Un metaanálisis de 16 estudios encontró el mayor beneficio con 30 a 60 minutos semanales de fuerza: entre un 10% y un 20% menos de mortalidad.", "source": "Momma et al., Br J Sports Med, 2022"},
    {"kind": "text", "kicker": "4 · No te pondrás enorme", "title": "Ganar mucho músculo <g>lleva años</g>", "body": "Las mujeres ganan músculo en proporción parecida a los hombres, pero mucho menos en cantidad. Lo que sí ganan: fuerza, autonomía y un músculo que a partir de los 40 se pierde si no se trabaja."},
    {"kind": "text", "kicker": "5 · Cómo empezar", "title": "Dos sesiones, <g>cuerpo entero</g>", "body": "Sentadilla, empuje, tirón y bisagra de cadera. Cargas que te dejen a 1–3 repeticiones del fallo, técnica antes que peso y, si tienes osteoporosis, con supervisión."},
], """Mujeres y pesas: 5 razones con datos. El reel de «no quiero levantar pesas, que me pongo enorme» fue de los más vistos del año, así que aquí va la segunda parte.

1. En 412.413 adultos, entrenar fuerza cada semana se asoció con un 19% menos de mortalidad en mujeres y un 11% en hombres.
2. En el ensayo LIFTMOR, mujeres posmenopáusicas con baja densidad ósea mejoraron la densidad de la columna con cargas altas, y sin fracturas.
3. Con 30 a 60 minutos a la semana se ve el mayor beneficio.
4. Ganar mucho músculo lleva años de trabajo buscándolo. Lo que sí ganas es fuerza y autonomía.
5. Dos sesiones de cuerpo entero bastan para empezar.

Si tienes osteoporosis o alguna lesión, empieza con supervisión. 🏋️‍♀️

Guárdalo y envíaselo a tu madre, tu hermana o tu amiga del gimnasio.

#longevidad #mujeresfuertes #fuerza #pesas #menopausia""")

R("199", "2027-01-07T18:00:00", [
    {"kicker": MOC, "title": "«Come cada 3 horas, <g>que activa el metabolismo</g>»"},
    {"title": "<g>Mito</g>", "sub": "Lo compararon con las mismas calorías."},
    {"title": "6 comidas o 3: <g>mismo peso perdido</g>", "sub": "8 semanas, 16 adultos."},
    {"title": "Come <g>las veces que te sienten bien</g>", "sub": "Lo que cuenta es qué y cuánto."}],
"""«Come cada 3 horas, que así se activa el metabolismo». Mito.

En un ensayo de la Universidad de Ottawa publicado en el British Journal of Nutrition, 16 adultos con obesidad siguieron la misma dieta con las mismas calorías durante 8 semanas: unos en 3 comidas al día y otros en 6. Perdieron el mismo peso y la misma grasa.

Es un estudio pequeño, pero coincide con lo que se sabe: cada comida gasta energía en proporción a lo que comes, no a cuántas veces comes. Haz las comidas que mejor te sienten. 🍽️

Envíaselo a quien lleva el táper de media mañana a todas partes.

#longevidad #metabolismo #nutricion #mitoociencia""")

# ---------- Vie 8 ----------
R("200", "2027-01-08T10:00:00", [
    {"kicker": MOC, "title": "«El café <g>deshidrata</g>»"},
    {"title": "<g>Mito</g>", "sub": "Lo compararon con agua, 3 días."},
    {"title": "4 tazas al día <g>hidratan igual</g>", "sub": "50 hombres que tomaban café a diario."},
    {"title": "Cuenta como <g>líquido</g>", "sub": "Con moderación."}],
"""«El café deshidrata». Mito.

En un estudio de la Universidad de Birmingham publicado en PLOS ONE, 50 hombres que tomaban café a diario pasaron 3 días bebiendo 4 tazas de café y otros 3 días bebiendo la misma cantidad de agua. Midieron el agua corporal, la orina y la sangre: no hubo diferencias en la hidratación.

La cafeína solo tiene efecto diurético a dosis muy altas o en quien no está acostumbrado. Para un bebedor habitual, el café cuenta como líquido. Eso sí, mejor sin azúcar y no por la tarde, por el sueño. ☕

Envíaselo a quien te pone un vaso de agua al lado del café.

#longevidad #cafe #hidratacion #mitoociencia""")

R("201", "2027-01-08T18:00:00", [
    {"kicker": MOC, "title": "«Correr <g>destroza las rodillas</g>»"},
    {"title": "<g>Mito</g>", "sub": "17 estudios, 114.829 personas."},
    {"title": "Artrosis: <g>3,5% en corredores</g>", "sub": "Frente al 10,2% de los sedentarios."},
    {"title": "Lo que daña es <g>el exceso</g>", "sub": "En competición, 13,3%."}],
"""«Correr destroza las rodillas». Mito.

Un metaanálisis publicado en el Journal of Orthopaedic & Sports Physical Therapy reunió 17 estudios con 114.829 personas. La artrosis de cadera o rodilla apareció en el 3,5% de los corredores aficionados, frente al 10,2% de los sedentarios. En los corredores de competición, con volúmenes muy altos, subió al 13,3%.

Correr de forma recreativa no se asoció con más artrosis, sino con menos. Lo que cuenta: progresar poco a poco, fortalecer piernas y no correr con dolor. 🏃‍♀️

Envíaselo a quien no corre «por las rodillas».

#longevidad #correr #rodillas #mitoociencia""")

# ---------- Sáb 9 ----------
R("202", "2027-01-09T10:00:00", [
    {"kicker": ABU, "title": "«Lentejas: <g>si quieres las comes…</g>»"},
    {"title": "…y si no, <g>te lo pierdes</g>", "sub": "Las legumbres alargan la vida."},
    {"title": "Cada 20 g al día: <g>−8% de mortalidad</g>", "sub": "En mayores de 70, en 4 países."},
    {"title": "Legumbre, <g>3 o 4 veces por semana</g>", "sub": "De bote también vale."}],
"""«Lentejas: si quieres las comes, y si no, las dejas». Pues mejor comerlas.

En el estudio Food Habits in Later Life, publicado en Asia Pacific Journal of Clinical Nutrition, se siguió durante 7 años a 785 personas de más de 70 años de Japón, Suecia, Grecia y Australia. Las legumbres fueron el único grupo de alimentos que se asoció de forma constante con vivir más: cada 20 g más al día, un 7-8% menos de riesgo de morir.

Es un estudio observacional y pequeño, pero va en la línea de las dietas de los lugares más longevos. Lentejas, garbanzos, alubias o soja, 3 o 4 veces por semana. Las de bote, enjuagadas, también valen. 🥣

Envíaselo a quien apartaba las lentejas del plato.

#longevidad #abuela #legumbres #lentejas #nutricion""")

R("203", "2027-01-09T18:00:00", [
    {"kicker": ABU, "title": "«No leas con poca luz, <g>que te quedas ciego</g>»"},
    {"title": "<g>Mito</g>", "sub": "Cansa la vista, pero no la daña."},
    {"title": "El cansancio <g>se pasa</g>", "sub": "Al descansar o encender la luz."},
    {"title": "Para la vista: <g>pausas y aire libre</g>", "sub": "Y revisiones periódicas."}],
"""«No leas con tan poca luz, que te vas a quedar ciego». Mito.

Dos médicos de la Universidad de Indiana revisaron la evidencia en el BMJ y no encontraron ningún estudio que demuestre que leer con poca luz dañe los ojos de forma permanente. Lo que sí produce es fatiga visual: ojos cansados, secos y algo de dolor de cabeza, que se pasan al descansar.

Para cuidar la vista: buena luz porque es más cómodo, pausas cuando pasas mucho rato de cerca y, en los niños, más tiempo al aire libre. 📖

Envíaselo a quien te encendía la luz cuando leías de pequeño.

#longevidad #abuela #vista #mitoociencia""")

# ---------- Dom 10 ----------
C("204", "2027-01-10T10:00:00", [
    {"kind": "cover", "kicker": "Repaso", "title": "5 mitos que <g>nos creímos en 2026</g>", "sub": "Los que más compartisteis este año, en un solo carrusel. Guárdalo para la próxima comida familiar."},
    {"kind": "text", "kicker": "1 · «Una copa de vino al día es sana»", "title": "<g>Mito</g>", "body": "Un metaanálisis de 107 estudios con 4,8 millones de personas no encontró que beber poco alargue la vida frente a no haber bebido nunca.", "source": "Zhao et al., JAMA Netw Open, 2023"},
    {"kind": "text", "kicker": "2 · «Un huevo al día sube el colesterol»", "title": "<g>Mito</g>", "body": "En 215.618 personas seguidas durante décadas, comer hasta un huevo al día no se asoció con más infartos ni ictus.", "source": "Drouin-Chartier et al., BMJ, 2020"},
    {"kind": "text", "kicker": "3 · «El virgen extra no es para freír»", "title": "<g>Mito</g>", "body": "Al calentar 10 aceites de cocina durante horas, el de oliva virgen extra fue el que menos compuestos dañinos formó.", "source": "De Alzaa et al., Acta Sci Nutr Health, 2018"},
    {"kind": "text", "kicker": "4 · «La leche entera engorda»", "title": "<g>Mito</g>", "body": "En 11 de 16 estudios, quienes tomaban más lácteos enteros tenían menos obesidad. Son observacionales, pero el miedo no se sostiene.", "source": "Kratz et al., Eur J Nutr, 2013"},
    {"kind": "text", "kicker": "5 · «El jamón ibérico es tan sano como el aceite»", "title": "<g>A medias</g>", "body": "Su grasa tiene ácido oleico, pero sigue siendo carne procesada: cada 50 g diarios se asociaron con un 18% más de riesgo de cáncer colorrectal. Para los días señalados.", "source": "IARC, 2015"},
], """5 mitos que nos creímos en 2026, los que más compartisteis este año:

1. «Una copa de vino al día es sana»: mito. 107 estudios y 4,8 millones de personas.
2. «Un huevo al día sube el colesterol»: mito. Hasta uno al día no se asoció con más infartos ni ictus.
3. «El virgen extra no es para freír»: mito. Fue el aceite más estable al calentarlo.
4. «La leche entera engorda»: mito. En 11 de 16 estudios, los lácteos enteros se asociaron con menos obesidad.
5. «El jamón ibérico es tan sano como el aceite»: a medias. Es carne procesada: para los días señalados.

¿Cuál te sorprendió más? Cuéntanoslo en comentarios. 👇

Guárdalo para la próxima comida familiar.

#longevidad #mitoociencia #nutricion #resumen2026""")

R("205", "2027-01-10T18:00:00", [
    {"kicker": MOC, "title": "¿Se recupera el sueño <g>el fin de semana</g>?"},
    {"title": "<g>A medias</g>", "sub": "43.880 suecos, 13 años."},
    {"title": "Dormir poco y recuperar: <g>igual que dormir 7 h</g>", "sub": "En menores de 65 años."},
    {"title": "Lo ideal: <g>7 horas todos los días</g>", "sub": "Recuperar es el plan B."}],
"""¿Se puede recuperar el sueño el fin de semana? A medias.

En un estudio de la Universidad de Estocolmo publicado en el Journal of Sleep Research, se siguió durante 13 años a 43.880 personas en Suecia. En los menores de 65, quienes dormían 5 horas o menos entre semana y todo el fin de semana tuvieron más mortalidad. Pero quienes dormían poco entre semana y recuperaban el fin de semana tuvieron una mortalidad parecida a la de quienes dormían unas 7 horas.

Es observacional y con el sueño contado por los propios participantes. Recuperar parece mejor que nada, pero lo ideal sigue siendo dormir 7 horas cada noche. 😴

Envíaselo a quien vive para la siesta del domingo.

#longevidad #sueno #descanso #mitoociencia""")

# ---------- Lun 11 ----------
R("206", "2027-01-11T10:00:00", [
    {"kicker": "Vuelta al gimnasio", "title": "¿El cardio en ayunas <g>quema más grasa</g>?"},
    {"title": "<g>Mito</g>", "sub": "Lo compararon en 20 mujeres."},
    {"title": "En ayunas o comida: <g>misma grasa perdida</g>", "sub": "4 semanas, mismas calorías."},
    {"title": "Entrena <g>cuando mejor te siente</g>", "sub": "La constancia es lo que cuenta."}],
"""¿El cardio en ayunas quema más grasa? Mito.

En un ensayo publicado en el Journal of the International Society of Sports Nutrition, 20 mujeres hicieron una hora de cardio 3 veces por semana durante 4 semanas, con la misma dieta y las mismas calorías. La mitad entrenaba en ayunas y la otra mitad después de un batido. Las dos perdieron peso y grasa, sin diferencias entre grupos.

Al final cuenta el balance del día, no el momento. Si en ayunas te encuentras bien, adelante; si te mareas o rindes peor, come antes. Lo que marca la diferencia es entrenar a menudo. 🏃

Envíaselo a quien sale a correr sin desayunar «para quemar más».

#longevidad #ayuno #cardio #mitoociencia #gimnasio""")

R("207", "2027-01-11T18:00:00", [
    {"kicker": MOC, "title": "«Con osteoporosis, <g>nada de pesas</g>»"},
    {"title": "<g>Mito</g>", "sub": "Lo probaron con cargas altas."},
    {"title": "8 meses de pesas: <g>más hueso, sin fracturas</g>", "sub": "101 mujeres posmenopáusicas."},
    {"title": "Fuerza, <g>con supervisión</g>", "sub": "Técnica antes que peso."}],
"""«Con osteoporosis, nada de pesas, que te rompes». Mito.

En el ensayo LIFTMOR, publicado en el Journal of Bone and Mineral Research, 101 mujeres posmenopáusicas con osteopenia u osteoporosis entrenaron 30 minutos 2 veces por semana durante 8 meses: sentadilla, peso muerto y press con cargas altas, o ejercicio suave en casa. Con las pesas, la densidad del hueso de la columna mejoró, mientras que en el grupo control bajó. Y no hubo fracturas.

El hueso responde a la carga. Eso sí: técnica, progresión y supervisión de un profesional, sobre todo al principio. 🦴

Envíaselo a tu madre o a quien le han dicho que «tenga cuidado».

#longevidad #osteoporosis #mujeresfuertes #fuerza #menopausia""")

# ---------- Mar 12 ----------
R("208", "2027-01-12T10:00:00", [
    {"kicker": MOC, "title": "«Para tonificar: <g>poco peso, muchas repeticiones</g>»"},
    {"title": "<g>Mito</g>", "sub": "«Tonificar» es ganar músculo."},
    {"title": "Poco o mucho peso: <g>mismo músculo</g>", "sub": "Si llegas cerca del fallo."},
    {"title": "Para más fuerza, <g>más carga</g>", "sub": "Sin miedo a la barra."}],
"""«Para tonificar, poco peso y muchas repeticiones». Mito.

«Tonificar» no existe en fisiología: es ganar algo de músculo y perder algo de grasa. Un metaanálisis publicado en el Journal of Strength and Conditioning Research comparó entrenar con cargas bajas (menos del 60% de tu máximo) y altas. Si las series se acercaban al fallo, el aumento de músculo fue parecido. La fuerza, en cambio, mejoró más con cargas altas.

Así que puedes usar el peso que prefieras, pero las mancuernas de 1 kg con 50 repeticiones se quedan cortas. Para ganar fuerza, sube la carga poco a poco. 💪

Envíaselo a quien siempre coge las mancuernas rosas.

#longevidad #fuerza #mujeresfuertes #gimnasio #mitoociencia""")

# ---------- Mié 13 ----------
C("210", "2027-01-13T10:00:00", [
    {"kind": "cover", "kicker": "Cuesta de enero", "title": "6 hábitos de longevidad <g>que no cuestan nada</g>", "sub": "Sin gimnasio, sin suplementos y sin aparatos. Solo constancia."},
    {"kind": "text", "kicker": "1 · Escaleras", "big": "−24%", "title": "mortalidad", "body": "En 480.479 personas, subir escaleras con regularidad se asoció con un 24% menos de mortalidad y un 39% menos de muerte cardiovascular.", "source": "Paddock et al., ESC Preventive Cardiology, 2024"},
    {"kind": "text", "kicker": "2 · Paseo tras comer", "big": "2 min", "title": "bastan", "body": "En 7 estudios, caminar suave entre 2 y 5 minutos después de comer bajó el pico de azúcar frente a quedarse sentado.", "source": "Buffey et al., Sports Med, 2022"},
    {"kind": "text", "kicker": "3 · Fuerza en casa", "big": "30–60", "title": "minutos a la semana", "body": "Sentadillas, flexiones apoyando las rodillas o una mochila con libros. Con 30 a 60 minutos semanales, entre un 10% y un 20% menos de mortalidad.", "source": "Momma et al., Br J Sports Med, 2022"},
    {"kind": "text", "kicker": "4 · Dormir", "big": "7 h", "title": "cada noche", "body": "Dormir menos de 6 horas se asoció con un 12% más de mortalidad en 1,3 millones de personas. Misma hora de acostarte, también el fin de semana.", "source": "Cappuccio et al., Sleep, 2010"},
    {"kind": "text", "kicker": "5 · Paso ligero", "big": "−24%", "title": "al caminar rápido", "body": "En 50.225 caminantes, ir a paso ligero se asoció con un 24% menos de mortalidad que ir despacio. Puedes hablar, pero no cantar.", "source": "Stamatakis et al., Br J Sports Med, 2018"},
    {"kind": "text", "kicker": "6 · Gente", "big": "+50%", "title": "de supervivencia", "body": "En 148 estudios, quienes tenían relaciones sociales más fuertes tuvieron un 50% más de probabilidad de seguir vivos. Llama a alguien hoy.", "source": "Holt-Lunstad et al., PLoS Med, 2010"},
], """Cuesta de enero: 6 hábitos de longevidad que no cuestan nada.

1. Subir escaleras: un 24% menos de mortalidad en 480.479 personas.
2. Caminar 2 minutos después de comer: baja el pico de azúcar.
3. Fuerza en casa, 30 a 60 minutos a la semana: entre un 10% y un 20% menos de mortalidad.
4. Dormir 7 horas: dormir menos de 6 se asoció con un 12% más de mortalidad.
5. Caminar a paso ligero: un 24% menos de mortalidad que ir despacio.
6. Ver a tu gente: las relaciones fuertes se asociaron con un 50% más de supervivencia.

Son estudios observacionales en su mayoría, pero todos apuntan en la misma dirección. Elige uno y empieza hoy. 🚶

Guárdalo y envíaselo a quien dice que cuidarse es caro.

#longevidad #habitos #cuestadeenero #salud""")

R("211", "2027-01-13T18:00:00", [
    {"kicker": ABU, "title": "«Ponte el gorro, <g>que el calor se va por la cabeza</g>»"},
    {"title": "<g>Mito</g>", "sub": "La cabeza no pierde más que el resto."},
    {"title": "Cada zona <g>pierde según su tamaño</g>", "sub": "La cabeza es en torno a un 10%."},
    {"title": "Abrígate <g>entero</g>", "sub": "El gorro, también."}],
"""«Ponte el gorro, que el calor se va por la cabeza». Mito.

El dato del «40-45% del calor por la cabeza» venía de un viejo experimento militar en el que los voluntarios llevaban trajes de abrigo con la cabeza al descubierto. Dos médicos de la Universidad de Indiana lo revisaron en el BMJ: cualquier parte del cuerpo destapada pierde calor en proporción a su superficie, y la cabeza es en torno a un 10%.

Si sales en pantalón corto y con gorro, vas a tener frío igual. Abrígate entero, y el gorro también, que la cara y las orejas lo agradecen. 🧢

Envíaselo a quien te persigue con el gorro.

#longevidad #abuela #invierno #mitoociencia""")

# ---------- Jue 14 ----------
R("212", "2027-01-14T10:00:00", [
    {"kicker": MOC, "title": "«Las sentadillas profundas <g>son malas para las rodillas</g>»"},
    {"title": "<g>Mito</g>", "sub": "Una revisión de la biomecánica."},
    {"title": "Bajar hondo <g>no aumentó el riesgo</g>", "sub": "Con buena técnica y carga adecuada."},
    {"title": "Baja <g>hasta donde controles</g>", "sub": "Y sube el peso poco a poco."}],
"""«Las sentadillas profundas son malas para las rodillas». Mito.

Una revisión de la Universidad Goethe de Fráncfort, publicada en Sports Medicine, analizó la carga sobre la rodilla y la columna según la profundidad de la sentadilla. Concluyó que la sentadilla profunda no aumenta el riesgo de lesión de tendones, ligamentos ni cartílago. Al contrario: las medias sentadillas con mucho peso pueden cargar más las articulaciones.

La clave es la técnica: baja hasta donde controles el movimiento, con las rodillas siguiendo la línea de los pies, y sube la carga poco a poco. Si tienes una lesión, adáptalo con un profesional. 🦵

Envíaselo a quien hace sentadillas de un palmo.

#longevidad #sentadilla #fuerza #rodillas #mitoociencia""")

R("213", "2027-01-14T18:00:00", [
    {"kicker": "Test", "title": "¿Cuánto tardas en <g>caminar 4 metros</g>?"},
    {"title": "A tu ritmo normal, <g>con cronómetro</g>", "sub": "Desde parado."},
    {"title": "Más de 1 m/s: <g>vida más larga</g>", "sub": "34.485 mayores de 65 años."},
    {"title": "La velocidad <g>se entrena</g>", "sub": "Fuerza de piernas y paseos."}],
"""¿Cuánto tardas en caminar 4 metros a tu ritmo normal? Pruébalo hoy, o pruébalo con tus padres.

En un análisis publicado en JAMA con 34.485 personas mayores de 65 años de 9 estudios, la velocidad al caminar predijo cuánto iban a vivir: cada 0,1 m/s más se asoció con un 12% menos de riesgo de morir. Caminar a 1 metro por segundo o más se asoció con una supervivencia mayor de la esperada para su edad.

Cómo hacerlo: marca 4 metros en el pasillo, empieza parado y camina a tu ritmo de siempre. Si tardas 4 segundos o menos, vas a 1 m/s o más. Si tardas más, la fuerza de piernas y caminar a diario ayudan. 🚶‍♂️

Envíaselo a tus padres y hacedlo juntos.

#longevidad #test #caminar #envejecimientosaludable""")

# ---------- Vie 15 ----------
R("214", "2027-01-15T10:00:00", [
    {"kicker": MOC, "title": "«Una copa <g>me ayuda a dormir</g>»"},
    {"title": "<g>A medias</g>", "sub": "Te duermes antes…"},
    {"title": "…pero <g>duermes peor</g>", "sub": "Más despertares en la segunda mitad."},
    {"title": "Para dormir: <g>la copa, temprano o nada</g>", "sub": "Y la cena, ligera."}],
"""«Una copa me ayuda a dormir». A medias.

Una revisión del London Sleep Centre publicada en Alcoholism: Clinical & Experimental Research analizó todos los estudios sobre alcohol y sueño en personas sanas. A cualquier dosis, el alcohol hace que te duermas antes. Pero en la segunda mitad de la noche hay más despertares, y con dosis moderadas o altas se reduce el sueño REM, el de los sueños.

Por eso te despiertas a las 4 y por la mañana no te sientes descansado. Si bebes, que sea poco y lejos de la hora de dormir. 🍷

Envíaselo a quien se toma «la última para dormir».

#longevidad #sueno #alcohol #mitoociencia""")

R("215", "2027-01-15T18:00:00", [
    {"kicker": MOC, "title": "«Ya es tarde <g>para empezar a hacer ejercicio</g>»"},
    {"title": "<g>Mito</g>", "sub": "315.059 adultos lo desmienten."},
    {"title": "Empezar entre los 40 y los 61: <g>−35% de mortalidad</g>", "sub": "Como si siempre hubieran entrenado."},
    {"title": "El mejor día <g>es hoy</g>", "sub": "Empieza con poco."}],
"""«A mi edad ya es tarde para empezar a hacer ejercicio». Mito.

Investigadores del Instituto Nacional del Cáncer de EE. UU. preguntaron a 315.059 adultos por su actividad física en distintas etapas de su vida y los siguieron durante unos 20 años. Lo publicaron en JAMA Network Open. Quienes habían sido poco activos pero empezaron a moverse entre los 40 y los 61 años tuvieron entre un 32% y un 35% menos de mortalidad, un beneficio parecido al de quienes habían sido activos toda la vida.

Es observacional, pero el mensaje anima: nunca es tarde para empezar. Caminar a paso ligero y dos sesiones de fuerza por semana ya cuentan. 🌱

Envíaselo a quien dice que «eso ya no es para mí».

#longevidad #ejercicio #nuncaestarde #propositos #mitoociencia""")

# ---------- Sáb 16 ----------
C("216", "2027-01-16T10:00:00", [
    {"kind": "cover", "kicker": "En pleno invierno", "title": "Sauna: <g>lo que dice la ciencia</g>", "sub": "Los finlandeses la toman casi a diario. ¿Alarga la vida? Esto es lo que sabemos y lo que no."},
    {"kind": "text", "kicker": "El estudio", "big": "2.315", "title": "hombres seguidos 20 años", "body": "En el estudio de Kuopio, en Finlandia, se preguntó a hombres de 42 a 60 años cuántas veces iban a la sauna por semana y se les siguió unos 20 años.", "source": "Laukkanen et al., JAMA Intern Med, 2015"},
    {"kind": "text", "kicker": "El resultado", "big": "−40%", "title": "mortalidad con 4–7 sesiones", "body": "Frente a una vez por semana, 2 o 3 sesiones se asociaron con un 24% menos de mortalidad, y 4 a 7 sesiones con un 40% menos. La muerte súbita cardiaca bajó un 63%."},
    {"kind": "text", "kicker": "Con perspectiva", "title": "Finlandeses, hombres <g>y observacional</g>", "body": "Solo hombres de una región de Finlandia, donde la sauna es parte de la vida diaria. Quien va más a la sauna puede tener más tiempo, menos estrés o mejor salud de partida."},
    {"kind": "text", "kicker": "Si vas", "title": "Cómo hacerlo <g>con cabeza</g>", "body": "Sesiones de 15 a 20 minutos a unos 80 °C, bebe agua, nada de alcohol y sal si te mareas. Si tienes problemas de corazón o tensión, consúltalo antes con tu médico."},
], """Sauna: lo que dice la ciencia.

En el estudio de Kuopio, en Finlandia, se siguió durante unos 20 años a 2.315 hombres de 42 a 60 años. Frente a quienes iban a la sauna una vez por semana, 2 o 3 sesiones se asociaron con un 24% menos de mortalidad, y 4 a 7 sesiones con un 40% menos. La muerte súbita cardiaca bajó un 63%.

Con perspectiva: eran solo hombres finlandeses, para los que la sauna es parte de la vida diaria, y es un estudio observacional. Quien va mucho a la sauna puede tener otras ventajas de partida.

Si vas: 15 a 20 minutos, agua, nada de alcohol y, si tienes problemas de corazón o tensión, consúltalo antes. 🧖

Guárdalo y envíaselo a tu compañero de sauna.

#longevidad #sauna #corazon #invierno""")

R("217", "2027-01-16T18:00:00", [
    {"kicker": MOC, "title": "«El aceite de oliva engorda, <g>mejor poco</g>»"},
    {"title": "<g>Mito</g>", "sub": "Lo probó un ensayo español."},
    {"title": "Con AOVE sin límite: <g>no engordaron</g>", "sub": "7.447 personas, casi 5 años."},
    {"title": "Riega el plato <g>sin miedo</g>", "sub": "Lo que engorda es lo que acompaña."}],
"""«El aceite de oliva engorda, échale poco». Mito.

En el ensayo PREDIMED, hecho en 11 hospitales españoles con 7.447 personas de 55 a 80 años, un grupo siguió una dieta mediterránea con aceite de oliva virgen extra abundante y sin contar calorías. Lo publicaron en The Lancet Diabetes & Endocrinology. En casi 5 años no ganaron peso frente a la dieta baja en grasa: todos los grupos perdieron algo de peso.

El aceite tiene muchas calorías, sí, pero dentro de una dieta mediterránea no se tradujo en más kilos. Lo que suele engordar es lo que va con él: el pan sin control, los rebozados y los dulces. 🫒

Envíaselo a quien echa el aceite con cuentagotas.

#longevidad #aceitedeoliva #aove #predimed #mitoociencia""")

# ---------- Dom 17 ----------
R("218", "2027-01-17T10:00:00", [
    {"kicker": "Dato", "title": "¿Qué deporte se asocia con <g>vivir más</g>?"},
    {"title": "Raqueta: <g>−47% de mortalidad</g>", "sub": "80.306 adultos británicos."},
    {"title": "Natación −28%, <g>aeróbic −27%</g>", "sub": "Ciclismo −15%."},
    {"title": "El mejor: <g>el que repites</g>", "sub": "Y si es con gente, mejor."}],
"""¿Qué deporte se asocia con vivir más? Te sorprenderá.

En un estudio publicado en el British Journal of Sports Medicine con 80.306 adultos de Inglaterra y Escocia, los deportes de raqueta (tenis, pádel, bádminton) se asociaron con un 47% menos de mortalidad. La natación con un 28% menos, el aeróbic con un 27% y el ciclismo con un 15%. En running y fútbol no hubo una asociación clara.

Es observacional: los que juegan al tenis pueden tener otras ventajas. Pero hay un patrón: los deportes sociales y que se mantienen con los años. El mejor deporte es el que vas a seguir haciendo. 🎾

¿Cuál es el tuyo? Envíaselo a tu pareja de pádel.

#longevidad #padel #tenis #deporte #ejercicio""")

R("219", "2027-01-17T18:00:00", [
    {"kicker": MOC, "title": "¿Cuánto tiempo <g>ganas al dejar de fumar</g>?"},
    {"title": "Mucho, <g>a cualquier edad</g>", "sub": "Lo midieron en 1,5 millones de personas."},
    {"title": "Dejarlo antes de los 40: <g>casi como no haber fumado</g>", "sub": "Recuperas la mayor parte."},
    {"title": "La mitad del beneficio, <g>en 3 años</g>", "sub": "Pide ayuda: funciona mejor."}],
"""¿Cuánto tiempo ganas al dejar de fumar? Mucho, y a cualquier edad.

En un análisis publicado en NEJM Evidence con 1,5 millones de adultos de cuatro países, fumar se asoció con perder 12 o 13 años de vida. Quienes lo dejaron antes de los 40 años tuvieron una supervivencia casi igual a la de quienes nunca habían fumado. Dejarlo a cualquier edad acercó la supervivencia a la de los no fumadores a los 10 años, y cerca de la mitad de ese beneficio llegó en los 3 primeros años.

Con ayuda (tu médico, terapia o medicación) es más probable conseguirlo que solo con fuerza de voluntad. Si fumas, este enero es un buen momento. 🚭

Envíaselo a alguien que quieras que lo deje, con cariño.

#longevidad #dejardefumar #tabaco #propositos""")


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
