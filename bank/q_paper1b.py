"""9SP0 Paper 1 practice, set 2: listening, reading and translation into English (format as q_paper1.py)."""
from gen.model import Q
from bank.q_paper1 import mc, S, TR

QUESTIONS = [
    # ================================================================ SECTION A: LISTENING
    Q("L-11", "familia", [
        S("(a) ¿Qué ha cambiado en el número de personas que viven solas?", 1, ["ha aumentado / hay más de cinco millones de hogares unipersonales"], d=2),
        S("(b) ¿Quiénes son la mayoría de las personas que viven solas? Da dos ideas.", 2, ["mayores de 65 años", "mujeres / viudas", "jóvenes profesionales en las ciudades"], d=3),
        S("(c) ¿Qué problema menciona la psicóloga?", 1, ["la soledad no deseada / el aislamiento afecta a la salud"], d=3),
        S("(d) ¿Qué hace el programa de Madrid?", 1, ["voluntarios llaman o visitan a mayores que viven solos / jóvenes comparten piso con mayores"], d=3),
    ], title="Texto – Vivir solo", kind="listen", intro="Escucha este reportaje sobre los hogares unipersonales. Contesta las preguntas en español.",
      audio="En España ya hay más de cinco millones de hogares en los que vive una sola persona, y la cifra no deja de crecer. La mayoría son personas "
            "mayores de sesenta y cinco años, sobre todo mujeres viudas, aunque también aumentan los jóvenes profesionales que eligen vivir solos en las "
            "grandes ciudades. Para la psicóloga Ana Robles, el problema no es vivir solo, sino la soledad no deseada: 'El aislamiento afecta a la salud "
            "tanto como fumar.' Por eso, el Ayuntamiento de Madrid ha puesto en marcha un programa en el que estudiantes universitarios comparten piso con "
            "personas mayores a cambio de compañía, y voluntarios llaman cada semana a quienes viven solos."),
    Q("L-12", "musica", [
        mc("(i) El festival …", ["se celebra en una gran ciudad.", "se celebra en un pueblo de menos de mil habitantes.", "es solo de música clásica.", "es gratuito."], "B", d=2),
        mc("(ii) Según el alcalde, el festival …", ["ha traído problemas de ruido.", "ha ayudado a frenar la despoblación.", "ha costado demasiado dinero.", "atrae sobre todo a turistas extranjeros."], "B", d=3),
        mc("(iii) Los artistas que tocan …", ["son todos famosos.", "cantan solo en inglés.", "son en su mayoría grupos jóvenes españoles.", "son vecinos del pueblo."], "C", d=3),
        mc("(iv) La organizadora cree que …", ["la música puede devolver la vida al medio rural.", "el festival debe trasladarse a la capital.", "hay demasiados festivales en España.", "los jóvenes no van a conciertos."], "A", d=3),
    ], title="Texto – Un festival contra la despoblación", kind="listen",
      intro="Escucha este reportaje sobre un festival de música. Pon una X en la casilla apropiada.",
      audio="Cada verano, un pueblo de Soria con apenas ochocientos habitantes recibe a miles de jóvenes durante tres días de conciertos. 'Antes del "
            "festival, aquí solo quedaban personas mayores. Ahora tres familias jóvenes se han instalado en el pueblo y hemos vuelto a abrir la escuela,' "
            "explica el alcalde. La mayoría de los artistas son grupos jóvenes españoles de pop e indie que buscan un público nuevo. Para Lucía Gil, la "
            "organizadora, el objetivo va más allá de la música: 'Queremos demostrar que la cultura puede devolver la vida al medio rural y que vivir en "
            "un pueblo no significa renunciar a nada.'"),
    Q("L-13", "medios", [
        S("(a) ¿Qué porcentaje de jóvenes se informa principalmente por las redes sociales?", 1, ["más del 60% / seis de cada diez"], d=2),
        S("(b) ¿Qué riesgos tiene esto según el periodista? Da dos ideas.", 2, ["noticias falsas / bulos", "solo ven opiniones parecidas a las suyas / burbuja", "titulares sin contexto"], d=3),
        S("(c) ¿Qué hace la plataforma de verificación?", 1, ["comprueba si las noticias que circulan son verdaderas o falsas"], d=3),
        S("(d) ¿Qué propone la profesora?", 1, ["enseñar a los alumnos a comprobar las fuentes / educación mediática en las escuelas"], d=3),
    ], title="Texto – Jóvenes y noticias", kind="listen", intro="Escucha este programa sobre cómo se informan los jóvenes. Contesta las preguntas en español.",
      audio="Más del sesenta por ciento de los jóvenes españoles se informa principalmente a través de las redes sociales, según un estudio reciente. "
            "Para el periodista Carlos Prieto, esto tiene riesgos: 'Las noticias falsas se difunden más rápido que la verdad, y los algoritmos nos "
            "muestran solo opiniones parecidas a las nuestras.' Plataformas como Maldita se dedican a comprobar si las noticias que circulan son "
            "verdaderas. La profesora Marta Sanz va más lejos: 'Hay que enseñar en las escuelas a comprobar las fuentes antes de compartir nada.'"),
    Q("L-14", "festivales", [
        S("(a) ¿Cuándo se celebra la Semana Santa en Sevilla?", 1, ["en marzo o abril / la semana antes de Pascua"], d=2),
        S("(b) ¿Qué hacen los costaleros?", 1, ["llevan los pasos / las imágenes sobre los hombros / el cuello"], d=2),
        S("(c) ¿Por qué participa Javier aunque no es religioso? Da dos ideas.", 2, ["es una tradición familiar / su abuelo y su padre lo hacían", "por el ambiente / la emoción",
                                                                                    "sentimiento de pertenencia al barrio"], d=3),
        S("(d) ¿Qué problema causa el turismo según la vecina?", 1, ["las calles están tan llenas que es peligroso / no se puede pasar"], d=3),
    ], title="Texto – La Semana Santa sevillana", kind="listen", intro="Escucha este reportaje sobre la Semana Santa. Contesta las preguntas en español.",
      audio="La Semana Santa de Sevilla, que se celebra en marzo o abril, la semana antes de Pascua, reúne a más de un millón de personas. Los costaleros "
            "llevan sobre el cuello los enormes pasos con las imágenes durante horas. Javier, de veinticuatro años, no es creyente, pero sale cada año: "
            "'Lo hacían mi abuelo y mi padre. Es una tradición de familia y una emoción que no se puede explicar; me siento parte de mi barrio.' Sin "
            "embargo, una vecina del centro se queja: 'Con tantos turistas, las calles están tan llenas que a veces es peligroso.'"),
    Q("L-15", "inmigracion-impacto", [
        mc("(i) En los invernaderos de Almería …", ["casi no trabajan inmigrantes.", "trabajan miles de inmigrantes.", "solo trabajan jóvenes españoles.", "se usan solo máquinas."], "B", d=2),
        mc("(ii) Ahmed llegó a España …", ["con un contrato de trabajo.", "en patera hace quince años.", "para estudiar.", "con su familia en avión."], "B", d=3),
        mc("(iii) Hoy Ahmed …", ["ha vuelto a Marruecos.", "tiene su propia empresa agrícola.", "trabaja en un hotel.", "está en paro."], "B", d=3),
        mc("(iv) Según el economista, sin inmigrantes …", ["la agricultura almeriense no podría funcionar.", "habría más empleo para los españoles.", "los precios bajarían.", "nada cambiaría."], "A", d=3),
    ], title="Texto – El mar de plástico", kind="listen", intro="Escucha este reportaje sobre la agricultura en Almería. Pon una X en la casilla apropiada.",
      audio="En los invernaderos de Almería, el llamado mar de plástico, trabajan miles de inmigrantes, la mayoría de Marruecos y de países subsaharianos. "
            "Ahmed llegó en patera hace quince años sin papeles ni dinero. 'Al principio dormía en una chabola y trabajaba diez horas al día,' recuerda. "
            "Hoy tiene su propia empresa agrícola y da trabajo a doce personas. Según un economista de la Universidad de Almería, sin la mano de obra "
            "inmigrante la agricultura de la provincia, que exporta frutas y verduras a toda Europa, simplemente no podría funcionar."),
    Q("L-16", "integracion", [
        S("(a) ¿Cuántas nacionalidades hay en el colegio?", 1, ["más de veinte / 23"], d=2),
        S("(b) ¿Qué hace el colegio para ayudar a los alumnos recién llegados? Da dos ideas.", 2, ["clases de español / aula de acogida", "un compañero que les ayuda / alumno tutor", "mediadores para las familias"], d=3),
        S("(c) ¿Qué dificultad tienen muchas familias según la directora?", 1, ["horarios de trabajo largos / no pueden ayudar con los deberes / no hablan español"], d=3),
        S("(d) ¿Qué opina Yasmina del colegio?", 1, ["le ha ayudado a integrarse / tiene amigas de todas partes / se siente de aquí"], d=3),
    ], title="Texto – Un colegio de veintitrés nacionalidades", kind="listen", intro="Escucha este reportaje sobre un colegio de Madrid. Contesta las preguntas en español.",
      audio="En este colegio del barrio madrileño de Lavapiés estudian niños de veintitrés nacionalidades. Los alumnos que llegan sin hablar español pasan "
            "unos meses en un aula de acogida y cada uno tiene un compañero que le ayuda los primeros días. 'Muchas familias trabajan muchas horas y no "
            "pueden ayudar con los deberes, por eso tenemos mediadores que hablan árabe y chino,' explica la directora. Yasmina, de doce años, llegó de "
            "Marruecos con seis: 'Aquí tengo amigas de todas partes. Me siento de aquí.'"),
    Q("L-17", "reaccion", [
        S("(a) ¿Qué récord se batió en Canarias?", 1, ["llegaron más de 40,000 personas en un año / récord de llegadas de cayucos"], d=2),
        S("(b) ¿Por qué es peligrosa la ruta atlántica? Da dos ideas.", 2, ["el viaje es muy largo / varios días en el mar", "las olas / el mal tiempo", "embarcaciones precarias / falta de agua y comida"], d=3),
        S("(c) ¿Qué pide el gobierno canario?", 1, ["que los menores no acompañados se repartan entre las otras comunidades / más ayuda del Estado"], d=3),
        S("(d) ¿Cómo han reaccionado muchos vecinos de El Hierro?", 1, ["con solidaridad / ayudando a los recién llegados con ropa y comida"], d=3),
    ], title="Texto – La ruta canaria", kind="listen", intro="Escucha este reportaje sobre la llegada de cayucos a Canarias. Contesta las preguntas en español.",
      audio="Canarias batió en 2024 el récord de llegadas por mar, con más de cuarenta mil personas en un solo año. La ruta atlántica es una de las más "
            "peligrosas del mundo: los cayucos tardan varios días en llegar desde Senegal o Mauritania, con olas enormes y sin apenas agua ni comida. El "
            "gobierno canario pide que los menores no acompañados se repartan entre las demás comunidades autónomas, porque los centros de las islas "
            "están desbordados. En la pequeña isla de El Hierro, sin embargo, muchos vecinos han respondido con solidaridad, llevando ropa y comida al "
            "puerto."),
    Q("L-18", "guerra-civil", [
        mc("(i) El bombardeo de Guernica ocurrió …", ["en 1936.", "en abril de 1937.", "al final de la guerra.", "en 1939."], "B", d=2),
        mc("(ii) Los aviones eran …", ["republicanos.", "alemanes e italianos.", "franceses.", "soviéticos."], "B", d=2),
        mc("(iii) El régimen de Franco …", ["reconoció el bombardeo inmediatamente.", "acusó a los republicanos de quemar la ciudad.", "pidió perdón.", "nunca habló del tema."], "B", d=3),
        mc("(iv) El cuadro de Picasso …", ["se pintó en Guernica.", "llegó a España después de la muerte de Franco.", "está en París.", "fue destruido."], "B", d=3),
    ], title="Texto – Guernica", kind="listen", intro="Escucha este documental sobre Guernica. Pon una X en la casilla apropiada.",
      audio="El veintiséis de abril de 1937, día de mercado, aviones de la Legión Cóndor alemana y de la aviación italiana bombardearon durante horas la "
            "villa vasca de Guernica. Durante décadas, el régimen de Franco negó los hechos y acusó a los republicanos de haber quemado la ciudad ellos "
            "mismos. Picasso pintó su famoso cuadro para la Exposición Internacional de París y se negó a que viajara a España mientras no hubiera "
            "democracia. Por eso el Guernica no llegó a Madrid hasta 1981, seis años después de la muerte del dictador."),
    Q("L-19", "dictadura", [
        S("(a) ¿Adónde emigraron muchos españoles en los años sesenta?", 1, ["a Alemania, Francia o Suiza / a Europa"], d=2),
        S("(b) ¿Por qué se fue el padre de Carmen? Da dos ideas.", 2, ["no había trabajo en su pueblo", "para ganar más dinero / mandar dinero a la familia", "para comprar una casa"], d=3),
        S("(c) ¿Qué era lo más difícil para él?", 1, ["estar lejos de su familia / no hablar el idioma"], d=3),
        S("(d) ¿Qué importancia tuvo el dinero de los emigrantes para España?", 1, ["ayudó al desarrollo económico / financió el 'milagro económico'"], d=4),
    ], title="Texto – Los emigrantes de los sesenta", kind="listen", intro="Escucha este testimonio sobre la emigración española. Contesta las preguntas en español.",
      audio="En los años sesenta, casi dos millones de españoles emigraron a Alemania, Francia y Suiza. Carmen recuerda cuando su padre se marchó de su "
            "pueblo de Jaén: 'En el pueblo no había trabajo. Se fue a una fábrica de coches en Alemania para ganar más y mandarnos dinero cada mes. Lo "
            "más duro para él era estar lejos de nosotros y no entender el idioma.' Los historiadores explican que el dinero que enviaban los emigrantes, "
            "junto con el turismo, fue clave para el llamado milagro económico español."),
    Q("L-20", "transicion", [
        S("(a) ¿Qué ocurrió el 23 de febrero de 1981?", 1, ["un intento de golpe de Estado / guardias civiles entraron en el Congreso"], d=2),
        S("(b) ¿Qué hizo el teniente coronel Tejero?", 1, ["entró en el Congreso con guardias civiles armados / disparó al techo"], d=2),
        S("(c) ¿Por qué fue importante el discurso del rey? Da dos ideas.", 2, ["defendió la Constitución / la democracia", "los militares retiraron su apoyo al golpe", "el golpe fracasó"], d=3),
        S("(d) ¿Qué opinan hoy algunos historiadores?", 1, ["que el papel del rey no está del todo claro / falta información"], d=4),
    ], title="Texto – El 23-F", kind="listen", intro="Escucha este programa sobre el intento de golpe de 1981. Contesta las preguntas en español.",
      audio="El veintitrés de febrero de 1981, el teniente coronel Antonio Tejero entró en el Congreso de los Diputados con un grupo de guardias civiles "
            "armados y disparó al techo durante la votación del nuevo presidente. Durante horas, España no supo qué iba a pasar. Pasada la una de la "
            "madrugada, el rey Juan Carlos apareció en televisión defendiendo la Constitución, y los militares que dudaban retiraron su apoyo; el golpe "
            "fracasó. Sin embargo, algunos historiadores creen que todavía hoy el papel exacto del rey aquella noche no está del todo claro."),
    # ================================================================ SECTION B: READING
    Q("R-11", "familia", [
        S("(a) ¿Qué ley se aprobó en 2005?", 1, ["la ley del matrimonio entre personas del mismo sexo / el matrimonio igualitario"], d=2),
        S("(b) ¿Qué posición ocupaba España entonces?", 1, ["fue el tercer país del mundo en aprobarla"], d=2),
        S("(c) ¿Qué argumentaban los opositores? Da dos ideas.", 2, ["el matrimonio es entre un hombre y una mujer", "afectaría a los niños", "la Iglesia se opuso / manifestaciones"], d=3),
        S("(d) ¿Qué muestran las encuestas de hoy?", 1, ["la gran mayoría de los españoles apoya la ley / más del 80%"], d=3),
    ], title="El matrimonio igualitario", kind="read",
      intro="Lee este artículo sobre el matrimonio igualitario. Contesta las preguntas en español.<br><br>"
            "<i>En 2005 España se convirtió en el tercer país del mundo, después de los Países Bajos y Bélgica, en aprobar el matrimonio entre personas del "
            "mismo sexo. La ley provocó grandes manifestaciones apoyadas por la Iglesia católica: sus opositores defendían que el matrimonio debía ser "
            "entre un hombre y una mujer y que la adopción por parejas homosexuales afectaría a los niños. El Tribunal Constitucional confirmó la ley en "
            "2012. Hoy, las encuestas muestran que más del ochenta por ciento de los españoles la apoya, y Madrid celebra cada verano una de las "
            "fiestas del Orgullo más grandes de Europa.</i>"),
    Q("R-12", "trabajo", [
        mc("(i) Según el texto, la brecha salarial …", ["ha desaparecido.", "sigue existiendo.", "es mayor que en el resto de Europa.", "solo afecta a las jóvenes."], "B", d=2),
        mc("(ii) Una causa es que las mujeres …", ["trabajan más horas.", "tienen más contratos a tiempo parcial.", "tienen menos estudios.", "prefieren trabajar en casa."], "B", d=3),
        mc("(iii) Desde 2021 los permisos de nacimiento …", ["son iguales para padres y madres.", "solo existen para las madres.", "duran un año.", "se pueden transferir."], "A", d=3),
        mc("(iv) Según la autora, el mayor obstáculo es …", ["la ley.", "la falta de guarderías.", "los estereotipos culturales.", "la crisis económica."], "C", d=4),
    ], title="La brecha salarial", kind="read", intro="Lee este texto sobre la igualdad en el trabajo. Pon una X en la casilla apropiada.<br><br>"
            "<i>Aunque las españolas tienen hoy más títulos universitarios que los hombres, la brecha salarial sigue existiendo. Una de sus causas es que las "
            "mujeres ocupan tres de cada cuatro contratos a tiempo parcial, muchas veces para cuidar de hijos o de familiares mayores. Desde 2021, los "
            "permisos por nacimiento son iguales e intransferibles para padres y madres, dieciséis semanas cada uno, una de las leyes más avanzadas de "
            "Europa. Sin embargo, para la autora de este artículo, el mayor obstáculo no es la ley sino la cultura: 'Mientras sigamos pensando que cuidar "
            "es cosa de mujeres, la igualdad será solo un papel.'</i>"),
    Q("R-13", "turismo", [
        S("(a) ¿Qué es la 'España vaciada'?", 1, ["las zonas del interior que han perdido población / pueblos casi vacíos"], d=2),
        S("(b) ¿Cómo puede ayudar el turismo rural? Da dos ideas.", 2, ["crea empleo", "mantiene abiertos negocios / servicios", "se recuperan casas antiguas / se conserva el patrimonio"], d=3),
        S("(c) ¿Qué problema menciona el texto?", 1, ["el empleo es estacional / solo en verano y fines de semana"], d=3),
        S("(d) ¿Qué necesitan los pueblos además del turismo?", 1, ["internet de alta velocidad / servicios como escuelas y médicos"], d=3),
    ], title="Turismo rural y España vaciada", kind="read",
      intro="Lee este artículo sobre el turismo rural. Contesta las preguntas en español.<br><br>"
            "<i>La llamada 'España vaciada' son las comarcas del interior, sobre todo en Soria, Teruel o Cuenca, que han perdido gran parte de su población. "
            "El turismo rural se presenta como una solución: las casas rurales crean empleo, mantienen abiertos bares y tiendas y permiten recuperar "
            "viviendas antiguas. Sin embargo, el trabajo es sobre todo estacional, en verano y los fines de semana. Los expertos insisten en que, para que "
            "la gente se quede, los pueblos necesitan algo más que visitantes: internet de alta velocidad, escuelas y médicos.</i>"),
    Q("R-14", "musica", [
        mc("(i) El flamenco …", ["nació en Madrid.", "es Patrimonio Inmaterial de la Humanidad.", "solo se baila.", "se toca sin guitarra."], "B", d=2),
        mc("(ii) Sus orígenes …", ["son solo gitanos.", "mezclan influencias gitanas, árabes, judías y andaluzas.", "son recientes.", "están en América."], "B", d=3),
        mc("(iii) Algunos puristas critican a Rosalía porque …", ["no canta en español.", "mezcla el flamenco con la música urbana.", "no es andaluza.", "no tiene éxito."], "B", d=3),
        mc("(iv) Según el texto, la fusión …", ["ha acercado el flamenco a los jóvenes.", "ha destruido el flamenco.", "está prohibida.", "no interesa a nadie."], "A", d=3),
    ], title="El flamenco del siglo XXI", kind="read", intro="Lee este artículo sobre el flamenco. Pon una X en la casilla apropiada.<br><br>"
            "<i>Declarado Patrimonio Inmaterial de la Humanidad por la UNESCO en 2010, el flamenco nació en Andalucía de la mezcla de influencias gitanas, "
            "árabes, judías y andaluzas. Hoy vive una nueva época gracias a artistas como Rosalía, que combina el cante tradicional con ritmos urbanos y "
            "electrónicos. Algunos puristas la critican por mezclar el flamenco con la música urbana y considerar que pierde su esencia, pero otros "
            "recuerdan que el flamenco siempre ha sido fusión. Lo que nadie discute es que muchos jóvenes que nunca lo habían escuchado ahora lo descubren.</i>"),
    Q("R-15", "medios", [
        S("(a) ¿Qué son los 'influencers' según el texto?", 1, ["personas con muchos seguidores en las redes que influyen en sus opiniones / compras"], d=2),
        S("(b) ¿Qué quieren ser muchos niños españoles?", 1, ["youtubers / influencers"], d=2),
        S("(c) ¿Qué obliga a hacer la nueva ley? Da dos ideas.", 2, ["identificar la publicidad", "registrarse / cumplir las normas de los medios audiovisuales", "proteger a los menores"], d=4),
        S("(d) ¿Qué preocupa a los psicólogos?", 1, ["el efecto en la autoestima de los jóvenes / la comparación con vidas perfectas"], d=3),
    ], title="Los influencers", kind="read", intro="Lee este artículo sobre los influencers. Contesta las preguntas en español.<br><br>"
            "<i>Los influencers, personas con miles o millones de seguidores en las redes sociales, se han convertido en los nuevos líderes de opinión: "
            "recomiendan productos, viajes y hasta ideas políticas. Una encuesta reveló que muchos niños españoles quieren ser youtubers de mayores. Desde "
            "2024, los influencers con más ingresos y seguidores tienen que identificar claramente la publicidad, inscribirse en un registro y respetar las "
            "normas de protección de menores, como las televisiones. Los psicólogos, por su parte, alertan del efecto en la autoestima de los "
            "adolescentes que se comparan con vidas aparentemente perfectas.</i>"),
    Q("R-16", "inmigracion-impacto", [
        mc("(i) La población nacida en el extranjero …", ["ha bajado.", "supera ya el 18%.", "es del 5%.", "vive solo en Madrid."], "B", d=2),
        mc("(ii) Sin inmigración, la población española …", ["habría crecido igual.", "habría disminuido.", "sería más joven.", "no cambiaría."], "B", d=3),
        mc("(iii) Los trabajadores extranjeros …", ["no pagan impuestos.", "contribuyen a pagar las pensiones.", "trabajan solo en el turismo.", "quitan empleo a los españoles."], "B", d=3),
        mc("(iv) El Banco de España calcula que …", ["España necesitará millones de trabajadores extranjeros.", "hay demasiados inmigrantes.", "la inmigración no tiene efecto.", "las pensiones están garantizadas."], "A", d=4),
    ], title="Inmigración y pensiones", kind="read", intro="Lee este artículo. Pon una X en la casilla apropiada.<br><br>"
            "<i>Más del dieciocho por ciento de las personas que viven en España nació en otro país. Sin la inmigración, la población española habría "
            "disminuido en la última década, ya que mueren más personas de las que nacen. Los trabajadores extranjeros cotizan a la Seguridad Social y "
            "contribuyen así a pagar las pensiones de una población cada vez más envejecida. El Banco de España calcula que el país necesitará millones de "
            "trabajadores extranjeros en las próximas décadas para mantener la relación entre trabajadores y pensionistas.</i>"),
    Q("R-17", "integracion", [
        S("(a) ¿Qué significa 'sin papeles'?", 1, ["personas que viven en España sin permiso de residencia / en situación irregular"], d=2),
        S("(b) ¿Por qué es difícil salir de esa situación? Da dos ideas.", 2, ["hay que vivir tres años en España / arraigo", "se necesita un contrato de trabajo", "no pueden trabajar legalmente mientras tanto"], d=4),
        S("(c) ¿Qué riesgo tienen estas personas en el trabajo?", 1, ["explotación / sueldos muy bajos / sin derechos"], d=3),
        S("(d) ¿Qué pidió la iniciativa popular?", 1, ["una regularización extraordinaria de medio millón de personas"], d=3),
    ], title="Los sin papeles", kind="read", intro="Lee este artículo. Contesta las preguntas en español.<br><br>"
            "<i>Se calcula que en España viven cerca de medio millón de personas 'sin papeles', es decir, sin permiso de residencia. Salir de esta situación "
            "es difícil: la vía más común, el arraigo, exige demostrar que se ha vivido en España durante años y tener una oferta de trabajo, aunque "
            "mientras tanto no se puede trabajar legalmente. Muchos acaban en la economía sumergida, expuestos a la explotación y a sueldos muy bajos. En "
            "2024 una iniciativa popular, firmada por más de seiscientas mil personas, pidió al Congreso una regularización extraordinaria.</i>"),
    Q("R-18", "reaccion", [
        mc("(i) Según la encuesta, la inmigración …", ["no preocupa a nadie.", "es una de las principales preocupaciones.", "es vista solo como positiva.", "no se menciona."], "B", d=2),
        mc("(ii) Los jóvenes …", ["tienen una opinión más positiva que los mayores.", "son los más contrarios.", "no responden.", "piensan igual que los mayores."], "A", d=3),
        mc("(iii) Las ONG denuncian …", ["el aumento de los delitos de odio.", "la falta de inmigrantes.", "el exceso de ayudas.", "la policía."], "A", d=3),
        mc("(iv) El texto concluye que …", ["la convivencia es buena en la mayoría de los barrios.", "hay conflictos en todas partes.", "la inmigración debe parar.", "los medios no influyen."], "A", d=4),
    ], title="Opinión pública e inmigración", kind="read", intro="Lee este artículo. Pon una X en la casilla apropiada.<br><br>"
            "<i>La inmigración ha pasado a ser una de las principales preocupaciones de los españoles, según el último barómetro del CIS, en parte por la "
            "llegada de cayucos a Canarias y por el discurso de algunos partidos. Los jóvenes, que han crecido en aulas diversas, tienen una opinión más "
            "positiva que las personas mayores. Las ONG denuncian que los delitos de odio han aumentado en los últimos años, sobre todo en internet. Aun "
            "así, los sociólogos subrayan que en la mayoría de los barrios la convivencia es buena y que los conflictos son la excepción.</i>"),
    Q("R-19", "guerra-civil", [
        S("(a) ¿Quiénes formaban las Brigadas Internacionales?", 1, ["voluntarios de muchos países / unos 35,000 extranjeros"], d=2),
        S("(b) ¿Por qué vinieron a España? Da dos ideas.", 2, ["para luchar contra el fascismo", "para defender la República / la democracia", "por sus ideas políticas (comunistas, socialistas)"], d=3),
        S("(c) ¿Cuándo se fueron?", 1, ["en 1938 / antes del final de la guerra"], d=3),
        S("(d) ¿Qué escritor británico participó en la guerra?", 1, ["George Orwell (Homenaje a Cataluña)"], d=2),
    ], title="Las Brigadas Internacionales", kind="read", intro="Lee este texto. Contesta las preguntas en español.<br><br>"
            "<i>Unos treinta y cinco mil voluntarios de más de cincuenta países formaron las Brigadas Internacionales. Muchos eran obreros comunistas o "
            "socialistas que veían en España la primera batalla contra el fascismo y querían defender la República. Participaron en la defensa de Madrid y "
            "en batallas como el Jarama. En 1938 el gobierno republicano decidió retirarlas con la esperanza de que Alemania e Italia retiraran también "
            "sus tropas. Entre los extranjeros que lucharon en España estuvo el escritor británico George Orwell, que contó su experiencia en "
            "'Homenaje a Cataluña'.</i>"),
    Q("R-20", "transicion", [
        mc("(i) La Constitución de 1978 …", ["fue aprobada en referéndum.", "fue escrita por Franco.", "nunca se votó.", "solo fue aprobada por el rey."], "A", d=2),
        mc("(ii) Los 'padres de la Constitución' …", ["eran todos del mismo partido.", "representaban a fuerzas políticas diferentes.", "eran militares.", "eran extranjeros."], "B", d=3),
        mc("(iii) El Estado de las autonomías …", ["eliminó las regiones.", "dio autogobierno a las comunidades.", "solo afecta a Cataluña.", "se creó en 2000."], "B", d=3),
        mc("(iv) Hoy algunos piden …", ["reformar la Constitución.", "volver a la dictadura.", "eliminar el Congreso.", "prohibir los referendos."], "A", d=3),
    ], title="La Constitución de 1978", kind="read", intro="Lee este artículo. Pon una X en la casilla apropiada.<br><br>"
            "<i>La Constitución española fue aprobada en referéndum el seis de diciembre de 1978 con casi el noventa por ciento de votos a favor. La "
            "redactaron siete 'padres de la Constitución' que representaban fuerzas políticas muy distintas, desde antiguos franquistas hasta comunistas "
            "y nacionalistas catalanes. El texto creó una monarquía parlamentaria y el Estado de las autonomías, que dio autogobierno a las diecisiete "
            "comunidades. Más de cuarenta años después, algunos partidos piden reformarla para adaptarla a los problemas de hoy.</i>"),
    # ================================================================ SECTION C: TRANSLATION INTO ENGLISH
    TR("TE-11", "trans-en", ["familia"], "Translate the following text about grandparents into English.", [
        ("En muchas familias españolas", "In many Spanish families"), ("los abuelos cuidan", "grandparents look after"), ("de sus nietos", "their grandchildren"),
        ("mientras los padres trabajan.", "while the parents work"), ("Durante la crisis económica,", "During the economic crisis"), ("sus pensiones", "their pensions"),
        ("ayudaron a miles de hogares", "helped thousands of households"), ("a llegar a fin de mes.", "to make ends meet"), ("Sin embargo,", "However"),
        ("algunos expertos advierten", "some experts warn"), ("que muchos abuelos", "that many grandparents"), ("se sienten agotados", "feel exhausted"),
        ("porque nadie les pregunta", "because nobody asks them"), ("si quieren hacerlo.", "whether they want to do it"), ("Si hubiera más guarderías públicas,", "If there were more public nurseries"),
        ("las familias", "families"), ("no dependerían tanto", "would not depend so much"), ("de ellos.", "on them"), ("Aun así,", "Even so"), ("la mayoría dice que lo hace con gusto.", "most say they are happy to do it")], d=4),
    TR("TE-12", "trans-en", ["turismo"], "Translate the following text about tourism in the Balearic Islands into English.", [
        ("El verano pasado,", "Last summer"), ("miles de residentes de Mallorca", "thousands of residents of Majorca"), ("salieron a la calle", "took to the streets"),
        ("para protestar contra", "to protest against"), ("el turismo de masas.", "mass tourism"), ("Se quejan de que", "They complain that"), ("los alquileres han subido tanto", "rents have risen so much"),
        ("que muchos trabajadores", "that many workers"), ("tienen que vivir en caravanas.", "have to live in caravans"), ("El gobierno regional", "The regional government"),
        ("ha prometido limitar", "has promised to limit"), ("el número de cruceros", "the number of cruise ships"), ("y de pisos turísticos,", "and tourist flats"),
        ("pero los empresarios", "but business owners"), ("recuerdan que", "point out that"), ("el turismo representa", "tourism accounts for"), ("casi la mitad", "almost half"),
        ("de la economía de las islas.", "of the islands' economy"), ("Encontrar un equilibrio", "Finding a balance"), ("no será fácil.", "will not be easy")], d=4),
    TR("TE-13", "trans-en", ["dictadura"], "Translate the following text about life under Franco into English.", [
        ("Durante la dictadura,", "During the dictatorship"), ("las mujeres casadas", "married women"), ("necesitaban el permiso de su marido", "needed their husband's permission"),
        ("para abrir una cuenta bancaria", "to open a bank account"), ("o para trabajar.", "or to work"), ("La escuela separaba", "School separated"), ("a los niños y a las niñas,", "boys and girls"),
        ("y a ellas", "and girls"), ("se les enseñaba", "were taught"), ("a ser buenas esposas y madres.", "to be good wives and mothers"), ("La Sección Femenina", "The Sección Femenina / Women's Section"),
        ("organizaba cursos", "organised courses"), ("que eran obligatorios", "which were compulsory"), ("para obtener el pasaporte.", "to obtain a passport"), ("Mi abuela recuerda", "My grandmother remembers"),
        ("que no pudo ir a la universidad", "that she could not go to university"), ("aunque era la mejor de su clase,", "although she was the best in her class"),
        ("porque su padre pensaba", "because her father thought"), ("que no le haría falta.", "that she would not need it"), ("Nunca se lo perdonó.", "She never forgave him (for it)")], d=5),
    TR("TE-14", "trans-en", ["integracion"], "Translate the following text about learning Spanish into English.", [
        ("Cuando llegué a Valencia", "When I arrived in Valencia"), ("hace cinco años,", "five years ago"), ("no sabía ni una palabra de español.", "I did not know a single word of Spanish"),
        ("Una asociación de vecinos", "A residents' association"), ("me ofreció clases gratuitas", "offered me free classes"), ("dos tardes a la semana.", "two afternoons a week"),
        ("Al principio", "At first"), ("me daba vergüenza hablar", "I was embarrassed to speak"), ("porque cometía muchos errores,", "because I made a lot of mistakes"),
        ("pero mis compañeros de trabajo", "but my colleagues"), ("tenían mucha paciencia.", "were very patient"), ("Ahora trabajo", "Now I work"), ("como enfermero", "as a nurse"),
        ("y ayudo a otros inmigrantes", "and I help other immigrants"), ("a rellenar los formularios", "to fill in the forms"), ("que tanto me costaron a mí.", "that I found so difficult"),
        ("Sé que", "I know that"), ("sin aquellas clases", "without those classes"), ("nunca habría encontrado", "I would never have found"), ("este trabajo.", "this job")], d=4),
    TR("TE-15", "trans-en", ["medios"], "Translate the following text about television into English.", [
        ("Hace veinte años,", "Twenty years ago"), ("las familias españolas", "Spanish families"), ("se reunían cada noche", "got together every night"), ("delante del televisor", "in front of the television"),
        ("para ver las noticias", "to watch the news"), ("o un concurso.", "or a quiz show"), ("Hoy cada miembro de la familia", "Today each member of the family"),
        ("ve lo que quiere", "watches what they want"), ("en su propia pantalla.", "on their own screen"), ("Las plataformas digitales", "Digital platforms"), ("han cambiado", "have changed"),
        ("la forma de consumir series,", "the way series are consumed"), ("y algunas producciones españolas", "and some Spanish productions"), ("han tenido éxito", "have been successful"),
        ("en todo el mundo.", "all over the world"), ("Sin embargo,", "However"), ("los canales tradicionales", "traditional channels"), ("siguen siendo los preferidos", "are still the favourite"),
        ("de las personas mayores,", "of older people"), ("que no se fían de internet.", "who do not trust the internet")], d=4),
    TR("TE-16", "trans-en", ["guerra-civil"], "Translate the following text about the Civil War into English.", [
        ("Cuando empezó la guerra", "When the war began"), ("en julio de 1936,", "in July 1936"), ("mi bisabuelo", "my great-grandfather"), ("tenía solo dieciocho años.", "was only eighteen"),
        ("Vivía en un pueblo", "He lived in a village"), ("que quedó en zona republicana,", "which ended up in the Republican zone"), ("así que lo llamaron a filas", "so he was called up"),
        ("aunque no le interesaba la política.", "although he was not interested in politics"), ("Su hermano mayor,", "His elder brother"), ("que trabajaba en otra provincia,", "who worked in another province"),
        ("luchó en el otro bando.", "fought on the other side"), ("Durante tres años", "For three years"), ("no supieron nada el uno del otro.", "they knew nothing of each other"),
        ("Cuando por fin se encontraron,", "When they finally met"), ("nunca hablaron de lo que habían vivido.", "they never talked about what they had been through"),
        ("Como tantas familias,", "Like so many families"), ("prefirieron el silencio", "they preferred silence"), ("al dolor", "to the pain"), ("de los recuerdos.", "of the memories"),
        ("Yo lo supe por mi abuela.", "I found out from my grandmother")], d=5),
    # ================================================================ PAPER 2 SECTION A: TRANSLATION INTO SPANISH
    TR("TS-11", "trans-es", ["trabajo"], "Traduce el texto siguiente al español.", [
        ("Many young Spaniards", "Muchos jóvenes españoles"), ("have had to emigrate", "han tenido que emigrar"), ("to find a job", "para encontrar (un) trabajo"),
        ("that matches their qualifications.", "que corresponda a su formación / sus estudios"), ("Laura, a doctor from Seville,", "Laura, una médica de Sevilla,"),
        ("has been working in London", "lleva trabajando en Londres / trabaja en Londres desde hace"), ("for six years.", "seis años"), ("She says that", "Dice que"),
        ("she would return tomorrow", "volvería mañana"), ("if she were offered", "si le ofrecieran / ofreciesen"), ("a permanent contract.", "un contrato fijo / indefinido"),
        ("Her parents miss her", "Sus padres la echan de menos"), ("and do not understand", "y no entienden"), ("why the government", "por qué el gobierno"),
        ("spent so much money", "gastó tanto dinero"), ("on her education", "en su formación / educación"), ("only for her to leave.", "para que luego se fuera / fuese"),
        ("Last year", "El año pasado"), ("fewer young people left", "se marcharon menos jóvenes"), ("than ever before.", "que nunca")], d=5, into="es"),
    TR("TS-12", "trans-es", ["festivales"], "Traduce el texto siguiente al español.", [
        ("Every July", "Cada mes de julio / Todos los julios"), ("thousands of tourists", "miles de turistas"), ("travel to Pamplona", "viajan a Pamplona"), ("to see the running of the bulls.", "para ver los encierros"),
        ("Many of them", "Muchos de ellos"), ("have read Hemingway's novel", "han leído la novela de Hemingway"), ("and want to experience", "y quieren vivir"), ("the atmosphere of the festival.", "el ambiente de la fiesta"),
        ("However,", "Sin embargo"), ("animal rights groups", "los grupos defensores de los animales"), ("organise a protest", "organizan una protesta"), ("the day before", "el día anterior"),
        ("and ask the town council", "y piden al ayuntamiento"), ("to ban the bullfights.", "que prohíba las corridas (de toros)"), ("The mayor has said", "El alcalde ha dicho"),
        ("that it is a tradition", "que es una tradición"), ("that will not disappear", "que no desaparecerá / va a desaparecer"), ("as long as", "mientras"), ("people continue to support it.", "la gente siga apoyándola"),
        ("The debate goes on.", "El debate continúa / sigue")], d=5, into="es"),
    TR("TS-13", "trans-es", ["inmigracion-impacto"], "Traduce el texto siguiente al español.", [
        ("Without immigrants,", "Sin (los) inmigrantes"), ("many villages in Spain", "muchos pueblos de España"), ("would already have disappeared.", "ya habrían desaparecido"),
        ("In a small town in Aragón,", "En un pueblo pequeño de Aragón"), ("the school was going to close", "la escuela iba a cerrar"), ("because there were only four pupils.", "porque solo había cuatro alumnos"),
        ("Then", "Entonces"), ("three families from Romania", "tres familias de Rumanía / rumanas"), ("and one from Colombia", "y una de Colombia / colombiana"), ("moved there", "se trasladaron allí / se mudaron allí"),
        ("to work on the farms.", "para trabajar en las granjas"), ("Now there are fifteen children", "Ahora hay quince niños"), ("and the baker has reopened his shop.", "y el panadero ha vuelto a abrir / ha reabierto su tienda"),
        ("The mayor hopes", "El alcalde espera"), ("that more families will come", "que vengan más familias"), ("next year.", "el año que viene / próximo"),
        ("He knows", "Sabe"), ("that the future of the village", "que el futuro del pueblo"), ("depends on them.", "depende de ellas"), ("It is that simple.", "Así de sencillo")], d=4, into="es"),
    TR("TS-14", "trans-es", ["musica"], "Traduce el texto siguiente al español.", [
        ("When I was young,", "Cuando era joven"), ("my parents listened to", "mis padres escuchaban"), ("Spanish pop groups", "grupos de pop españoles"), ("on the radio.", "en la radio"),
        ("Now my younger sister", "Ahora mi hermana menor / pequeña"), ("only listens to reggaeton", "solo escucha reguetón"), ("on her phone", "en su móvil"), ("and knows all the songs by heart.", "y se sabe todas las canciones de memoria"),
        ("My mother is worried", "A mi madre le preocupa / Mi madre está preocupada"), ("about the lyrics,", "por las letras"), ("which she thinks are sexist,", "que le parecen machistas"),
        ("but my sister says", "pero mi hermana dice"), ("that she only listens to them", "que solo las escucha"), ("to dance.", "para bailar"), ("I think that", "Creo que"),
        ("every generation", "cada generación"), ("has had music", "ha tenido una música"), ("that shocked its parents.", "que escandalizaba a sus padres"), ("Perhaps", "Quizás / Tal vez"),
        ("we will be the same.", "nosotros seremos iguales")], d=4, into="es"),
    TR("TS-15", "trans-es", ["guerra-civil"], "Traduce el texto siguiente al español.", [
        ("In 2019 the government decided", "En 2019 el gobierno decidió"), ("to move Franco's remains", "trasladar los restos de Franco"), ("from the Valley of the Fallen", "del Valle de los Caídos"),
        ("to a cemetery", "a un cementerio"), ("near Madrid.", "cerca de Madrid"), ("For the families of the victims,", "Para las familias de las víctimas"),
        ("it was an act of justice", "fue un acto de justicia"), ("they had been waiting for", "que habían estado esperando / que esperaban"), ("for decades.", "durante décadas"),
        ("Others thought", "Otros pensaron / creyeron"), ("that it was better", "que era mejor"), ("not to open old wounds.", "no abrir viejas heridas"), ("Thousands of people", "Miles de personas"),
        ("who were killed during the war", "que murieron / fueron asesinadas durante la guerra"), ("are still buried", "siguen enterradas"), ("in mass graves.", "en fosas comunes"),
        ("Their grandchildren want", "Sus nietos quieren"), ("to find them", "encontrarlos"), ("before it is too late.", "antes de que sea demasiado tarde"), ("Time is running out.", "Se acaba el tiempo")], d=5, into="es"),
    TR("TS-16", "trans-es", ["reaccion"], "Traduce el texto siguiente al español.", [
        ("Last weekend", "El fin de semana pasado"), ("a group of volunteers", "un grupo de voluntarios"), ("met at the port", "se reunió en el puerto"), ("to welcome", "para recibir / dar la bienvenida a"),
        ("the people who had arrived", "las personas que habían llegado"), ("by boat.", "en barco / en cayuco"), ("They gave them", "Les dieron"), ("dry clothes, water and food", "ropa seca, agua y comida"),
        ("while the Red Cross", "mientras la Cruz Roja"), ("checked their health.", "comprobaba / revisaba su estado de salud"), ("One volunteer explained", "Una voluntaria explicó"),
        ("that she had decided to help", "que había decidido ayudar"), ("after seeing on television", "después de ver en la televisión"), ("a child who had died", "a un niño que había muerto"),
        ("during the journey.", "durante el viaje / la travesía"), ("Not everyone agrees", "No todo el mundo está de acuerdo"), ("with what they do,", "con lo que hacen"),
        ("but they say", "pero dicen"), ("they will continue", "que seguirán / continuarán"), ("as long as they are needed.", "mientras se les necesite")], d=5, into="es"),
]
