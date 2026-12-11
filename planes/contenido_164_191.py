#!/usr/bin/env python3
"""Textos de la quincena 21 dic 2026 – 3 ene 2027 (carpetas 164–191): Navidad, familia y propósitos.
Línea editorial de las métricas (doc https://claude.ai/artifact/L63asoJEe2mrFsKfLH1CLX), ajustada el 11 dic:
- Reels de 8 s (mediana 12 de alcance frente a 4 con 12 s).
- Serie «Lo que dice tu abuela»: el reel de los abuelos llegó a 118 y el del pelo mojado a 28.
- Secuelas de los temas que mejor funcionaron: vino (107), huevos (66), flexiones.
Los Longevidad Hoy 167 (22 dic) y 181 (29 dic) se hacen aparte, con la noticia de esa semana.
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


# ---------- Lun 21 ----------
C("164", "2026-12-21T10:00:00", [
    {"kind": "cover", "kicker": "Para la comida familiar", "title": "5 consejos de tu abuela que <g>la ciencia confirma</g>", "sub": "Llevaba razón más veces de las que crees. Guárdalo y enséñaselo."},
    {"kind": "text", "kicker": "1 · «Cómete la verdura»", "big": "−31%", "title": "mortalidad con 800 g de fruta y verdura al día", "body": "Un metaanálisis de 95 estudios encontró el mayor beneficio con unas 10 raciones diarias de fruta y verdura.", "source": "Aune et al., Int J Epidemiol, 2017"},
    {"kind": "text", "kicker": "2 · «Sal a que te dé el aire»", "big": "2 h", "title": "a la semana en la naturaleza", "body": "En 19.806 personas, pasar al menos 120 minutos semanales en espacios naturales se asoció con mejor salud y bienestar.", "source": "White et al., Sci Rep, 2019"},
    {"kind": "text", "kicker": "3 · «Llama a tu madre»", "big": "+50%", "title": "de supervivencia con buenas relaciones", "body": "Un metaanálisis de 148 estudios con 308.849 personas: quienes tenían relaciones sociales más fuertes tenían un 50% más de probabilidad de seguir vivos.", "source": "Holt-Lunstad et al., PLoS Med, 2010"},
    {"kind": "text", "kicker": "4 · «Ten algo que hacer»", "big": "×2,4", "title": "mortalidad sin propósito en la vida", "body": "En 6.985 adultos de más de 50 años, quienes tenían menos propósito vital tuvieron 2,4 veces más mortalidad.", "source": "Alimujiang et al., JAMA Netw Open, 2019"},
    {"kind": "text", "kicker": "5 · «Vete a dormir, que es tarde»", "big": "+12%", "title": "mortalidad durmiendo poco", "body": "Un metaanálisis de 16 estudios con 1,3 millones de personas: dormir menos de 6 horas se asoció con un 12% más de mortalidad.", "source": "Cappuccio et al., Sleep, 2010"},
], """5 consejos de tu abuela que la ciencia confirma. Para leerlos en voz alta en la comida familiar.

1. «Cómete la verdura»: 800 g de fruta y verdura al día se asociaron con un 31% menos de mortalidad (95 estudios).
2. «Sal a que te dé el aire»: 2 horas a la semana en la naturaleza se asociaron con mejor salud.
3. «Llama a tu madre»: las relaciones sociales fuertes se asociaron con un 50% más de supervivencia (148 estudios).
4. «Ten algo que hacer»: tener menos propósito en la vida se asoció con 2,4 veces más mortalidad.
5. «Vete a dormir, que es tarde»: dormir menos de 6 horas se asoció con un 12% más de mortalidad.

Son estudios observacionales: muestran asociaciones, no causas. Pero la abuela iba bien encaminada. 👵

Guárdalo y envíaselo a tu abuela, o a quien siempre te dice estas cosas.

#longevidad #abuela #navidad #familia #habitos""")

R("165", "2026-12-21T18:00:00", [
    {"kicker": MOC, "title": "«Una copita, <g>que quita el frío</g>»"},
    {"title": "<g>Mito</g>", "sub": "El alcohol abre los vasos de la piel."},
    {"title": "Notas calor, <g>pierdes calor</g>", "sub": "Y baja la temperatura del cuerpo."},
    {"title": "Para el frío, <g>abrigo y caldo</g>", "sub": "La copa, dentro y sentado."}],
"""«Tómate una copita, que quita el frío». Mito.

El alcohol dilata los vasos sanguíneos de la piel. Por eso notas calor en la cara y las manos. Pero ese calor sale del interior del cuerpo y se pierde hacia fuera, así que la temperatura central baja. Además, el alcohol frena el tiritón, que es la forma que tiene el cuerpo de producir calor. Por eso beber en la calle con frío aumenta el riesgo de hipotermia.

Para el frío: abrigo, gorro y algo caliente sin alcohol. Y si hay copa, mejor a cubierto. 🧣

Envíaselo a quien saca la botella cuando hace frío.

#longevidad #alcohol #invierno #mitoociencia""")

