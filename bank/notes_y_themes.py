"""In-depth notes for the four themes: concrete examples, advanced vocabulary and a model paragraph in Spanish."""
from gen.model import Note


def T(topic, examples, vocab, para, mistakes=()):
    return Note(topic, [("Ejemplos concretos para citar", examples),
                        ("Vocabulario avanzado (with English)", vocab),
                        ("Párrafo modelo (AO3-style: opinion, evidence, evaluation)", para)], mistakes=list(mistakes))


NOTES = [
    T("familia", [
        "España tiene una de las tasas de natalidad más bajas de Europa (alrededor de 1,1–1,2 hijos por mujer); la edad media de las madres primerizas supera los 31 años.",
        "El matrimonio homosexual es legal en España desde 2005 – uno de los primeros países del mundo.",
        "La ley del divorcio de 1981 y el 'divorcio exprés' de 2005 facilitaron la separación.",
        "Los abuelos cuidan a menudo de los nietos porque ambos padres trabajan; muchos jóvenes viven con sus padres hasta los 30 años por el precio de la vivienda.",
    ], [
        "la familia monoparental – single-parent family; la familia reconstituida – blended family; la conciliación laboral – work–life balance",
        "el envejecimiento de la población – ageing population; la tasa de natalidad – birth rate; independizarse – to leave home",
    ], [
        "Es innegable que la familia española ha cambiado radicalmente en las últimas décadas. Por un lado, la legalización del matrimonio homosexual en 2005 demuestra una sociedad más abierta y tolerante. Por otro lado, la caída de la natalidad plantea graves problemas para el futuro, ya que habrá menos trabajadores para financiar las pensiones. A mi juicio, aunque la diversidad familiar es positiva, es imprescindible que el Gobierno ofrezca más ayudas para que los jóvenes puedan formar una familia.",
    ], ["Writing 'la familia es importante' without evidence – examiners reward specific examples."]),
    T("trabajo", [
        "El paro juvenil en España ha sido de los más altos de la UE (superó el 50% durante la crisis de 2008–2013; sigue alrededor del 25–30%).",
        "La reforma laboral de 2021 limitó los contratos temporales para reducir la precariedad.",
        "La brecha salarial de género persiste, aunque se ha reducido; la Ley de Igualdad (2007) promovió la igualdad en el trabajo.",
        "Teletrabajo: creció tras la pandemia; ventajas (flexibilidad) e inconvenientes (aislamiento).",
    ], [
        "el paro – unemployment; la precariedad laboral – job insecurity; el mileurista – someone earning about 1,000 euros a month",
        "la fuga de cerebros – brain drain; el techo de cristal – glass ceiling; el teletrabajo – remote work",
    ], [
        "Si bien la reforma laboral ha reducido los contratos temporales, todavía existe una enorme precariedad entre los jóvenes españoles. Muchos licenciados se ven obligados a emigrar, lo que provoca una fuga de cerebros que perjudica a la economía. En mi opinión, sería necesario invertir más en formación profesional para que los jóvenes encuentren empleos estables.",
    ]),
    T("turismo", [
        "España recibió alrededor de 94 millones de turistas internacionales en 2024 – un récord; el turismo supone en torno al 12% del PIB.",
        "Protestas contra el turismo masivo en Barcelona, Málaga y las Islas Canarias (2024): 'turismo de masas' y subida de alquileres por los pisos turísticos.",
        "Barcelona limita las licencias de pisos turísticos; impuestos turísticos en Cataluña y Baleares.",
        "Turismo rural y sostenible como alternativa.",
    ], [
        "el turismo de masas – mass tourism; la gentrificación – gentrification; los pisos turísticos – holiday flats",
        "el impacto medioambiental – environmental impact; la estacionalidad – seasonality",
    ], [
        "No cabe duda de que el turismo aporta enormes beneficios económicos a España. Sin embargo, el turismo de masas ha provocado protestas en ciudades como Barcelona, donde los residentes denuncian la subida de los alquileres. Por lo tanto, creo que es fundamental fomentar un turismo más sostenible que respete a las comunidades locales.",
    ]),
    T("musica", [
        "Rosalía fusiona el flamenco con el pop y la música urbana (El mal querer, 2018; Motomami, 2022).",
        "El reguetón domina las listas; críticas por letras machistas, aunque artistas como Bad Bunny cuestionan los estereotipos.",
        "La música como identidad: el flamenco (Patrimonio Cultural Inmaterial de la UNESCO desde 2010).",
        "Plataformas digitales como Spotify han transformado el consumo musical.",
    ], [
        "la música urbana – urban music; las letras – lyrics; el patrimonio cultural – cultural heritage; la piratería – piracy",
    ], [
        "Aunque algunos critican el reguetón por sus letras sexistas, no se puede negar que la música latina ha alcanzado una popularidad mundial sin precedentes. Además, artistas como Rosalía demuestran que es posible renovar tradiciones como el flamenco. A mi parecer, la música sigue siendo un pilar de la identidad hispana.",
    ]),
    T("medios", [
        "Las redes sociales son la principal fuente de información para muchos jóvenes; riesgos de las noticias falsas (fake news).",
        "La televisión pública (RTVE) frente a las plataformas de streaming.",
        "Ley de Protección de Datos y derecho al olvido (caso Google Spain, 2014).",
    ], [
        "las noticias falsas – fake news; la desinformación – misinformation; el ciberacoso – cyberbullying; la privacidad – privacy",
    ], [
        "Es evidente que las redes sociales han democratizado la información; no obstante, también han facilitado la propagación de noticias falsas. Por eso, considero esencial que las escuelas enseñen a los jóvenes a analizar críticamente lo que leen en Internet.",
    ]),
    T("festivales", [
        "Las Fallas de Valencia (marzo), San Fermín en Pamplona (julio, encierros), La Tomatina en Buñol (agosto), Semana Santa en Sevilla.",
        "El Día de los Muertos en México (Patrimonio UNESCO).",
        "Debate sobre las corridas de toros: prohibidas en Cataluña (2010), aunque el Tribunal Constitucional anuló la prohibición en 2016.",
    ], [
        "las tradiciones – traditions; el patrimonio – heritage; el maltrato animal – animal cruelty; la identidad regional – regional identity",
    ], [
        "Las fiestas tradicionales son fundamentales para la identidad española, ya que unen a las comunidades y atraen el turismo. Sin embargo, algunas, como las corridas de toros, son cada vez más polémicas por el maltrato animal. En mi opinión, es posible conservar las tradiciones adaptándolas a los valores actuales.",
    ]),
    T("inmigracion-impacto", [
        "Los inmigrantes representan alrededor del 18% de la población de España (nacidos en el extranjero); contribuyen a la Seguridad Social y compensan el envejecimiento de la población.",
        "Sectores clave: agricultura, hostelería, cuidado de personas mayores.",
        "Riqueza cultural: gastronomía, música y diversidad lingüística.",
    ], [
        "la mano de obra – workforce; las remesas – remittances; la diversidad cultural – cultural diversity",
    ], [
        "A pesar de los prejuicios, los datos demuestran que la inmigración tiene un impacto muy positivo en la economía española. Sin los trabajadores inmigrantes, sectores como la agricultura no podrían sobrevivir. Por consiguiente, opino que la inmigración no es un problema sino una solución al envejecimiento de la población.",
    ]),
    T("integracion", [
        "Barreras: el idioma, la discriminación, la falta de reconocimiento de títulos, la vivienda.",
        "Medidas: clases de español, programas de integración en las escuelas, políticas antidiscriminación.",
        "Guetos en algunas zonas urbanas; importancia de la escuela como espacio de integración.",
    ], [
        "la integración – integration; la marginación – marginalisation; los prejuicios – prejudice; la convivencia – coexistence",
    ], [
        "Para que la integración sea un éxito, es imprescindible que tanto los inmigrantes como la sociedad de acogida hagan un esfuerzo. Aunque se han creado programas de clases de idioma, todavía existen prejuicios que dificultan la convivencia.",
    ]),
    T("reaccion", [
        "Llegada de cayucos a Canarias; crisis humanitarias en Ceuta y Melilla.",
        "Auge de partidos que proponen limitar la inmigración; ONG como Cruz Roja y Open Arms ofrecen ayuda.",
        "Políticas de la UE: Pacto de Migración y Asilo (2024).",
    ], [
        "el racismo – racism; la xenofobia – xenophobia; la acogida – reception; el asilo – asylum; las pateras/los cayucos – small boats",
    ], [
        "La reacción de la sociedad española ante la inmigración es contradictoria: por un lado, muchas ONG trabajan incansablemente para ayudar a los inmigrantes; por otro, ha aumentado el discurso xenófobo. Desde mi punto de vista, la respuesta debe basarse en la solidaridad y en una política europea común.",
    ]),
    T("guerra-civil", [
        "1931: Segunda República. Julio de 1936: golpe militar contra la República; comienza la Guerra Civil (1936–1939).",
        "Bombardeo de Guernica (26 de abril de 1937) por la Legión Cóndor alemana – inmortalizado por Picasso.",
        "Apoyos internacionales: Alemania e Italia a Franco; la URSS y las Brigadas Internacionales a la República.",
        "1 de abril de 1939: victoria franquista.",
    ], [
        "el golpe de Estado – coup; el bando nacional/republicano – Nationalist/Republican side; las Brigadas Internacionales – International Brigades",
    ], [
        "La Guerra Civil fue una tragedia que dividió profundamente a la sociedad española. La intervención de Alemania e Italia, que apoyaron a Franco, resultó decisiva para su victoria. En mi opinión, las heridas de la guerra todavía no se han cerrado completamente, como demuestran los debates actuales sobre la memoria histórica.",
    ]),
    T("dictadura", [
        "Franco gobernó desde 1939 hasta su muerte en 1975.",
        "Represión: censura, prohibición de partidos políticos, persecución de opositores, represión de lenguas regionales (catalán, vasco, gallego).",
        "El papel de la Iglesia (nacionalcatolicismo) y de la Sección Femenina en la educación de las mujeres.",
        "Años 60: desarrollismo económico ('milagro español') gracias al turismo y a la emigración.",
    ], [
        "la censura – censorship; la represión – repression; el nacionalcatolicismo – national Catholicism; el desarrollismo – economic development policy",
    ], [
        "Durante la dictadura franquista, la vida cotidiana estuvo marcada por la represión y la censura. Aunque los años sesenta trajeron un crecimiento económico, este no fue acompañado de libertades políticas. Por tanto, considero que el supuesto 'milagro económico' no compensa la falta de libertad.",
    ]),
    T("transicion", [
        "1975: muerte de Franco; Juan Carlos I se convierte en rey.",
        "1976–1977: Adolfo Suárez y la Ley para la Reforma Política; primeras elecciones democráticas (junio 1977).",
        "1977: Pactos de la Moncloa y Ley de Amnistía.",
        "1978: Constitución aprobada en referéndum.",
        "23-F (1981): intento de golpe de Estado fallido.",
        "Ley de Memoria Histórica (2007) y Ley de Memoria Democrática (2022).",
    ], [
        "la transición – transition; el consenso – consensus; la amnistía – amnesty; la memoria histórica – historical memory",
    ], [
        "La transición española se considera a menudo un modelo de cambio pacífico. Sin embargo, la Ley de Amnistía de 1977 impidió juzgar los crímenes del franquismo, lo cual sigue siendo polémico. A mi juicio, la transición fue un éxito político, pero dejó pendiente la justicia para las víctimas.",
    ]),
]
