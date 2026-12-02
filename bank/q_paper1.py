"""9SP0 Paper 1 practice: listening (transcripts read aloud on the site), reading and translation into English.
Answers to listening and reading are given in Spanish, as Pearson's mark schemes do; any wording that conveys the point scores."""
from gen.model import Q, P


def mc(text, options, right, why="", d=2):
    """A 'pon una X' item: four options, one mark."""
    opts = "<br>".join(f"<b>{l}</b> {o}" for l, o in zip("ABCD", options))
    return P(f"{text}<br>{opts}", 1, [f"{right}" + (f" – {why}" if why else "")], d=d, lines=1)


def S(text, marks, pts, d=3, lines=None):
    return P(text, marks, pts, d=d, lines=lines if lines is not None else 2 * marks)


def TR(id, topic, also, intro, sections, d=4, into="en"):
    """A points-based translation: `sections` are (source text, accepted rendering) pairs, one mark each."""
    src = " ".join(a for a, _ in sections)
    pts = [f"{a.strip()} → {b}" for a, b in sections]
    note = ("Note: one mark for each correct section. Every word must be rendered; tenses and meaning must be kept. Accept any natural "
            "alternative that conveys the same meaning.") if into == "en" else \
           ("Note: one mark for each correct section. Verb endings and adjective agreements must be correct; non-grammatical accent and spelling "
            "slips are tolerated unless they cause ambiguity (entro / entró).")
    return Q(id, topic, [P(f"{intro}<br><br>{src}", len(sections), pts + [note], d=d, lines=16)], also=also, kind="trans_" + into,
             title="Translation into English" if into == "en" else "Translation into Spanish")