# ---------- Mar 22 ----------
R("166", "2026-12-22T10:00:00", [
    {"kicker": "Test", "title": "¿Aguantas <g>10 segundos</g> a la pata coja?"},
    {"title": "Un pie detrás del otro, <g>brazos abajo</g>", "sub": "Mirada al frente, sin apoyarte."},
    {"title": "Si no aguantas: <g>+84% de mortalidad</g>", "sub": "1.702 adultos de 51 a 75 años."},
    {"title": "El equilibrio <g>se entrena</g>", "sub": "Lávate los dientes a la pata coja."}],
"""¿Aguantas 10 segundos a la pata coja? Pruébalo ahora.

Apoya el empeine de un pie detrás de la otra pierna, brazos a los lados y mirada al frente. En un estudio publicado en el British Journal of Sports Medicine, 1.702 adultos de 51 a 75 años hicieron esta prueba. Uno de cada cinco no aguantó 10 segundos, y en los 7 años siguientes tuvieron un 84% más de riesgo de morir que quienes sí aguantaron, teniendo en cuenta edad, sexo y otras enfermedades.

El equilibrio se pierde con la edad, pero se entrena: lávate los dientes a la pata coja, un minuto con cada pie. 🦩

Hazlo con tus padres en estas fiestas y envíaselo.

#longevidad #test #equilibrio #envejecimientosaludable""")

# ---------- Mié 23 ----------
R("168", "2026-12-23T10:00:00", [
    {"kicker": ABU, "title": "«Espera 2 horas <g>para bañarte</g>»"},
    {"title": "<g>Mito</g>", "sub": "La Cruz Roja revisó las pruebas."},
    {"title": "<g>Ningún caso</g> documentado", "sub": "De ahogamiento por nadar tras comer."},
    {"title": "Lo que sí pesa: <g>el alcohol</g>", "sub": "Y nadar solo o sin vigilancia."}],
"""«No te bañes, que acabas de comer. Espera dos horas». Mito.

El Consejo Científico de la Cruz Roja Americana revisó las pruebas y no encontró ningún caso documentado de ahogamiento causado por nadar después de comer. Puede que con el estómago lleno te notes más pesado, pero no hay corte de digestión que te haga ahogarte.

Lo que sí aumenta el riesgo en el agua: el alcohol, nadar solo y los niños sin vigilancia. Eso sí que merece la advertencia. 🏊

Envíaselo a quien se pasó la infancia esperando en la toalla.

#longevidad #abuela #mitoociencia #verano""")

R("169", "2026-12-23T18:00:00", [
    {"kicker": ABU, "title": "«Deja de crujirte los dedos, <g>que te dará artrosis</g>»"},
    {"title": "<g>Mito</g>", "sub": "215 personas, sin diferencias."},
    {"title": "Un médico lo probó <g>60 años</g>", "sub": "Solo con una mano. Ninguna con artrosis."},
    {"title": "El chasquido es <g>gas</g>", "sub": "Una burbuja en la articulación."}],
"""«Deja de crujirte los dedos, que te va a dar artrosis». Mito.

Un estudio publicado en el Journal of the American Board of Family Medicine comparó a 215 personas: quienes se crujían los nudillos no tenían más artrosis en las manos que quienes no lo hacían. Y un médico estadounidense hizo su propio experimento: se crujió los dedos de una sola mano al menos dos veces al día durante 60 años. Ninguna de las dos manos tenía artrosis. Le dieron un premio Ig Nobel.

El chasquido es una burbuja de gas que se forma en el líquido de la articulación. Molesta al de al lado, pero no daña. 🤞

Envíaselo a quien no para de crujirse los dedos.

#longevidad #abuela #articulaciones #mitoociencia""")

# ---------- Jue 24 · Nochebuena ----------
R("170", "2026-12-24T10:00:00", [
    {"kicker": ABU, "title": "«Tómate un caldo, <g>que cura el resfriado</g>»"},
    {"title": "<g>A medias</g>", "sub": "No lo cura, pero algo ayuda."},
    {"title": "<g>Descongestiona</g> más que el agua", "sub": "Y en el laboratorio frenó la inflamación."},
    {"title": "Caldo, sí. <g>Milagros, no</g>", "sub": "Hidrata, calienta y sienta bien."}],
"""«Tómate un caldo de pollo, que cura el resfriado». A medias.

No lo cura, pero tiene algo. En un estudio de la revista Chest, la sopa de pollo caliente aceleró la salida de la mucosidad nasal más que el agua caliente. Y en otro, también en Chest, el caldo frenó en el laboratorio el movimiento de los glóbulos blancos que inflaman la nariz y la garganta. Eso último es en un tubo de ensayo, no en personas.

Lo seguro: hidrata, calienta, se toma bien sin hambre y lo hace alguien que te cuida. Que no es poco. 🍲

Envíaselo a quien tiene la olla puesta desde esta mañana.

#longevidad #abuela #resfriado #navidad #mitoociencia""")

