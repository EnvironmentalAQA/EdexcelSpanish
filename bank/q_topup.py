"""9SP0 top-up (added 2026-12-10): a new reading text for each theme topic and a new essay title for each set work that had four."""
from gen.model import Q
from bank.q_paper1 import mc, S
from bank.q_paper2 import E

QUESTIONS = [
    # ================================================================ READING: Theme 1
    Q("R-21", "familia", [
        mc("(i) Según el texto, los abuelos españoles …", ["viven lejos de sus nietos.", "cuidan a menudo de sus nietos.", "no quieren ayudar.", "trabajan a tiempo completo."], "B", d=2),
        mc("(ii) Muchas familias dependen de los abuelos porque …", ["las guarderías son caras y los horarios largos.", "los padres no trabajan.", "lo exige la ley.", "los niños lo prefieren."], "A", d=3),
        mc("(iii) Un problema que menciona el texto es …", ["el aburrimiento.", "el cansancio de algunos abuelos.", "la falta de interés de los nietos.", "el precio de la vivienda."], "B", d=3),
        mc("(iv) Para los expertos, la relación con los nietos …", ["perjudica la salud de los mayores.", "es mala para los niños.", "beneficia a las dos generaciones.", "es cada vez menos frecuente."], "C", d=3),
    ], title="Los abuelos canguro", kind="read", intro="Lee este texto sobre los abuelos. Pon una X en la casilla apropiada.<br><br>"
        "<i>En España, casi la mitad de los abuelos cuida de sus nietos varias horas a la semana. Con guarderías caras y horarios laborales largos, muchas "
        "familias no podrían conciliar sin su ayuda. Sin embargo, algunos abuelos reconocen sentirse agotados, sobre todo cuando cuidan de los niños todos los "
        "días. Aun así, los expertos coinciden en que la relación beneficia a las dos generaciones: los mayores se sienten útiles y activos, y los niños "
        "aprenden de la experiencia de sus abuelos.</i>"),
    Q("R-22", "trabajo", [
        S("(a) ¿Qué porcentaje de jóvenes españoles está en paro, según el texto?", 1, ["casi el 27 % / más de uno de cada cuatro"], d=2),
        S("(b) ¿Por qué se van muchos jóvenes al extranjero? Da dos razones.", 2, ["no encuentran trabajo / hay mucho paro", "sueldos más altos", "contratos estables / mejores oportunidades"], d=3),
        S("(c) ¿Qué es la 'fuga de cerebros'?", 1, ["la salida de jóvenes muy preparados / con títulos a otros países"], d=3),
        S("(d) ¿Qué ofrece el plan del Gobierno?", 1, ["ayudas para volver / para que los jóvenes regresen a España"], d=3),
    ], title="La fuga de cerebros", kind="read", intro="Lee este artículo sobre los jóvenes y el empleo. Contesta las preguntas en español.<br><br>"
        "<i>Con una tasa de paro juvenil de casi el 27 %, muchos jóvenes españoles han decidido buscar fortuna en el extranjero. Alemania, el Reino Unido o "
        "los Países Bajos les ofrecen sueldos más altos y contratos estables. Es la llamada 'fuga de cerebros': España invierte en formar a ingenieros, "
        "médicos o científicos que después trabajan en otros países. Para frenarla, el Gobierno ha lanzado un plan de retorno con ayudas para quienes "
        "quieran volver, pero muchos dudan de que sea suficiente.</i>"),
    Q("R-23", "turismo", [
        mc("(i) El Camino de Santiago …", ["es una ruta nueva.", "atrae cada año a más peregrinos.", "solo se hace en coche.", "termina en Madrid."], "B", d=2),
        mc("(ii) Muchos peregrinos hacen el Camino …", ["solo por motivos religiosos.", "por motivos muy diversos.", "para ganar dinero.", "en un solo día."], "B", d=3),
        mc("(iii) Los pueblos del Camino …", ["han perdido población.", "se han beneficiado económicamente.", "no quieren peregrinos.", "han cerrado sus albergues."], "B", d=3),
        mc("(iv) Una preocupación actual es …", ["la masificación en algunos tramos.", "la falta de visitantes.", "el cierre de la catedral.", "el mal tiempo."], "A", d=3),
    ], title="El Camino de Santiago", kind="read", intro="Lee este texto sobre el turismo. Pon una X en la casilla apropiada.<br><br>"
        "<i>Cada año, más de 400.000 peregrinos llegan a Santiago de Compostela a pie o en bicicleta. Aunque el Camino tiene un origen religioso, hoy lo "
        "recorren personas de todo el mundo por motivos muy diversos: deporte, reflexión personal o simplemente conocer gente. Los pueblos del recorrido han "
        "visto nacer albergues, bares y tiendas, y algunos han frenado la despoblación. Sin embargo, en los últimos cien kilómetros la masificación preocupa "
        "a vecinos y autoridades.</i>"),
    Q("R-24", "musica", [
        S("(a) ¿Qué ha conseguido la música en español en los últimos años?", 1, ["éxito mundial / está en las listas de todo el mundo"], d=2),
        S("(b) ¿Qué papel han tenido las plataformas digitales? Da dos ideas.", 2, ["los artistas llegan a públicos de todo el mundo", "no necesitan grandes discográficas", "los oyentes descubren música de otros países"], d=3),
        S("(c) ¿Qué critican algunos?", 1, ["que las letras son machistas / violentas / que todas las canciones suenan igual"], d=3),
        S("(d) ¿Qué opina la musicóloga sobre el idioma?", 1, ["el público ya no necesita entender la letra / el español ya no es una barrera"], d=4),
    ], title="El español en las listas", kind="read", intro="Lee este artículo sobre la música. Contesta las preguntas en español.<br><br>"
        "<i>Hace veinte años, una canción en español rara vez entraba en las listas internacionales. Hoy artistas como Bad Bunny o Karol G llenan estadios en "
        "todo el mundo. Las plataformas digitales han sido clave: permiten a los artistas llegar a públicos lejanos sin depender de las grandes discográficas. "
        "No todo son elogios: algunos critican las letras machistas de ciertos géneros urbanos. Para una musicóloga entrevistada, lo más interesante es que el "
        "idioma ha dejado de ser una barrera: 'El público ya no necesita entender la letra para disfrutarla'.</i>"),
    Q("R-25", "medios", [
        mc("(i) Según el estudio, los jóvenes se informan sobre todo …", ["por la prensa en papel.", "por las redes sociales.", "por la radio.", "por la televisión."], "B", d=2),
        mc("(ii) Las noticias falsas …", ["se difunden más rápido que las verdaderas.", "son fáciles de detectar.", "han desaparecido.", "solo afectan a los mayores."], "A", d=3),
        mc("(iii) Algunos institutos …", ["han prohibido los móviles.", "enseñan a comprobar las fuentes.", "publican periódicos.", "no usan internet."], "B", d=3),
        mc("(iv) Para la periodista, la solución …", ["es censurar las redes.", "depende solo del Gobierno.", "es una responsabilidad compartida.", "no existe."], "C", d=4),
    ], title="Bulos y redes sociales", kind="read", intro="Lee este texto sobre los medios. Pon una X en la casilla apropiada.<br><br>"
        "<i>Según un estudio reciente, siete de cada diez jóvenes españoles se informan principalmente a través de las redes sociales. El problema es que los "
        "bulos se difunden seis veces más rápido que las noticias verdaderas. Por eso algunos institutos ya incluyen talleres para enseñar a comprobar las "
        "fuentes. Una periodista invitada a uno de ellos lo resume así: 'Las plataformas, los medios, los colegios y cada usuario tenemos que poner de nuestra parte'.</i>"),
    Q("R-26", "festivales", [
        S("(a) ¿Dónde y cuándo se celebra La Tomatina?", 1, ["en Buñol (Valencia), el último miércoles de agosto"], d=2),
        S("(b) ¿Por qué se limita ahora el número de participantes?", 1, ["por seguridad / había demasiada gente"], d=3),
        S("(c) Da dos ventajas de la fiesta para el pueblo.", 2, ["ingresos para bares / hoteles / comercios", "fama internacional / atrae turistas", "las entradas financian el pueblo"], d=3),
        S("(d) ¿Qué critican algunos ecologistas?", 1, ["el desperdicio de comida / de toneladas de tomates"], d=3),
    ], title="La Tomatina", kind="read", intro="Lee este artículo sobre una fiesta. Contesta las preguntas en español.<br><br>"
        "<i>Cada último miércoles de agosto, el pueblo valenciano de Buñol se tiñe de rojo con La Tomatina, una batalla de tomates que atrae a visitantes de "
        "todo el mundo. Desde 2013 hay que comprar entrada y el número de participantes está limitado por motivos de seguridad. La fiesta llena bares, hoteles "
        "y comercios y ha dado fama internacional al pueblo. Sin embargo, algunos ecologistas critican que se desperdicien más de cien toneladas de tomates en una hora.</i>"),
    # ================================================================ READING: Theme 2-4
    Q("R-27", "inmigracion-impacto", [
        mc("(i) En el campo español, los inmigrantes …", ["son pocos.", "son esenciales para la recogida de fruta.", "no trabajan en la agricultura.", "ganan más que los españoles."], "B", d=2),
        mc("(ii) Sin ellos, según los agricultores, …", ["se perderían las cosechas.", "subirían los salarios.", "no pasaría nada.", "habría más empleo local."], "A", d=3),
        mc("(iii) Los sindicatos denuncian …", ["la falta de turistas.", "condiciones de vivienda precarias.", "los precios de la fruta.", "el uso de máquinas."], "B", d=3),
        mc("(iv) El texto sugiere que la inmigración …", ["solo tiene ventajas.", "tiene efectos económicos positivos pero plantea retos sociales.", "es ilegal.", "debería terminar."], "B", d=4),
    ], title="Temporeros en el campo", kind="read", intro="Lee este texto sobre la inmigración. Pon una X en la casilla apropiada.<br><br>"
        "<i>Cada verano, miles de trabajadores inmigrantes recogen la fruta en Lleida y Huelva. Los agricultores aseguran que, sin ellos, buena parte de la "
        "cosecha se quedaría en el árbol, porque pocos españoles aceptan este trabajo. Los sindicatos, sin embargo, denuncian que muchos temporeros viven en "
        "condiciones precarias, en naves o asentamientos sin agua corriente. La inmigración sostiene la economía agrícola, pero también exige respuestas en vivienda e integración.</i>"),
    Q("R-28", "integracion", [
        S("(a) ¿Qué hace el programa de 'parejas lingüísticas'?", 1, ["une a un inmigrante con un voluntario para practicar español"], d=2),
        S("(b) ¿Por qué es importante el idioma para la integración? Da dos razones.", 2, ["para encontrar trabajo", "para hacer trámites / ir al médico", "para hacer amigos / participar en la comunidad"], d=3),
        S("(c) ¿Qué ha aprendido el voluntario?", 1, ["sobre la cultura / el país del otro / que la integración es de dos direcciones"], d=3),
        S("(d) ¿Qué obstáculo sigue existiendo, según el texto?", 1, ["los prejuicios / la discriminación (al buscar piso o trabajo)"], d=3),
    ], title="Parejas lingüísticas", kind="read", intro="Lee este artículo sobre la integración. Contesta las preguntas en español.<br><br>"
        "<i>En Zaragoza, un programa de 'parejas lingüísticas' une a personas recién llegadas con voluntarios que quedan una vez por semana para hablar en "
        "español. Para Amina, de Marruecos, dominar el idioma ha sido clave para encontrar trabajo, ir al médico sola y hacer amigos. Su compañero, Javier, "
        "dice que él también ha aprendido mucho sobre Marruecos: 'La integración va en las dos direcciones'. Sin embargo, ambos reconocen que los prejuicios "
        "siguen siendo un obstáculo cuando se busca piso o trabajo.</i>"),
    Q("R-29", "reaccion", [
        mc("(i) Según la encuesta, la mayoría de los españoles …", ["rechaza la inmigración.", "ve la inmigración como positiva o necesaria.", "no tiene opinión.", "quiere cerrar las fronteras."], "B", d=2),
        mc("(ii) La preocupación por la inmigración …", ["aumenta cuando hay llegadas en los medios.", "nunca cambia.", "es mayor entre los jóvenes.", "ha desaparecido."], "A", d=3),
        mc("(iii) Algunos partidos políticos …", ["defienden más control de las fronteras.", "no hablan del tema.", "quieren eliminar el ejército.", "proponen abrir todas las fronteras."], "A", d=3),
        mc("(iv) Las ONG piden …", ["más vallas.", "vías legales y seguras para migrar.", "menos ayudas.", "repatriaciones inmediatas."], "B", d=3),
    ], title="La opinión pública cambia", kind="read", intro="Lee este texto sobre la reacción ante la inmigración. Pon una X en la casilla apropiada.<br><br>"
        "<i>Según una encuesta reciente, la mayoría de los españoles considera la inmigración positiva o necesaria para la economía. Sin embargo, la preocupación "
        "aumenta cuando las llegadas de cayucos a Canarias ocupan los titulares. Algunos partidos defienden un mayor control de las fronteras, mientras que las "
        "ONG piden abrir vías legales y seguras para que nadie tenga que arriesgar su vida en el mar.</i>"),
    Q("R-30", "guerra-civil", [
        S("(a) ¿Qué son las fosas comunes que menciona el texto?", 1, ["lugares donde enterraron a víctimas de la guerra / de la represión sin identificar"], d=3),
        S("(b) ¿Qué buscan las familias? Da dos ideas.", 2, ["recuperar / identificar los restos", "darles un entierro digno", "conocer la verdad / justicia"], d=3),
        S("(c) ¿Qué técnica ayuda a identificar a las víctimas?", 1, ["pruebas de ADN"], d=2),
        S("(d) ¿Por qué es polémico el tema?", 1, ["algunos dicen que es mejor no 'reabrir heridas' / divide a la sociedad"], d=4),
    ], title="Las fosas de la guerra", kind="read", intro="Lee este artículo sobre la memoria de la Guerra Civil. Contesta las preguntas en español.<br><br>"
        "<i>Más de ochenta años después del final de la Guerra Civil, miles de víctimas siguen enterradas en fosas comunes en cunetas y cementerios. Sus "
        "familias quieren recuperar los restos, darles un entierro digno y conocer la verdad. Gracias a las pruebas de ADN, cada año se identifican nuevas "
        "víctimas. El tema sigue siendo polémico: mientras unos lo ven como un acto de justicia, otros consideran que es mejor no reabrir viejas heridas.</i>"),
    Q("R-31", "dictadura", [
        mc("(i) Durante el franquismo, la Sección Femenina …", ["defendía la igualdad.", "enseñaba a las mujeres a ser buenas esposas y madres.", "era un partido de la oposición.", "organizaba huelgas."], "B", d=3),
        mc("(ii) Las mujeres casadas …", ["necesitaban el permiso del marido para trabajar.", "podían votar libremente.", "dirigían empresas.", "estudiaban en la universidad sin límites."], "A", d=3),
        mc("(iii) Estas restricciones …", ["desaparecieron en 1940.", "se mantuvieron hasta los años setenta.", "nunca existieron.", "solo afectaban a los hombres."], "B", d=3),
        mc("(iv) Según la historiadora, muchas mujeres …", ["resistieron de forma discreta.", "apoyaban todas las leyes.", "emigraron a América.", "no se dieron cuenta."], "A", d=4),
    ], title="La mujer bajo el franquismo", kind="read", intro="Lee este texto sobre la dictadura. Pon una X en la casilla apropiada.<br><br>"
        "<i>Durante el franquismo, la Sección Femenina transmitió un modelo de mujer centrado en el hogar: buena esposa, buena madre y buena cristiana. "
        "Una mujer casada necesitaba la 'licencia marital' para trabajar, abrir una cuenta o firmar un contrato, una restricción que no desapareció hasta 1975. "
        "Aun así, según una historiadora, muchas mujeres resistieron de forma discreta: estudiando, trabajando a escondidas o educando a sus hijas en otros valores.</i>"),
    Q("R-32", "transicion", [
        S("(a) ¿Qué fue la Ley de Amnistía de 1977?", 1, ["liberó a los presos políticos / perdonó los delitos políticos del franquismo"], d=3),
        S("(b) ¿Por qué la defendieron muchos en su momento? Da dos razones.", 2, ["para reconciliar a los españoles", "para facilitar la democracia / evitar el conflicto", "liberó a presos de la oposición"], d=3),
        S("(c) ¿Qué critican hoy algunas asociaciones?", 1, ["que impide juzgar los crímenes del franquismo / impunidad"], d=4),
        S("(d) ¿Qué muestra este debate sobre la Transición?", 1, ["que no hay consenso / se sigue discutiendo si fue modélica"], d=4),
    ], title="La Ley de Amnistía", kind="read", intro="Lee este artículo sobre la Transición. Contesta las preguntas en español.<br><br>"
        "<i>En octubre de 1977, el nuevo Parlamento democrático aprobó la Ley de Amnistía, que liberó a los presos políticos y perdonó los delitos de motivación "
        "política. Muchos la defendieron como un pacto de reconciliación que permitió llegar a la democracia sin violencia. Hoy, sin embargo, algunas "
        "asociaciones critican que la ley haya impedido juzgar los crímenes de la dictadura. El debate muestra que, casi cincuenta años después, la Transición "
        "sigue sin ser un tema cerrado.</i>"),
    # ================================================================ ESSAYS: works with four titles
    E("W-BS5", "bodas-de-sangre", "Analiza el papel de la Madre en la obra.",
      ["She has lost her husband and elder son to the Félix family; her fear of knives and violence opens the play.",
       "Protective of the Novio yet bound by honour: she sends him after Leonardo and the Novia.",
       "Voice of rural values: land, work, fertility and the importance of a 'good' marriage.",
       "Her final lament over her dead son – tragic suffering and acceptance of fate; judgement on her responsibility."]),
    E("W-EL5", "eva-luna", "Analiza la importancia de la imaginación y la narración en la vida de Eva.",
      ["Eva inherits her mother Consuelo's gift for storytelling; stories help her survive poverty and abuse.",
       "She pays for kindness and food with tales (Riad Halabí, the Turco).",
       "Writing telenovelas gives her independence and a voice in society.",
       "Fiction and reality blur – the novel questions how much of Eva's own story is invented; judgement."]),
    E("W-EC5", "el-coronel", "Evalúa la representación de la espera y la esperanza en la novela.",
      ["For fifteen years the coronel waits every Friday for the pension letter that never comes.",
       "The rooster's fight in January keeps hope alive for him and the town.",
       "Waiting shows the failure of government promises and the decline of the veterans of the civil war.",
       "Hope as both dignity and self-deception; the ending's defiance – judgement."]),
    E("W-FI5", "ficciones", "Analiza cómo presenta Borges la idea del laberinto en dos cuentos de la colección.",
      ["'El jardín de senderos que se bifurcan': a labyrinth of time and infinite possibilities in Ts'ui Pên's novel.",
       "'La biblioteca de Babel': the universe as an endless library – a labyrinth of meaningless books.",
       "Labyrinths symbolise human attempts to understand an incomprehensible universe.",
       "Form mirrors theme: puzzles, false clues and circular structures; judgement on effectiveness."]),
    E("W-MM5", "modelos-de-mujer", "Analiza cómo presenta Almudena Grandes la búsqueda de identidad de las protagonistas.",
      ["Protagonists of different ages and backgrounds struggle against roles imposed by family and society.",
       "Physical appearance, the body and sexuality are central to how they see themselves.",
       "First-person and intimate narration lets readers share their frustrations and desires.",
       "Endings are often ambiguous – liberation or defeat; judgement using two stories."]),
    E("W-PM5", "primera-memoria", "Analiza la importancia del contexto de la Guerra Civil en la novela.",
      ["Set on Mallorca in 1936; the war on the mainland is distant but shapes island society.",
       "Divisions between families mirror the national conflict (Manuel's family persecuted).",
       "Matia and Borja lose their innocence as adult cruelty and betrayal emerge.",
       "Matia's betrayal of Manuel reflects a society of fear and hypocrisy; judgement."]),
    E("W-RE5", "requiem", "Evalúa la importancia de Mosén Millán como narrador y personaje.",
      ["The novel unfolds through the priest's memories as he waits to say a requiem mass for Paco.",
       "He baptised and taught Paco but revealed his hiding place to the falangists.",
       "Represents the Church's complicity with the powerful during the war.",
       "His guilt and self-justification – victim of circumstances or accomplice? Judgement."]),
    E("W-LM5", "lengua-mariposas", "Analiza la relación entre Moncho y Don Gregorio en la película.",
      ["Don Gregorio overcomes Moncho's fear of school with patience and kindness.",
       "He teaches him about nature (the butterfly's tongue, the 'tilonorrinco'), literature and freedom.",
       "The friendship represents the educational hopes of the Second Republic.",
       "The final scene: Moncho shouts insults at his arrested teacher – the destruction of innocence by the war."]),
    E("W-MI5", "la-misma-luna", "Evalúa cómo presenta la película los sacrificios de los inmigrantes.",
      ["Rosario works illegally in Los Angeles to support her son Carlitos in Mexico.",
       "Four years of separation; weekly phone calls from the same phone box.",
       "Carlitos's journey shows the dangers and exploitation faced by undocumented migrants.",
       "Dignity and hope versus loss; judgement on the film's sentimental or realistic portrayal."]),
    E("W-TR5", "las-13-rosas", "Analiza cómo presenta la película la represión al final de la Guerra Civil.",
      ["Set in Madrid in 1939, just after the war; mass arrests of anyone linked to the Republican side.",
       "The young women are tried by a military court and executed in August 1939.",
       "Torture, overcrowded prisons and summary trials show the brutality of the new regime.",
       "The women's courage and solidarity; the film's emotional approach – judgement."]),
    E("W-MA5", "machuca", "Evalúa la importancia de la amistad entre Gonzalo y Pedro en la película.",
      ["Pedro Machuca, from a poor settlement, joins Gonzalo's elite school through Father McEnroe's project.",
       "Their friendship crosses social class in Allende's Chile of 1973.",
       "Class tensions emerge (Silvana, the parents' meetings, the flag sales).",
       "The coup ends the friendship: Gonzalo escapes by showing his privilege; judgement."]),
    E("W-TL5", "tambien-la-lluvia", "Analiza la relación entre el pasado colonial y el presente en la película.",
      ["A film crew shoots a film about Columbus and the conquest in Cochabamba, Bolivia, in 2000.",
       "Indigenous extras paid very little mirror colonial exploitation.",
       "The Water War against privatisation parallels the resistance of the Taínos (Hatuey and Daniel).",
       "Costa's change from producer to helper – how far the film suggests things have changed; judgement."]),
    E("W-VI5", "voces-inocentes", "Analiza cómo presenta la película la pérdida de la infancia.",
      ["Chava, aged 11, lives in El Salvador's civil war in the 1980s.",
       "Boys are forcibly recruited by the army at 12; children hide on rooftops.",
       "Violence enters daily life: shooting at the house, the killing of friends.",
       "Chava's escape and the film's message about child soldiers; judgement."]),
    E("W-DM5", "diarios-de-motocicleta", "Analiza cómo cambia Ernesto a lo largo del viaje.",
      ["Ernesto and Alberto begin the journey as a carefree adventure across South America in 1952.",
       "Encounters with poverty: the communist couple in the Atacama, the Chuquicamata mine, the Indigenous people of Peru.",
       "The San Pablo leper colony: Ernesto rejects segregation and swims across the river.",
       "From medical student to someone committed to social justice – foreshadowing 'Che'; judgement."]),
]