QUESTIONS = [
    # ================================================================ SECTION A: LISTENING
    Q("L-01", "familia", [
        mc("(i) Según el informe, en España …", ["la mayoría de los jóvenes se independiza antes de los 25 años.", "los jóvenes dejan la casa familiar más tarde que en casi toda Europa.",
                                                  "los jóvenes prefieren vivir con amigos.", "la edad de emancipación ha bajado."], "B", "a los 30 años, de los más altos de Europa"),
        mc("(ii) La causa principal es …", ["el precio de la vivienda en relación con los sueldos.", "la comodidad de vivir con los padres.", "la falta de pisos en las ciudades.",
                                            "la tradición católica."], "A", "el alquiler se lleva más de la mitad del sueldo", d=2),
        mc("(iii) Marta, de 29 años, …", ["vive sola desde hace un año.", "ha vuelto a casa de sus padres después de vivir con su novio.",
                                         "nunca ha salido de casa de sus padres.", "comparte piso con su hermana."], "C", d=3),
        mc("(iv) Según la socióloga, esta situación …", ["retrasa la formación de nuevas familias.", "no tiene consecuencias.", "mejora la relación entre generaciones.",
                                                         "solo afecta a las grandes ciudades."], "A", "se retrasa la edad de tener el primer hijo", d=3),
    ], title="Texto – Los jóvenes que no se van de casa", kind="listen",
      intro="Escucha este reportaje de radio sobre los jóvenes españoles y la emancipación. Pon una X en la casilla apropiada.",
      audio="Los jóvenes españoles se independizan, de media, a los treinta años, una de las edades más altas de toda Europa, donde la media está en "
            "veintiséis. Según el último informe del Consejo de la Juventud, la razón principal no es la comodidad, sino el dinero: un joven que quiere "
            "alquilar un piso solo tendría que dedicar más de la mitad de su sueldo al alquiler. Marta tiene veintinueve años, es enfermera y trabaja "
            "en un hospital de Valencia. 'Nunca he salido de casa de mis padres. Me encantaría tener mi propio espacio, pero con un contrato temporal "
            "ningún propietario me alquila nada.' Para la socióloga Elena Ruiz, el problema va más allá de la vivienda: 'Si los jóvenes no se "
            "emancipan, retrasan también la decisión de formar una pareja estable y de tener hijos. Por eso la edad de tener el primer hijo ya supera "
            "los treinta y dos años en España.'"),
    Q("L-02", "turismo", [
        S("(a) ¿Qué récord se menciona al principio?", 1, ["España recibió más de 85 millones de turistas internacionales (el año pasado)"], d=2),
        S("(b) ¿Por qué protestan los vecinos de Barcelona? Da dos ideas.", 2, ["los alquileres han subido / no pueden pagar el alquiler", "los pisos se alquilan a turistas / pisos turísticos",
                                                                             "el ruido / la masificación / no se puede andar por el centro"], d=3),
        S("(c) ¿Qué medida ha tomado el Ayuntamiento?", 1, ["no da nuevas licencias para pisos turísticos / ha subido la tasa turística"], d=3),
        S("(d) Según el hotelero, ¿por qué no se debe culpar al turismo?", 1, ["da trabajo a muchas personas / el 12% del PIB / sin turismo no habría empleo"], d=3),
    ], title="Texto – Turismo de masas en Barcelona", kind="listen", intro="Escucha este reportaje sobre el turismo en Barcelona. Contesta las preguntas en español.",
      audio="España batió el año pasado un nuevo récord al recibir más de ochenta y cinco millones de turistas internacionales. Pero no todos lo celebran. "
            "En Barcelona, cientos de vecinos salieron a la calle con pistolas de agua para protestar contra el turismo masivo. 'Nos echan de nuestro "
            "barrio,' explica Jordi, profesor de cuarenta años. 'Los propietarios prefieren alquilar los pisos a turistas, así que los alquileres han "
            "subido un cuarenta por ciento y ya no podemos pagarlos. Además, el ruido por la noche es insoportable.' El Ayuntamiento ha decidido no "
            "conceder nuevas licencias para pisos turísticos y ha subido la tasa turística. Sin embargo, para el director de un hotel del centro, el "
            "turismo no es el enemigo: 'El turismo representa el doce por ciento del PIB y da trabajo a miles de familias. El problema es la falta de "
            "planificación, no los visitantes.'"),
    Q("L-03", "musica", [
        S("(a) ¿Qué ha conseguido el reguetón según el locutor?", 1, ["es el género más escuchado en las plataformas / en Spotify en España"], d=2),
        S("(b) ¿Por qué critican algunos el reguetón? Da dos ideas.", 2, ["letras machistas / tratan a la mujer como objeto", "letras sexuales / vulgares",
                                                                         "todas las canciones suenan igual / poca calidad musical"], d=3),
        S("(c) ¿Cómo defiende la cantante el género?", 1, ["hay artistas femeninas que cambian el mensaje / habla de la libertad de la mujer"], d=3),
        S("(d) ¿Qué ejemplo da de la mezcla de estilos en la música actual? Da dos ideas.", 2, ["Rosalía mezcla flamenco con música urbana / reguetón",
                                                                                             "bandas que mezclan rock con cumbia / ritmos latinos",
                                                                                             "colaboraciones entre artistas españoles y latinoamericanos"], d=4),
    ], title="Texto – El reguetón divide", kind="listen", intro="Escucha este programa de radio sobre la música urbana. Contesta las preguntas en español.",
      audio="Guste o no, el reguetón se ha convertido en el género más escuchado en las plataformas digitales en España. Sin embargo, sigue siendo "
            "muy polémico. Muchos padres y educadores critican sus letras, que consideran machistas porque presentan a la mujer como un objeto, y "
            "otros dicen que todas las canciones suenan igual. Hablamos con la cantante canaria Nía Torres: 'Es verdad que hay letras horribles, "
            "pero hoy hay muchas artistas femeninas que han cambiado el mensaje y cantan sobre la libertad de la mujer y el derecho a decidir.' Para "
            "ella, lo más interesante es la mezcla: 'Mira a Rosalía, que combina el flamenco con la música urbana, o las colaboraciones entre "
            "artistas españoles y latinoamericanos. La música ya no tiene fronteras.'"),
    Q("L-04", "medios", [
        S("(a) ¿Cuánto tiempo pasan los adolescentes en las redes sociales cada día?", 1, ["más de tres horas (y media)"], d=2),
        S("(b) ¿Qué problemas relaciona el psicólogo con este uso? Da dos ideas.", 2, ["ansiedad / depresión", "falta de sueño / duermen poco",
                                                                                      "comparación con otros / baja autoestima", "ciberacoso"], d=3),
        S("(c) ¿Qué propone el Gobierno?", 1, ["subir la edad mínima para abrir una cuenta a 16 años / control parental"], d=3),
        S("(d) ¿Por qué no está de acuerdo Lucía? Da dos ideas.", 2, ["las redes le sirven para informarse / estudiar", "mantiene el contacto con amigos / familia",
                                                                     "la solución es la educación, no la prohibición"], d=4),
        S("(e) ¿Qué peligro menciona en cuanto a la información?", 1, ["los bulos / las noticias falsas se difunden rápidamente"], d=3),
        S("(f) ¿Qué recomienda el psicólogo a los padres?", 2, ["dar ejemplo / no usar el móvil en la mesa", "hablar con sus hijos de lo que ven / poner límites de horario"], d=4),
    ], title="Texto – Adolescentes y redes sociales", kind="listen", intro="Escucha esta entrevista sobre los jóvenes y las redes sociales. Contesta las preguntas en español.",
      audio="Locutora: Los adolescentes españoles pasan más de tres horas y media al día en las redes sociales. ¿Es un problema? Psicólogo: Sin duda. "
            "Vemos cada vez más casos de ansiedad y depresión, y muchos chicos duermen poco porque miran el móvil hasta muy tarde. También está la "
            "comparación constante con los demás, que destruye la autoestima, y el ciberacoso. Por eso el Gobierno propone subir a dieciséis años la "
            "edad mínima para abrir una cuenta. Locutora: Lucía, tú tienes diecisiete años. ¿Qué opinas? Lucía: No estoy de acuerdo con prohibir. "
            "Yo uso las redes para informarme y para estudiar, y me permiten hablar con mis amigos y con mi familia en Argentina. La solución es la "
            "educación. Eso sí, hay que tener cuidado con los bulos, porque las noticias falsas se difunden en segundos. Psicólogo: Y los padres "
            "deben dar ejemplo: si ellos usan el móvil en la mesa, ¿qué van a hacer sus hijos? Lo mejor es hablar con ellos de lo que ven y poner "
            "límites de horario."),
    Q("L-05", "inmigracion-impacto", [
        S("(a) ¿Qué porcentaje de los afiliados a la Seguridad Social son extranjeros?", 1, ["el 13% / trece por ciento"], d=2),
        S("(b) ¿En qué sectores trabajan muchos inmigrantes? Da dos ideas.", 2, ["agricultura / el campo", "hostelería / restaurantes", "cuidado de personas mayores",
                                                                                "construcción"], d=2),
        S("(c) Según la economista, ¿por qué la inmigración es necesaria para las pensiones?", 2, ["la población envejece / hay pocos nacimientos",
                                                                                                 "los inmigrantes cotizan / pagan impuestos que financian las pensiones"], d=4),
        S("(d) ¿Qué ha hecho Samir?", 1, ["ha abierto una empresa / un negocio de reparto que da trabajo a 20 personas"], d=3),
    ], title="Texto – Los inmigrantes y la economía", kind="listen", intro="Escucha este reportaje sobre la contribución de los inmigrantes. Contesta las preguntas en español.",
      audio="Los trabajadores extranjeros representan ya el trece por ciento de los afiliados a la Seguridad Social en España. Muchos trabajan en la "
            "agricultura, en la hostelería y en el cuidado de personas mayores, sectores donde las empresas no encuentran suficientes trabajadores "
            "españoles. Para la economista Carmen Vidal, la inmigración es imprescindible: 'España es uno de los países con menos nacimientos del "
            "mundo y su población envejece. Sin las cotizaciones de los inmigrantes, que pagan impuestos como todos, el sistema de pensiones no sería "
            "sostenible.' Además, cada vez más inmigrantes crean sus propias empresas. Es el caso de Samir, que llegó de Marruecos hace quince años "
            "y hoy tiene una empresa de reparto en Zaragoza que da trabajo a veinte personas, la mitad de ellas españolas."),
    Q("L-06", "integracion", [
        S("(a) ¿Cuántas personas llegaron a Canarias el año pasado?", 1, ["casi 47.000 / cuarenta y siete mil"], d=2),
        S("(b) ¿Por qué es peligrosa la ruta atlántica? Da dos ideas.", 2, ["la travesía dura días / es muy larga", "en cayucos / barcos frágiles y llenos",
                                                                          "muchos mueren en el mar / el mar es muy peligroso"], d=3),
        S("(c) ¿Qué problema tienen los centros de acogida?", 1, ["están saturados / no tienen plazas suficientes"], d=3),
        S("(d) ¿Qué pide el presidente canario al resto de España?", 1, ["que las otras comunidades acojan a menores / repartir a los menores no acompañados"], d=3),
    ], title="Texto – La ruta canaria", kind="listen", intro="Escucha esta noticia sobre la llegada de migrantes a Canarias. Contesta las preguntas en español.",
      audio="Casi cuarenta y siete mil personas llegaron a las islas Canarias el año pasado en cayucos procedentes de Senegal, Mauritania y Gambia, "
            "una cifra récord. La ruta atlántica es una de las más peligrosas del mundo: la travesía puede durar más de una semana en barcos frágiles "
            "y llenos de gente, y según las ONG miles de personas mueren cada año en el mar. Los centros de acogida de las islas están saturados, "
            "sobre todo los que reciben a menores no acompañados. El presidente canario pide solidaridad: 'Canarias no puede sola. Exigimos que las "
            "demás comunidades autónomas acojan a una parte de los menores, como establece la ley.'"),
    Q("L-07", "guerra-civil", [
        S("(a) ¿Qué ocurrió el 26 de abril de 1937?", 1, ["el bombardeo de Guernica (por la aviación alemana e italiana)"], d=2),
        S("(b) ¿Por qué fue un día especialmente trágico? Da dos ideas.", 2, ["era día de mercado / había mucha gente", "la mayoría de víctimas eran civiles",
                                                                             "la ciudad fue destruida casi totalmente"], d=3),
        S("(c) ¿Qué intentó hacer el bando franquista después?", 1, ["negar el bombardeo / decir que los republicanos habían quemado la ciudad"], d=4),
        S("(d) ¿Por qué es importante el cuadro de Picasso según la guía? Da dos ideas.", 2, ["mostró al mundo el horror de la guerra / es un símbolo contra la guerra",
                                                                                            "se expuso en la Exposición de París de 1937",
                                                                                            "no volvió a España hasta 1981 / hasta la democracia"], d=4),
    ], title="Texto – Guernica", kind="listen", intro="Escucha a esta guía del Museo Reina Sofía. Contesta las preguntas en español.",
      audio="El veintiséis de abril de mil novecientos treinta y siete, aviones de la Legión Cóndor alemana y de la aviación italiana, aliados de "
            "Franco, bombardearon la ciudad vasca de Guernica. Era lunes, día de mercado, y las calles estaban llenas de gente. La mayoría de las "
            "víctimas fueron civiles y la ciudad quedó destruida casi por completo. Después, el bando franquista negó el bombardeo y acusó a los "
            "republicanos de haber quemado la ciudad ellos mismos. Pocas semanas más tarde, Pablo Picasso pintó este cuadro para la Exposición "
            "Internacional de París. Guernica mostró al mundo el horror de la guerra y se convirtió en un símbolo universal contra la violencia. "
            "Picasso no quiso que volviera a España mientras no hubiera democracia, y el cuadro no llegó a Madrid hasta mil novecientos ochenta y uno."),
    Q("L-08", "transicion", [
        S("(i) Resume lo que dice Ana sobre:<br>• la muerte de Franco (1)<br>• la Constitución de 1978 (1)<br>• el 23-F (1)", 3,
          ["la muerte de Franco: hubo miedo / incertidumbre sobre lo que iba a pasar / nadie sabía si habría democracia",
           "la Constitución: fue un acuerdo entre partidos muy distintos / se votó en referéndum / reconoció derechos y libertades",
           "el 23-F: un intento de golpe de Estado / guardias civiles entraron en el Congreso; el rey lo paró / defendió la democracia"], d=4, lines=6),
        S("(ii) Resume lo que dice Pablo sobre:<br>• el pacto del olvido (1)<br>• las víctimas (1)<br>• la ley actual (1)", 3,
          ["el pacto del olvido: no se juzgó a nadie por los crímenes del franquismo / la Ley de Amnistía de 1977",
           "las víctimas: miles siguen en fosas comunes / las familias no pudieron buscarlas",
           "la ley actual: la Ley de Memoria Democrática ayuda a buscar a los desaparecidos / anula condenas del franquismo"], d=5, lines=6),
    ], title="Texto – ¿Una transición modélica?", kind="listen",
      intro="Escucha la conversación entre dos expertos. Resume lo que dicen. Las expresiones cortas son válidas. Menciona los detalles que se piden.",
      audio="Ana: Cuando murió Franco, en noviembre de mil novecientos setenta y cinco, había mucho miedo: nadie sabía si España iba a ser una "
            "democracia o si el régimen continuaría. Lo extraordinario es que, en solo tres años, partidos muy distintos, desde los comunistas hasta "
            "antiguos franquistas, llegaron a un acuerdo y redactaron la Constitución de mil novecientos setenta y ocho, que los españoles aprobaron "
            "en referéndum. Y cuando el veintitrés de febrero de mil novecientos ochenta y uno un grupo de guardias civiles entró en el Congreso con "
            "pistolas, el rey Juan Carlos apareció en televisión y defendió la democracia. Pablo: Sí, pero la Transición tuvo un precio. Con la Ley "
            "de Amnistía de mil novecientos setenta y siete se decidió no juzgar a nadie por los crímenes del franquismo: es lo que llamamos el pacto "
            "del olvido. Hoy todavía hay miles de víctimas en fosas comunes, y durante décadas sus familias no pudieron buscarlas. La Ley de Memoria "
            "Democrática intenta reparar esto: ayuda a buscar a los desaparecidos y anula las condenas de los tribunales franquistas."),
    Q("L-09", "trabajo", [
        S("(a) ¿Cuál es la tasa de paro juvenil en España?", 1, ["alrededor del 27% / más del doble de la media europea"], d=2),
        S("(b) ¿Qué es un 'contrato basura' según el reportaje? Da dos ideas.", 2, ["un contrato de pocas semanas / temporal", "con un sueldo muy bajo",
                                                                                   "sin derechos / horas extra sin pagar"], d=3),
        S("(c) ¿Por qué se fue Daniel a Alemania?", 1, ["no encontraba trabajo de ingeniero en España / allí le ofrecieron un contrato fijo y mejor sueldo"], d=3),
        S("(d) ¿Qué ha cambiado con la reforma laboral? Da dos ideas.", 2, ["más contratos indefinidos / fijos", "menos contratos temporales",
                                                                           "los fijos discontinuos (que trabajan solo parte del año)"], d=4),
    ], title="Texto – Jóvenes y trabajo", kind="listen", intro="Escucha este reportaje sobre el empleo juvenil. Contesta las preguntas en español.",
      audio="La tasa de paro juvenil en España ronda el veintisiete por ciento, más del doble de la media europea. Y quienes encuentran trabajo a menudo "
            "tienen lo que se llama un contrato basura: contratos de pocas semanas, con sueldos muy bajos y muchas horas extra que nadie paga. "
            "Daniel estudió ingeniería en Sevilla, pero después de dos años encadenando contratos temporales en un centro de llamadas, se marchó a "
            "Alemania. 'Allí me ofrecieron un contrato fijo y el doble de sueldo desde el primer día,' cuenta. La última reforma laboral ha reducido "
            "los contratos temporales y hoy hay más contratos indefinidos que nunca. Sin embargo, los sindicatos advierten que muchos son fijos "
            "discontinuos: personas que solo trabajan una parte del año."),
    # ================================================================ SECTION B: READING
    Q("R-01", "dictadura", [
        mc("(i) Durante la posguerra, la censura …", ["solo afectaba a los periódicos.", "controlaba libros, prensa, cine y canciones.", "terminó en 1945.",
                                                     "era responsabilidad de los propios autores."], "B", d=2),
        mc("(ii) Los censores …", ["cambiaban a veces el sentido de las películas extranjeras en el doblaje.", "prohibían todas las películas extranjeras.",
                                   "nunca leían los guiones.", "eran elegidos por los ciudadanos."], "A", "el doblaje permitía cambiar diálogos", d=3),
        mc("(iii) La Ley de Prensa de 1966 …", ["acabó con la censura.", "eliminó la censura previa pero mantuvo los castigos.", "prohibió la prensa extranjera.",
                                                 "fue aprobada por la oposición."], "B", d=3),
        mc("(iv) Según el texto, muchos escritores …", ["se exiliaron o usaron un lenguaje simbólico.", "apoyaron la censura.", "dejaron de escribir.",
                                                         "publicaban sus obras en catalán."], "A", d=3),
    ], title="La censura franquista", kind="read",
      intro="Lee este artículo sobre la censura durante la dictadura. Pon una X en la casilla apropiada.<br><br>"
            "<i>Durante casi cuarenta años, nada se publicaba en España sin pasar antes por las manos de un censor. Libros, periódicos, obras de teatro, "
            "películas e incluso letras de canciones debían recibir la aprobación del régimen. Los censores buscaban cualquier crítica política, "
            "cualquier ataque a la Iglesia y cualquier escena 'inmoral'. En el cine extranjero, el doblaje obligatorio permitía cambiar los "
            "diálogos: en una película famosa, dos amantes se convirtieron en hermanos para evitar el adulterio. La Ley de Prensa de 1966, impulsada "
            "por el ministro Fraga, eliminó la censura previa, pero los editores podían ser multados o cerrados si publicaban algo prohibido, así que "
            "muchos se autocensuraban. Numerosos escritores se exiliaron; otros, como los poetas sociales, aprendieron a decir mucho con un lenguaje "
            "simbólico que los censores no siempre entendían.</i>"),
    Q("R-02", "festivales", [
        S("(a) ¿Qué se celebra el Día de Muertos?", 1, ["se recuerda / honra a los familiares que han muerto / se cree que las almas vuelven a visitar a los vivos"], d=2),
        S("(b) ¿Qué ponen las familias en los altares? Da dos ideas.", 2, ["fotos de los difuntos", "flores de cempasúchil / velas", "su comida o bebida favorita / pan de muerto"], d=2),
        S("(c) ¿Qué diferencia hay con la actitud europea hacia la muerte?", 1, ["en México se celebra con alegría / no es un día triste, mientras que en Europa es un día de luto"], d=3),
        S("(d) ¿Cómo ha influido el cine en la fiesta? Da dos ideas.", 2, ["el desfile de Ciudad de México nació después de una película de James Bond",
                                                                          "Coco la hizo conocida en todo el mundo / atrae a turistas"], d=4),
    ], title="El Día de Muertos", kind="read",
      intro="Lee este artículo sobre una tradición mexicana. Contesta las preguntas en español.<br><br>"
            "<i>Cada 1 y 2 de noviembre, los mexicanos celebran el Día de Muertos, una tradición que combina creencias indígenas con el calendario "
            "católico. Se cree que esos días las almas de los difuntos regresan para visitar a sus familias. Por eso, en las casas y en los cementerios "
            "se construyen altares con fotos de los seres queridos, velas, flores de cempasúchil de color naranja y la comida o la bebida que más les "
            "gustaba, además del tradicional pan de muerto. A diferencia de muchos países europeos, donde el Día de Todos los Santos es una jornada "
            "de luto, en México la muerte se recibe con música y alegría. Curiosamente, el gran desfile de Ciudad de México no existía hasta que "
            "apareció en una película de James Bond en 2015; el éxito fue tal que el gobierno decidió organizarlo de verdad. La película Coco, de Pixar, "
            "terminó de dar a conocer la fiesta en todo el mundo, y hoy miles de turistas viajan a México cada otoño.</i>"),
    Q("R-03", "reaccion", [
        S("(a) Según la encuesta, ¿qué porcentaje de los españoles cree que la inmigración es positiva?", 1, ["el 58% / más de la mitad"], d=2),
        S("(b) ¿Qué grupo es más negativo hacia la inmigración?", 1, ["las personas mayores / los que viven en zonas rurales con poca inmigración"], d=3),
        S("(c) ¿Qué pasó en Torre Pacheco? Da dos ideas.", 2, ["hubo disturbios / enfrentamientos violentos", "después de la agresión a un vecino mayor",
                                                              "grupos de extrema derecha llamaron a 'cazar' inmigrantes en las redes"], d=4),
        S("(d) ¿Qué papel tienen las redes sociales según el texto?", 1, ["difunden bulos / mensajes de odio que aumentan el racismo"], d=3),
        S("(e) ¿Qué hacen las asociaciones de vecinos?", 1, ["organizan actividades / fiestas para que se conozcan personas de distintos orígenes"], d=3),
    ], title="La opinión pública", kind="read",
      intro="Lee este artículo sobre la reacción de la sociedad española ante la inmigración. Contesta las preguntas en español.<br><br>"
            "<i>Según el último barómetro del CIS, el 58% de los españoles considera que la inmigración es positiva para el país, aunque la "
            "preocupación ha crecido en los últimos años. Los más críticos son las personas mayores y los habitantes de zonas rurales, curiosamente "
            "los que menos contacto tienen con inmigrantes. El verano pasado, en el pueblo murciano de Torre Pacheco, la agresión a un vecino de "
            "sesenta y ocho años provocó varias noches de disturbios después de que grupos de extrema derecha llamaran en las redes sociales a "
            "'cazar' a jóvenes de origen magrebí. Los expertos advierten que las redes difunden bulos y mensajes de odio a gran velocidad. Frente a "
            "ello, muchas asociaciones de vecinos organizan fiestas, ligas de fútbol y cursos de cocina para que personas de distintos orígenes se "
            "conozcan.</i>"),
    Q("R-04", "familia", [
        S("(a) ¿Qué cambio legal se produjo en 2005?", 1, ["se aprobó el matrimonio entre personas del mismo sexo / el matrimonio igualitario"], d=2),
        S("(b) ¿Qué otros tipos de familia menciona el texto? Da dos ideas.", 2, ["familias monoparentales", "familias reconstituidas / ensambladas", "parejas sin hijos",
                                                                                "personas que viven solas"], d=2),
        S("(c) ¿Por qué tienen tanta importancia los abuelos? Da dos ideas.", 2, ["cuidan a los nietos mientras los padres trabajan", "ayudan económicamente / con su pensión",
                                                                                 "en la crisis muchas familias vivieron de la pensión de los abuelos"], d=3),
        S("(d) ¿Cuál es la tasa de natalidad y por qué preocupa?", 2, ["1,1 / 1,2 hijos por mujer (de las más bajas del mundo)",
                                                                       "el envejecimiento de la población / menos trabajadores para pagar las pensiones"], d=4),
        S("(e) ¿Qué medida propone la autora?", 1, ["más ayudas / guarderías gratuitas / permisos de paternidad y maternidad más largos"], d=3),
    ], title="La familia cambia", kind="read",
      intro="Lee este artículo de opinión sobre la familia española. Contesta las preguntas en español.<br><br>"
            "<i>La familia española ha cambiado más en cuarenta años que en los cuatro siglos anteriores. El divorcio se legalizó en 1981 y, en 2005, "
            "España fue uno de los primeros países del mundo en aprobar el matrimonio entre personas del mismo sexo. Hoy conviven muchos modelos: "
            "familias monoparentales, familias reconstituidas, parejas sin hijos y un número creciente de personas que viven solas. Lo que no ha "
            "cambiado es el papel de los abuelos. Millones de ellos cuidan a sus nietos mientras los padres trabajan, y durante la crisis de 2008 "
            "muchas familias sobrevivieron gracias a la pensión del abuelo. El gran desafío es la natalidad: con 1,1 hijos por mujer, España tiene una "
            "de las tasas más bajas del mundo, lo que significa que habrá cada vez menos trabajadores para pagar las pensiones. Si queremos que los "
            "jóvenes tengan hijos, necesitamos guarderías gratuitas y permisos de paternidad y maternidad más largos.</i>"),
    Q("R-05", "transicion", [
        S("(a) ¿Quién nombró a Adolfo Suárez presidente del Gobierno?", 1, ["el rey Juan Carlos (en 1976)"], d=2),
        S("(b) ¿Por qué sorprendió el nombramiento? Da dos ideas.", 2, ["había sido un alto cargo del franquismo / del Movimiento", "nadie esperaba que trajera la democracia",
                                                                       "era joven y poco conocido"], d=3),
        S("(c) ¿Qué era la Ley para la Reforma Política?", 1, ["la ley con la que las Cortes franquistas votaron su propia disolución / abrió el camino a las elecciones"], d=4),
        S("(d) ¿Por qué fue tan importante legalizar el Partido Comunista?", 2, ["el ejército / los franquistas se oponían", "sin él las elecciones no habrían sido democráticas / creíbles"], d=4),
        S("(e) ¿Qué pasó en junio de 1977?", 1, ["las primeras elecciones democráticas desde 1936"], d=2),
        S("(f) ¿Cómo se recuerda hoy a Suárez?", 1, ["como el arquitecto de la Transición / un hombre de consenso"], d=3),
    ], title="Adolfo Suárez", kind="read",
      intro="Lee este texto sobre un protagonista de la Transición. Contesta las preguntas en español.<br><br>"
            "<i>En julio de 1976, el rey Juan Carlos sorprendió a todos al nombrar presidente del Gobierno a Adolfo Suárez, un político joven y poco "
            "conocido que había sido secretario general del Movimiento, el partido único de Franco. Nadie esperaba que alguien salido del régimen "
            "fuera a desmontarlo. Sin embargo, en pocos meses Suárez consiguió que las Cortes franquistas aprobaran la Ley para la Reforma Política, "
            "con la que votaron su propia desaparición. Su decisión más arriesgada fue legalizar el Partido Comunista en abril de 1977, durante la "
            "Semana Santa, a pesar de la oposición del ejército: sin los comunistas, las elecciones no habrían sido creíbles. En junio de 1977 los "
            "españoles votaron en libertad por primera vez desde 1936. Hoy Suárez es recordado como el arquitecto de la Transición y un hombre de consenso.</i>"),
    Q("R-06", "medios", [
        S("(a) ¿Qué dato ofrece el texto sobre la confianza en los medios?", 1, ["solo un tercio / el 33% de los españoles confía en las noticias"], d=2),
        S("(b) ¿Por qué ha bajado esta confianza? Da dos ideas.", 2, ["los medios están polarizados / se identifican con partidos", "las noticias falsas / bulos",
                                                                    "los medios dependen de la publicidad / de los clics"], d=3),
        S("(c) ¿Dónde se informan los jóvenes?", 1, ["en las redes sociales / TikTok / YouTube, no en la televisión ni en los periódicos"], d=2),
        S("(d) ¿Qué hace la plataforma Maldita?", 1, ["comprueba / verifica noticias y desmiente bulos"], d=3),
    ], title="La crisis de confianza", kind="read",
      intro="Lee este artículo sobre los medios de comunicación. Contesta las preguntas en español.<br><br>"
            "<i>Solo un tercio de los españoles confía en las noticias, según el informe anual del Instituto Reuters, una de las cifras más bajas de "
            "Europa. Los expertos señalan varias causas: la fuerte polarización de los medios, que muchos ciudadanos identifican con un partido "
            "político; la expansión de las noticias falsas; y la dependencia de la publicidad, que empuja a los periódicos digitales a buscar clics "
            "con titulares sensacionalistas. Los menores de veinticinco años apenas ven la televisión ni leen periódicos: se informan a través de "
            "TikTok, Instagram y YouTube. Para combatir la desinformación, han nacido iniciativas como Maldita, una plataforma de periodistas que "
            "verifica las noticias que circulan por internet y desmiente los bulos.</i>"),
    Q("R-07", "turismo", [
        S("(a) ¿Qué es el turismo rural?", 1, ["el turismo en pueblos / en el campo, en casas rurales"], d=2),
        S("(b) ¿Qué problema tienen muchos pueblos del interior? Da dos ideas.", 2, ["la despoblación / la 'España vaciada'", "los jóvenes se van a las ciudades",
                                                                                    "cierran escuelas / tiendas / no hay servicios"], d=3),
        S("(c) ¿Cómo ha ayudado el turismo a Valverde? Da dos ideas.", 2, ["se han abierto casas rurales / restaurantes", "han vuelto familias jóvenes / se ha reabierto la escuela",
                                                                          "se han recuperado fiestas / artesanía"], d=3),
        S("(d) ¿Qué riesgo menciona el alcalde?", 1, ["que el pueblo se convierta en un decorado / que los precios suban y los vecinos no puedan vivir allí"], d=4),
        S("(e) ¿Qué es el turismo sostenible según el texto?", 1, ["respeta el medio ambiente y beneficia a la población local"], d=3),
    ], title="El turismo rural contra la despoblación", kind="read",
      intro="Lee este reportaje sobre el turismo rural. Contesta las preguntas en español.<br><br>"
            "<i>Mientras la costa sufre la masificación, el interior de España se vacía. En la llamada 'España vaciada', miles de pueblos han perdido "
            "a sus jóvenes, que se marchan a las ciudades, y con ellos cierran las escuelas y las tiendas. El turismo rural, que ofrece estancias en "
            "casas rurales, rutas a pie y gastronomía local, se presenta como una solución. En Valverde, un pueblo de Cáceres de 300 habitantes, se han "
            "abierto cinco casas rurales y dos restaurantes; tres familias jóvenes han vuelto y la escuela, cerrada desde 2010, ha reabierto sus "
            "puertas. Pero el alcalde pide prudencia: 'No queremos que el pueblo se convierta en un decorado para turistas donde los vecinos ya no "
            "puedan pagar una casa.' La clave, dicen los expertos, es un turismo sostenible que respete el medio ambiente y beneficie a la población local.</i>"),
    Q("R-08", "musica", [
        mc("(i) El flamenco …", ["nació en Andalucía de la mezcla de varias culturas.", "es una música exclusivamente gitana.", "llegó a España desde América.",
                                 "solo se baila, no se canta."], "A", d=2),
        mc("(ii) En 2010 la UNESCO …", ["lo declaró Patrimonio Cultural Inmaterial de la Humanidad.", "lo prohibió en los colegios.", "creó un festival en Sevilla.",
                                        "lo declaró música oficial de España."], "A", d=2),
        mc("(iii) Durante el franquismo, el flamenco …", ["fue utilizado como imagen turística de España.", "fue completamente prohibido.", "solo se cantaba en catalán.",
                                                          "desapareció."], "A", "el régimen lo usó como símbolo de lo español", d=4),
        mc("(iv) Paco de Lucía …", ["renovó el flamenco mezclándolo con el jazz y otros estilos.", "rechazó la guitarra.", "fue un cantante de ópera.",
                                    "nunca salió de España."], "A", d=3),
    ], title="El flamenco", kind="read",
      intro="Lee este texto sobre el flamenco. Pon una X en la casilla apropiada.<br><br>"
            "<i>El flamenco nació en Andalucía a partir de la mezcla de culturas que convivieron allí durante siglos: gitana, árabe, judía y castellana. "
            "Combina el cante, el toque de la guitarra y el baile, y en 2010 la UNESCO lo declaró Patrimonio Cultural Inmaterial de la Humanidad. "
            "Paradójicamente, durante el franquismo el régimen lo convirtió en la imagen turística de España, la 'España de pandereta', mientras muchos "
            "cantaores expresaban en sus letras la pobreza y el sufrimiento del pueblo. A partir de los años setenta, artistas como el guitarrista "
            "Paco de Lucía y el cantaor Camarón de la Isla lo renovaron, mezclándolo con el jazz, el rock y la música brasileña, y lo llevaron a "
            "escenarios de todo el mundo.</i>"),
    Q("R-09", "inmigracion-impacto", [
        S("(a) ¿Por qué se llama Lavapiés 'el barrio del mundo'?", 1, ["viven personas de más de 80 nacionalidades"], d=2),
        S("(b) ¿Qué cambios ha traído la inmigración al barrio? Da dos ideas.", 2, ["restaurantes / tiendas de muchos países", "el barrio estaba abandonado y ahora está vivo",
                                                                                   "festivales / cine / cultura de distintos países"], d=3),
        S("(c) ¿Qué dice Fatou sobre su experiencia?", 1, ["al principio fue difícil pero ahora se siente madrileña / de Lavapiés"], d=3),
        S("(d) ¿Qué problema actual menciona el texto? Da dos ideas.", 2, ["la gentrificación / suben los alquileres", "los inmigrantes tienen que irse del barrio / a las afueras",
                                                                         "pisos turísticos"], d=4),
    ], title="Lavapiés, el barrio del mundo", kind="read",
      intro="Lee este artículo sobre un barrio de Madrid. Contesta las preguntas en español.<br><br>"
            "<i>En Lavapiés, en el centro de Madrid, viven personas de más de ochenta nacionalidades, por eso lo llaman 'el barrio del mundo'. Hace "
            "treinta años era una zona degradada, con edificios abandonados; la llegada de inmigrantes de Bangladés, Senegal, Marruecos y China le "
            "devolvió la vida con tiendas, restaurantes y festivales de cine y música de todos los continentes. 'Al principio fue duro: no hablaba "
            "español y no conocía a nadie,' cuenta Fatou, una costurera senegalesa. 'Ahora soy de Lavapiés, me siento madrileña.' Sin embargo, el "
            "barrio se ha puesto de moda: los alquileres se han disparado, muchos pisos se han convertido en apartamentos turísticos y algunas "
            "familias inmigrantes han tenido que mudarse a las afueras.</i>"),
    # ================================================================ SECTION C: TRANSLATION INTO ENGLISH
    TR("TE-01", "trans-en", ["festivales"], "Translate the following text about a festival in Valencia into English.", [
        ("Cada mes de marzo,", "Every March"), ("Valencia celebra las Fallas,", "Valencia celebrates las Fallas"), ("una fiesta declarada", "a festival declared"),
        ("Patrimonio de la Humanidad.", "World Heritage / Heritage of Humanity"), ("Durante meses,", "For months"), ("los artistas construyen", "artists build"),
        ("enormes figuras de cartón", "enormous cardboard figures"), ("que critican con humor", "which criticise with humour"), ("a los políticos y a los famosos.", "politicians and celebrities"),
        ("La noche del 19 de marzo,", "On the night of 19 March"), ("todas se queman", "they are all burnt"), ("excepto una,", "except one"), ("que el público elige", "which the public chooses"),
        ("para salvarla del fuego.", "to save it from the fire"), ("Aunque la fiesta atrae", "Although the festival attracts"), ("a millones de visitantes,", "millions of visitors"),
        ("algunos vecinos se quejan", "some residents complain"), ("del ruido de los petardos", "about the noise of the firecrackers"), ("y de la suciedad", "and the dirt"),
        ("que queda en las calles.", "left in the streets")], d=3),
    TR("TE-02", "trans-en", ["trabajo"], "Translate the following text about working from home into English.", [
        ("Desde la pandemia,", "Since the pandemic"), ("muchas empresas españolas", "many Spanish companies"), ("permiten a sus empleados", "allow their employees"),
        ("trabajar desde casa", "to work from home"), ("varios días a la semana.", "several days a week"), ("Los trabajadores dicen", "Workers say"), ("que ahorran tiempo y dinero", "that they save time and money"),
        ("porque no tienen que desplazarse,", "because they do not have to travel / commute"), ("y que pueden conciliar mejor", "and that they can better balance"), ("su vida laboral y familiar.", "their work and family life"),
        ("Sin embargo,", "However"), ("otros echan de menos", "others miss"), ("el contacto con sus compañeros", "contact with their colleagues"), ("y se sienten aislados.", "and feel isolated"),
        ("Además, algunos expertos", "Moreover / In addition, some experts"), ("temen que", "fear that"), ("si el teletrabajo se generaliza,", "if remote working becomes widespread"),
        ("los centros de las ciudades", "city centres"), ("perderán gran parte", "will lose much / a large part"), ("de su actividad económica.", "of their economic activity")], d=4),
    TR("TE-03", "trans-en", ["dictadura"], "Translate the following text about women under Franco into English.", [
        ("Durante la dictadura,", "During the dictatorship"), ("las mujeres perdieron", "women lost"), ("muchos de los derechos", "many of the rights"),
        ("que habían conseguido", "they had won / gained"), ("durante la República.", "during the Republic"), ("No podían abrir una cuenta bancaria", "They could not open a bank account"),
        ("ni conseguir un pasaporte", "or get a passport"), ("sin el permiso de su marido.", "without their husband's permission"), ("La Sección Femenina", "The Sección Femenina / Women's Section"),
        ("les enseñaba", "taught them"), ("que su misión principal", "that their main mission"), ("era cuidar del hogar", "was to look after the home"), ("y de los hijos.", "and the children"),
        ("A pesar de ello,", "Despite this"), ("muchas mujeres trabajaban", "many women worked"), ("en fábricas y en el campo", "in factories and in the countryside / fields"),
        ("para mantener a sus familias,", "to support their families"), ("y en los años sesenta", "and in the sixties"), ("empezaron a estudiar", "began to study"),
        ("en la universidad.", "at university")], d=4),
    TR("TE-04", "trans-en", ["integracion"], "Translate the following text about learning the language into English.", [
        ("Para muchos inmigrantes,", "For many immigrants"), ("aprender el idioma", "learning the language"), ("es el primer paso", "is the first step"),
        ("hacia la integración.", "towards integration"), ("En los barrios de Barcelona,", "In the neighbourhoods of Barcelona"), ("varias asociaciones ofrecen", "several associations offer"),
        ("clases gratuitas de español y catalán", "free classes in Spanish and Catalan"), ("a personas de todas las edades.", "to people of all ages"), ("Amina, que llegó de Marruecos", "Amina, who arrived from Morocco"),
        ("hace dos años,", "two years ago"), ("explica que", "explains that"), ("al principio no entendía", "at first she did not understand"), ("lo que le decían", "what people said to her"),
        ("en el mercado.", "at the market"), ("Ahora ayuda a su hijo", "Now she helps her son"), ("con los deberes", "with his homework"), ("y ha encontrado trabajo", "and has found work / a job"),
        ("en una tienda.", "in a shop"), ("'Hablar el idioma", "'Speaking the language"), ("me ha cambiado la vida',", "has changed my life'")], d=3),
]