R("171", "2026-12-24T18:00:00", [
    {"kicker": MOC, "title": "«Cenar tarde <g>engorda más</g>»"},
    {"title": "<g>A medias</g>", "sub": "420 personas, 20 semanas, en Murcia."},
    {"title": "Comer después de las 15:00: <g>2,2 kg menos</g>", "sub": "Con la misma dieta y las mismas calorías."},
    {"title": "Esta noche, disfruta. <g>Mañana, pronto</g>", "sub": "El horario cuenta los días normales."}],
"""«Cenar tarde engorda». A medias, y el estudio es español.

Investigadores de la Universidad de Murcia siguieron 20 semanas a 420 personas en un programa para adelgazar. Lo publicaron en el International Journal of Obesity. Quienes comían antes de las 3 de la tarde perdieron 9,9 kg; quienes comían más tarde, 7,7 kg. Con dietas, calorías, ejercicio y sueño parecidos.

No significa que una cena de Nochebuena te vaya a engordar. Pero el reloj cuenta: los días normales, comer y cenar algo antes ayuda. Esta noche, disfruta. 🎄

Envíaselo a quien cena a las once todos los días.

#longevidad #nochebuena #nutricion #mitoociencia""")

# ---------- Vie 25 · Navidad ----------
C("172", "2026-12-25T10:00:00", [
    {"kind": "cover", "kicker": "Para hoy", "title": "Resaca: <g>lo que funciona</g> y lo que no", "sub": "Lo que dice la ciencia, para hoy y para Nochevieja. Guárdalo."},
    {"kind": "text", "kicker": "Lo que no funciona", "big": "0", "title": "remedios con pruebas sólidas", "body": "Una revisión del BMJ analizó 15 ensayos con 8 remedios distintos contra la resaca. Ninguno tuvo pruebas convincentes.", "source": "Pittler et al., BMJ, 2005"},
    {"kind": "text", "kicker": "Lo que sí cuenta 1", "title": "Bebidas <g>claras</g> mejor que oscuras", "body": "En 95 voluntarios, el bourbon dio más resaca que el vodka con el mismo alcohol en sangre. Las bebidas oscuras tienen hasta 37 veces más congéneres.", "source": "Rohsenow et al., Alcohol Clin Exp Res, 2010"},
    {"kind": "text", "kicker": "Lo que sí cuenta 2", "title": "Agua entre copas y <g>comer antes</g>", "body": "El alcohol deshidrata y se absorbe más deprisa con el estómago vacío. Un vaso de agua por copa y cenar antes de brindar ayudan."},
    {"kind": "text", "kicker": "Ojo con esto", "title": "Paracetamol <g>con alcohol, no</g>", "body": "Juntos cargan el hígado. Si necesitas algo para el dolor de cabeza, consulta en la farmacia. Y la «copa para la resaca» solo la retrasa."},
    {"kind": "text", "kicker": "Lo único seguro", "title": "Beber <g>menos</g>", "body": "La resaca depende sobre todo de cuánto bebes. Dormir y el tiempo hacen el resto."},
], """Resaca: lo que funciona y lo que no, según la ciencia.

❌ Remedios milagro: una revisión del BMJ analizó 15 ensayos con 8 remedios distintos. Ninguno tuvo pruebas convincentes.
✅ Bebidas claras mejor que oscuras: con el mismo alcohol en sangre, el bourbon dio más resaca que el vodka en 95 voluntarios.
✅ Un vaso de agua por copa y cenar antes de brindar.
⚠️ Paracetamol y alcohol, no: juntos cargan el hígado.
✅ Lo único seguro: beber menos. Dormir y el tiempo hacen el resto.

Guárdalo para Nochevieja y envíaselo a quien hoy no se levanta de la cama. 🥂

#longevidad #resaca #navidad #alcohol""")

R("173", "2026-12-25T18:00:00", [
    {"kicker": MOC, "title": "«Cerveza antes que vino, <g>¿mejor resaca?</g>»"},
    {"title": "<g>Mito</g>", "sub": "90 voluntarios, ensayo en el Am J Clin Nutr."},
    {"title": "El orden <g>no cambió</g> la resaca", "sub": "Lo que cuenta es cuánto bebes."},
    {"title": "Mezclar no es el problema: <g>la cantidad sí</g>", "sub": "Y vomitar fue la mejor pista."}],
"""«Cerveza antes que vino, nunca te ha de dar mal camino». ¿Mito o ciencia? Mito.

En un ensayo de la Universidad de Witten/Herdecke publicado en el American Journal of Clinical Nutrition, 90 voluntarios bebieron cerveza y luego vino, vino y luego cerveza, o solo una de las dos, hasta un nivel alto de alcohol en sangre. Una semana después, cambiaron el orden. La resaca fue igual en todos los casos.

Lo que mejor la predijo fue sentirse borracho y haber vomitado. Es decir: la cantidad, no el orden ni las mezclas. 🍻

Envíaselo a quien sigue el refrán al pie de la letra.

#longevidad #resaca #navidad #mitoociencia""")

# ---------- Sáb 26 ----------
R("174", "2026-12-26T10:00:00", [
    {"kicker": MOC, "title": "«Una copa de vino al día <g>es buena para el corazón</g>»"},
    {"title": "<g>Mito</g>", "sub": "107 estudios, 4,8 millones de personas."},
    {"title": "Beber poco <g>no alargó la vida</g>", "sub": "Frente a quien nunca bebió."},
    {"title": "Si bebes, <g>que sea poco</g>", "sub": "Pero no por salud."}],
"""«Una copa de vino al día es buena para el corazón». Mito.

Lo dijimos hace unas semanas y fue de lo que más os interesó, así que vamos con los datos más completos. Un metaanálisis publicado en JAMA Network Open reunió 107 estudios con 4,8 millones de personas. Al comparar con quienes nunca habían bebido, beber poco (menos de 25 g de alcohol al día, unas dos copas) no se asoció con una vida más larga.

El supuesto beneficio salía de comparar con «no bebedores» que en muchos casos habían dejado el alcohol por estar enfermos. Si te gusta el vino, que sea poco y con comida. Pero no lo bebas por salud. 🍷

Envíaselo a quien brinda «por la salud».

#longevidad #vino #alcohol #mitoociencia""")

R("175", "2026-12-26T18:00:00", [
    {"kicker": ABU, "title": "«Si te tragas el chicle, <g>se queda 7 años</g>»"},
    {"title": "<g>Mito</g>", "sub": "No se digiere, pero sale."},
    {"title": "En <g>unos días</g>, como todo", "sub": "Pasa por el intestino sin más."},
    {"title": "Solo da problemas <g>tragando muchísimos</g>", "sub": "Casos de niños que se los tragaban a diario."}],
"""«Si te tragas el chicle, se te queda pegado 7 años en el estómago». Mito.

La goma del chicle no se digiere, es verdad. Pero el intestino la empuja como al resto de lo que no digerimos y sale en unos días. Los problemas descritos en la revista Pediatrics fueron casos de niños que se tragaban muchos chicles a diario, a veces junto con monedas o semillas, y se les formó un tapón.

Así que si a tu sobrino se le escapa uno, tranquilidad. Si se los traga todos, ya es otra historia. 🍬

Envíaselo a quien todavía cree que el suyo sigue dentro.

#longevidad #abuela #mitoociencia #navidad""")

# ---------- Dom 27 ----------
R("176", "2026-12-27T10:00:00", [
    {"kicker": "Test", "title": "¿Te sientas en el suelo y te levantas <g>sin manos</g>?"},
    {"title": "Empiezas con <g>10 puntos</g>", "sub": "Restas 1 por cada apoyo: mano, rodilla…"},
    {"title": "Menos de 4: <g>de 5 a 6 veces más mortalidad</g>", "sub": "2.002 adultos de 51 a 80 años."},
    {"title": "Cada punto, <g>−21%</g>", "sub": "Fuerza, equilibrio y flexibilidad."}],
"""¿Puedes sentarte en el suelo y levantarte sin apoyar las manos? Pruébalo en el salón.

Es el test de sentarse y levantarse, de un cardiólogo brasileño. Empiezas con 10 puntos: 5 para bajar y 5 para subir. Restas uno por cada apoyo (mano, rodilla, antebrazo…). En 2.002 adultos de 51 a 80 años, publicado en el European Journal of Preventive Cardiology, quienes sacaron entre 0 y 3 puntos tuvieron de 5 a 6 veces más mortalidad en 6 años que quienes sacaron de 8 a 10. Cada punto más se asoció con un 21% menos.

Mide fuerza, equilibrio y flexibilidad a la vez. Y las tres se entrenan. 🧘

Hacedlo en familia y envíaselo a tus padres.

#longevidad #test #fuerza #envejecimientosaludable""")

R("177", "2026-12-27T18:00:00", [
    {"kicker": MOC, "title": "«Hay que beber <g>2 litros de agua</g> al día»"},
    {"title": "<g>Mito</g>", "sub": "5.604 personas de 23 países. Science."},
    {"title": "Depende de ti, <g>y mucha viene de la comida</g>", "sub": "Fruta, verdura, sopas, café…"},
    {"title": "Bebe <g>cuando tengas sed</g>", "sub": "Y más con calor o ejercicio."}],
"""«Hay que beber dos litros de agua al día». Mito.

Un estudio publicado en Science midió con agua marcada cuánta agua renueva realmente el cuerpo de 5.604 personas de 23 países. La cantidad cambia muchísimo según el tamaño, la edad, el clima y la actividad. Y una buena parte del agua que necesitamos llega con la comida: fruta, verdura, sopas, leche, café… Los autores concluyen que la regla de los 8 vasos no tiene base.

Si estás sano: bebe cuando tengas sed, y algo más con calor, ejercicio o fiebre. La orina clara es buena pista. 💧

Envíaselo a quien va con la botella de dos litros a todas partes.

#longevidad #agua #mitoociencia #hidratacion""")

# ---------- Lun 28 ----------
C("178", "2026-12-28T10:00:00", [
    {"kind": "cover", "kicker": "Propósitos 2027", "title": "5 hábitos que suman <g>más de 12 años de vida</g>", "sub": "Los de la ciencia, no los del gimnasio de enero. Guárdalo."},
    {"kind": "text", "kicker": "El estudio", "big": "+14", "title": "años para ellas, +12,2 para ellos", "body": "En 123.219 adultos seguidos hasta 34 años, quienes a los 50 cumplían los 5 hábitos vivían de media 14 años más (mujeres) y 12,2 años más (hombres).", "source": "Li et al., Circulation, 2018"},
    {"kind": "text", "kicker": "Hábito 1 y 2", "title": "No fumar y <g>moverte 30 minutos al día</g>", "body": "Dejar el tabaco es lo que más suma. Y media hora diaria de ejercicio moderado o intenso: caminar rápido cuenta."},
    {"kind": "text", "kicker": "Hábito 3", "title": "Comer <g>bien</g>", "body": "Verdura, fruta, legumbres, frutos secos, cereales integrales y aceite de oliva. Menos carne roja, procesados y azúcar."},
    {"kind": "text", "kicker": "Hábito 4 y 5", "title": "Peso saludable y <g>alcohol, poco o nada</g>", "body": "En el estudio, el peso saludable era un índice de masa corporal de 18,5 a 24,9. Y hoy sabemos que con el alcohol, cuanto menos, mejor."},
    {"kind": "text", "kicker": "El truco", "title": "Elige <g>uno</g> y empieza el lunes", "body": "No los cinco a la vez. Uno bien hecho durante dos meses vale más que cinco que dejas en febrero."},
], """5 hábitos que suman más de 12 años de vida. Para los propósitos de 2027.

En un estudio de la Universidad de Harvard publicado en Circulation, se siguió a 123.219 adultos hasta 34 años. Quienes a los 50 cumplían estos 5 hábitos vivían de media 14 años más las mujeres y 12,2 años más los hombres:

1. No fumar
2. Moverte al menos 30 minutos al día
3. Comer bien (verdura, fruta, legumbres, frutos secos, aceite de oliva)
4. Mantener un peso saludable
5. Alcohol, poco o nada

El truco: elige uno y empieza el lunes. Uno bien hecho durante dos meses vale más que cinco abandonados en febrero. 🎯

Guárdalo y envíaselo a quien va a hacer la lista de propósitos.

#longevidad #propositos #habitos #2027""")

R("179", "2026-12-28T18:00:00", [
    {"kicker": MOC, "title": "«Para quitar tripa, <g>abdominales</g>»"},
    {"title": "<g>Mito</g>", "sub": "Ensayo de 6 semanas, J Strength Cond Res."},
    {"title": "La grasa de la tripa <g>no bajó</g>", "sub": "Con 7 ejercicios de abdomen, 5 días a la semana."},
    {"title": "Lo que funciona: <g>todo el cuerpo y la dieta</g>", "sub": "La grasa no se quema por zonas."}],
"""«Para quitar tripa, abdominales». Mito.

En un ensayo publicado en el Journal of Strength and Conditioning Research, 24 adultos hicieron 7 ejercicios de abdomen 5 días a la semana durante 6 semanas, o nada. Ganaron resistencia en el abdomen, pero la grasa de la tripa, el perímetro de cintura y el pliegue abdominal no cambiaron frente al grupo control.

La grasa no se quema por zonas. Para bajar la tripa: comer mejor, moverte más y entrenar todo el cuerpo, sobre todo piernas y espalda, que son los músculos grandes. Los abdominales, para la espalda y la postura. 💪

Envíaselo a quien ya tiene el plan de 100 abdominales para enero.

#longevidad #abdominales #fuerza #propositos #mitoociencia""")

# ---------- Mar 29 ----------
R("180", "2026-12-29T10:00:00", [
    {"kicker": ABU, "title": "«Come espinacas, <g>que tienen mucho hierro</g>»"},
    {"title": "<g>A medias</g>", "sub": "Tienen hierro, pero se absorbe poco."},
    {"title": "Los <g>oxalatos</g> lo atrapan", "sub": "Como a casi todo el hierro vegetal."},
    {"title": "Truco: <g>con vitamina C</g>", "sub": "Un chorro de limón o pimiento crudo."}],
"""«Cómete las espinacas, que tienen mucho hierro, como Popeye». A medias.

Las espinacas tienen hierro, en cantidad parecida a otras verduras de hoja. El problema es que el cuerpo absorbe muy poco: llevan oxalatos que lo atrapan, y el hierro de los vegetales se aprovecha bastante peor que el de la carne, el pescado o el marisco.

Eso no las hace malas: tienen fibra, folatos, vitamina K y potasio. Y hay un truco para el hierro vegetal: acompañarlo de vitamina C, por ejemplo un chorro de limón, pimiento crudo o una naranja de postre. 🥬

Envíaselo a quien te obligaba a comerte las espinacas.

#longevidad #abuela #espinacas #nutricion #mitoociencia""")

# ---------- Mié 30 ----------
R("182", "2026-12-30T10:00:00", [
    {"kicker": MOC, "title": "«Un huevo al día <g>es demasiado</g>»"},
    {"title": "<g>Mito</g>", "sub": "215.618 personas y un metaanálisis de 1,7 millones."},
    {"title": "Un huevo al día: <g>sin más riesgo</g>", "sub": "De infarto ni ictus. BMJ."},
    {"title": "Ojo con <g>lo que los acompaña</g>", "sub": "Bacon, embutido y pan blanco."}],
"""«Un huevo al día es demasiado, que sube el colesterol». Mito.

Fue uno de los temas que más os interesó, así que va la segunda parte. Un estudio de la Universidad de Harvard publicado en el BMJ siguió a 215.618 personas durante décadas y lo juntó con un metaanálisis de 1,7 millones. Comer hasta un huevo al día no se asoció con más infartos ni ictus.

El huevo tiene colesterol, pero en la mayoría de la gente el colesterol de la dieta mueve poco el de la sangre. Lo que suele hacer daño es lo que viene con él: bacon, embutido, pan blanco y frituras. Si tienes diabetes o el colesterol alto, sigue lo que te diga tu médico. 🍳

Envíaselo a quien cuenta los huevos de la semana.

#longevidad #huevos #colesterol #mitoociencia""")

R("183", "2026-12-30T18:00:00", [
    {"kicker": "Test", "title": "¿Cuántas <g>flexiones</g> seguidas haces?"},
    {"title": "Más de 40: <g>−96%</g>", "sub": "De infartos frente a menos de 10."},
    {"title": "1.104 bomberos, <g>10 años</g>", "sub": "JAMA Network Open, 2019."},
    {"title": "Empieza <g>apoyando las rodillas</g>", "sub": "Y suma una más cada semana."}],
"""¿Cuántas flexiones seguidas puedes hacer? Cuéntalas hoy.

En un estudio de la Universidad de Harvard publicado en JAMA Network Open, se siguió durante 10 años a 1.104 bomberos. Quienes hacían más de 40 flexiones seguidas tuvieron un 96% menos de infartos y enfermedad cardiovascular que quienes hacían menos de 10. Con cada tramo de 10 flexiones más, el riesgo bajaba.

Eran hombres de mediana edad y el estudio es observacional, pero la prueba es gratis y te dice mucho. Si no llegas a 10: empieza con las rodillas apoyadas o con las manos en una mesa y suma una cada semana. 💪

Envíaselo a quien dice que está en forma.

#longevidad #test #flexiones #fuerza #corazon""")

# ---------- Jue 31 · Nochevieja ----------
R("184", "2026-12-31T10:00:00", [
    {"kicker": "Propósitos 2027", "title": "Escribe tu propósito <g>en positivo</g>"},
    {"title": "«Dejar de…»: <g>47%</g> lo logró", "sub": "1.066 personas seguidas todo 2018."},
    {"title": "«Empezar a…»: <g>59%</g>", "sub": "Lo mismo, dicho en positivo."},
    {"title": "No «dejar el azúcar»: <g>«fruta de postre»</g>", "sub": "Cambia una palabra."}],
"""¿Tu propósito empieza por «dejar de…»? Cámbialo.

En un experimento de la Universidad de Estocolmo publicado en PLOS ONE, 1.066 personas hicieron sus propósitos de año nuevo y se les siguió todo el año. De quienes los formularon en positivo («empezar a…», «añadir…»), lo consiguió el 59%. De quienes los formularon como algo que evitar («dejar de…», «no…»), el 47%.

Así que no «dejar el azúcar», sino «fruta de postre». No «no estar en el sofá», sino «caminar 20 minutos después de cenar». Una palabra cambia el resultado. ✍️

¿Cuál es el tuyo? Escríbelo aquí 👇 y envíaselo a quien hace la lista esta noche.

#longevidad #propositos #nochevieja #habitos""")

R("185", "2026-12-31T18:00:00", [
    {"kicker": MOC, "title": "«Estira antes de correr, <g>que te lesionas</g>»"},
    {"title": "<g>Mito</g>", "sub": "1.538 reclutas, 12 semanas."},
    {"title": "Estirar <g>no evitó lesiones</g>", "sub": "Med Sci Sports Exerc, 2000."},
    {"title": "Mejor: <g>calentar moviéndote</g>", "sub": "5 minutos de trote suave."}],
"""«Estira antes de correr, que te vas a lesionar». Mito.

En un ensayo publicado en Medicine & Science in Sports & Exercise, 1.538 reclutas del ejército australiano hicieron 12 semanas de entrenamiento: la mitad estiraba antes de cada sesión y la otra mitad no. Las lesiones fueron prácticamente las mismas en los dos grupos.

Lo que sí prepara el cuerpo es calentar en movimiento: 5 minutos de trote suave, subir rodillas, círculos de brazos. Los estiramientos, si te gustan, mejor después. 🏃

Para tu primera carrera de 2027. Envíaselo a quien estira 15 minutos y corre 10.

#longevidad #correr #propositos #mitoociencia""")

# ---------- Vie 1 ene ----------
C("186", "2027-01-01T10:00:00", [
    {"kind": "cover", "kicker": "Año nuevo", "title": "Tu primera semana: <g>7 días, 7 hábitos</g>", "sub": "Pequeños, con estudios detrás. Guárdalo y empieza hoy."},
    {"kind": "text", "kicker": "Días 1 y 2", "title": "Camina <g>después de cenar</g> y suma pasos", "body": "Día 1: 10 minutos de paseo tras la cena; bajar el azúcar después de comer ya es un buen motivo. Día 2: unos 2.000 pasos más que ayer."},
    {"kind": "text", "kicker": "Días 3 y 4", "title": "Fuerza en casa y <g>hora de dormir</g>", "body": "Día 3: 20 minutos de fuerza con una silla y una mochila. Día 4: pon una alarma para irte a la cama, no solo para levantarte."},
    {"kind": "text", "kicker": "Días 5 y 6", "title": "Verdura <g>en cada comida</g> y una llamada", "body": "Día 5: algo verde en comida y cena. Día 6: llama a alguien a quien hace tiempo que no ves."},
    {"kind": "text", "kicker": "Día 7", "title": "Elige <g>el que más te ha gustado</g>", "body": "Y repítelo la semana que viene. Uno solo. Los demás ya llegarán."},
    {"kind": "text", "kicker": "Paciencia", "big": "66", "title": "días tarda de media un hábito", "body": "En un estudio del University College de Londres, los hábitos tardaron de 18 a 254 días en volverse automáticos. Saltarte un día no lo estropea.", "source": "Lally et al., Eur J Soc Psychol, 2010"},
], """Tu primera semana del año: 7 días, 7 hábitos pequeños.

Día 1: 10 minutos de paseo después de cenar.
Día 2: unos 2.000 pasos más que ayer.
Día 3: 20 minutos de fuerza en casa con una silla y una mochila.
Día 4: alarma para irte a la cama, no solo para levantarte.
Día 5: algo verde en cada comida.
Día 6: llama a alguien a quien hace tiempo que no ves.
Día 7: elige el que más te ha gustado y repítelo la semana que viene.

Paciencia: en un estudio del University College de Londres, un hábito tardó de media 66 días en volverse automático. Y saltarse un día no lo estropeó. 🗓️

Feliz 2027. Guárdalo y envíaselo a quien empieza el año contigo.

#longevidad #propositos #habitos #añonuevo""")

R("187", "2027-01-01T18:00:00", [
    {"kicker": "Año nuevo", "title": "Hoy es <g>el mejor día</g> para empezar"},
    {"title": "El «efecto <g>borrón y cuenta nueva</g>»", "sub": "Management Science, 2014."},
    {"title": "Más gimnasio <g>tras año nuevo</g>", "sub": "Y tras lunes, cumpleaños y meses."},
    {"title": "Aprovéchalo: <g>elige uno</g>", "sub": "Y apúntate la fecha."}],
"""Hoy es, literalmente, el mejor día del año para empezar.

Investigadores de la Universidad de Pensilvania lo llamaron el «efecto borrón y cuenta nueva». En un estudio publicado en Management Science, vieron que las visitas al gimnasio y las búsquedas de «dieta» suben justo después de año nuevo, y también al empezar la semana, el mes o tras un cumpleaños. Esas fechas nos hacen sentir que empezamos de cero.

Aprovecha el empujón: elige un solo hábito, apúntate la fecha de hoy y, cuando flojees, el lunes es tu siguiente «hoy». 🗓️

Envíaselo a quien dice que empezará el lunes.

#longevidad #propositos #añonuevo #habitos""")

# ---------- Sáb 2 ene ----------
R("188", "2027-01-02T10:00:00", [
    {"kicker": "Truco con ciencia", "title": "Camina <g>2 minutos</g> después de comer"},
    {"title": "Baja el <g>azúcar en sangre</g>", "sub": "Revisión de 7 estudios. Sports Medicine."},
    {"title": "Incluso <g>de pie</g> ayuda algo", "sub": "Caminar ayuda más."},
    {"title": "Hoy, <g>paseo de sobremesa</g>", "sub": "Aunque sea por el pasillo."}],
"""Después de comer, 2 minutos andando. Aunque sea por el pasillo.

Una revisión de 7 estudios publicada en Sports Medicine comparó qué pasa con el azúcar en sangre si después de comer te quedas sentado, te pones de pie o caminas un poco. Caminar de forma suave entre 2 y 5 minutos ya bajó el pico de azúcar frente a quedarse sentado. Estar de pie ayudó algo menos.

Es el ejercicio más fácil del año: paseo de sobremesa, recoger la mesa andando o bajar a por el pan. Tus picos de azúcar lo notan. 🚶

Envíaselo a quien se queda dormido en el sofá después de comer.

#longevidad #caminar #glucosa #habitos""")

R("189", "2027-01-02T18:00:00", [
    {"kicker": "Test", "title": "¿Caminas <g>rápido o despacio</g>?"},
    {"title": "Paso ligero: <g>−24%</g> de mortalidad", "sub": "Frente a caminar despacio."},
    {"title": "50.225 caminantes, <g>Reino Unido</g>", "sub": "British Journal of Sports Medicine."},
    {"title": "La pista: <g>hablar sin cantar</g>", "sub": "Si puedes cantar, acelera."}],
"""¿Cómo caminas: despacio, normal o rápido? Importa.

Un estudio publicado en el British Journal of Sports Medicine analizó a 50.225 caminantes del Reino Unido. Frente a quienes caminaban despacio, caminar a paso normal se asoció con un 20% menos de mortalidad, y a paso ligero, con un 24% menos. El beneficio fue mayor en los mayores de 60.

Una pista para el paso ligero: puedes hablar, pero no cantar. Si vas cantando, acelera un poco. Es observacional, pero el paso rápido se entrena caminando. 🚶‍♀️

Envíaselo a quien se queda atrás en los paseos.

#longevidad #caminar #test #propositos""")

# ---------- Dom 3 ene ----------
C("190", "2027-01-03T10:00:00", [
    {"kind": "cover", "kicker": "Para Reyes", "title": "Regala <g>años de vida</g>", "sub": "Un regalo que no acaba en un cajón: saber cómo envejeces y qué hacer."},
    {"kind": "text", "kicker": "Qué es", "title": "The Longevity <g>Check-Up</g>", "body": "6 pruebas en una sola mañana en Madrid: edad biológica, DEXA, VO₂ máx, analítica de más de 75 biomarcadores, HRV y fuerza de agarre."},
    {"kind": "text", "kicker": "Por qué", "big": "×5", "title": "mortalidad con la peor forma física", "body": "En 122.007 pruebas de esfuerzo, la peor forma cardiorrespiratoria se asoció con unas 5 veces más mortalidad que la mejor. Lo que no se mide, no se mejora.", "source": "Mandsager et al., JAMA Netw Open, 2018"},
    {"kind": "text", "kicker": "Y después", "title": "Un plan <g>de 12 meses</g>", "body": "Informe médico revisado en persona y un protocolo de entrenamiento, sueño y alimentación hecho con sus datos."},
    {"kind": "text", "kicker": "Cómo regalarlo", "title": "Toda la información, <g>en el enlace de la bio</g>", "body": "Para tus padres, tu pareja o para ti. Un buen propósito de año nuevo empieza por saber desde dónde partes."},
], """¿Aún sin regalo de Reyes? Regala años de vida.

The Longevity Check-Up de Hope Longevity reúne en una mañana en Madrid las 6 pruebas que mejor dicen cómo envejeces: edad biológica, DEXA, VO₂ máx, analítica de más de 75 biomarcadores, variabilidad cardíaca y fuerza de agarre. Después, informe médico en persona y un plan de 12 meses hecho con sus datos.

Lo que no se mide, no se mejora: en 122.007 pruebas de esfuerzo, la peor forma física se asoció con unas 5 veces más mortalidad que la mejor.

Para tus padres, tu pareja o para ti. Toda la información, en el enlace de la bio. 🎁

Envíaselo a quien siempre dice que no sabe qué regalarte.

#longevidad #reyes #regalos #checkup #madrid""")

R("191", "2027-01-03T18:00:00", [
    {"kicker": ABU, "title": "«Cómete las zanahorias, <g>que son buenas para la vista</g>»"},
    {"title": "<g>A medias</g>", "sub": "Solo si te falta vitamina A."},
    {"title": "El mito nació en <g>la Segunda Guerra Mundial</g>", "sub": "Para tapar el radar británico."},
    {"title": "Para la vista: <g>revisiones y menos pantalla</g>", "sub": "Y zanahorias, por todo lo demás."}],
"""«Cómete las zanahorias, que son buenas para la vista». A medias.

Las zanahorias tienen betacaroteno, que el cuerpo convierte en vitamina A, y la falta de vitamina A sí causa ceguera nocturna. Pero si ya tomas suficiente, comer más no te hace ver mejor. El mito se hizo famoso en la Segunda Guerra Mundial: los británicos contaron que sus pilotos veían de noche gracias a las zanahorias para ocultar que usaban un radar nuevo.

Para cuidar la vista: revisiones periódicas, descansos de pantalla y gafas de sol. Y zanahorias, por la fibra y todo lo demás. 🥕

Envíaselo a quien te las ponía en el plato.

#longevidad #abuela #zanahoria #mitoociencia""")


# Fotos con el motivo abajo: encuadre más bajo para que no lo tape el degradado.
for _k in ("166",):
    P[_k]["imgpos"] = "50% 80%"
for _k in ("182", "184", "187", "191"):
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
