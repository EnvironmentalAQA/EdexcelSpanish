"""9SP0 Paper 3 practice: Task 1 stimulus cards (one per sub-theme, set out like Pearson's) and Task 2 research-project prompts."""
from gen.model import Q, P

T1 = ["Level 5 (25–30): Takes the lead throughout; detailed, well-developed and justified opinions; perceptive analysis with precise facts, figures "
      "and examples from Spain or the Spanish-speaking world; a wide range of complex language, highly accurate; fluent and spontaneous.",
      "Level 4 (19–24): Develops most answers with relevant examples and some analysis; frequent complex language with mostly accurate grammar; "
      "interaction sustained with occasional hesitation.",
      "Level 3 (13–18): Some developed answers, some analysis but often general knowledge; some variation of language; errors sometimes hinder; "
      "relies on the examiner to move on.",
      "Level 2 (7–12): Short, mostly descriptive answers with limited justification; repetitive language and frequent errors; limited interaction.",
      "Level 1 (1–6): Very limited, often irrelevant responses; minimal language.",
      "Note: Pearson marks Task 1 on three grids – knowledge and understanding of society and culture (AO4), accuracy and range of language (AO3) and "
      "interaction (AO1). The combined bands above summarise them; 0 marks for no rewardable language.",
      "Note: the candidate must say which statement they have chosen, answer the two printed questions and then discuss the wider theme, asking for "
      "the examiner's opinion and checking understanding."]
T2 = ["Level 6 (36–42): A clear, well-structured presentation that summarises at least two written sources and the key findings; discussion shows "
      "detailed, analytical and evaluative knowledge of the research; wide range of complex language, highly accurate; takes the lead and "
      "interacts naturally.",
      "Level 5 (29–35): Clear presentation with relevant findings; answers mostly developed with analysis; frequent complex language; good interaction.",
      "Level 4 (22–28): Presentation covers the sources with some findings; some analysis and justification; some complex language; errors occasionally hinder.",
      "Level 3 (15–21): Presentation mostly descriptive; knowledge of the research general; limited variation of language.",
      "Level 2 (8–14): Brief or poorly organised presentation; limited knowledge; frequent errors.",
      "Level 1 (1–7): Very limited presentation and responses.",
      "Note: Pearson marks Task 2 on four grids – independent research presentation (AO2), knowledge and understanding of society and culture (AO4), "
      "accuracy and range of language (AO3) and interaction (AO1). The combined bands above summarise them.",
      "Note: the research must be on a Spanish-speaking country or community; it may relate to a theme but must not be based on a set work studied "
      "for Paper 2. The candidate gives the examiner a form listing the title, key findings and sources beforehand."]


def card(id, topic, tema, sub, a, a_cons, b, b_cons, qa, qb, content, d=4):
    text = (f"<b>Tema: {tema}</b><br><i>{sub}</i><br>Escoge UNA de las declaraciones siguientes (A o B) y prepárate para discutir este tema.<br><br>"
            f"<b>A.</b> {a}<br>Debes considerar:<br>• {a_cons[0]}<br>• {a_cons[1]}<br><br>"
            f"<b>B.</b> {b}<br>Debes considerar:<br>• {b_cons[0]}<br>• {b_cons[1]}")
    ms = T1 + [f"Note: teacher-examiner questions for A – 1 {qa[0]} 2 {qa[1]}", f"Note: teacher-examiner questions for B – 1 {qb[0]} 2 {qb[1]}"] + \
        [f"AO4: {c}" for c in content]
    return Q(id, topic, [P(text, 30, ms, d=d, lines=8)], also=["speaking-task1"], kind="card", title="Stimulus card")


def irp(id, title, ideas, sources, content, d=4):
    text = (f"<b>{title}</b><br>Prepare a two-minute presentation of your independent research project, referring to at least two written "
            "sources you have used. Then answer follow-up questions and discuss your research as a whole.<br><br>Ideas the examiner may raise:<br>"
            + "<br>".join(f"• {x}" for x in ideas) + "<br><br>Possible written sources: " + "; ".join(sources))
    return Q(id, "irp", [P(text, 42, T2 + [f"AO4: {c}" for c in content], d=d, lines=8)], kind="irp", title="Independent research project")


TEMA = {1: "La evolución de la sociedad española", 2: "La cultura política y artística en el mundo hispanohablante",
        3: "La inmigración y la sociedad multicultural española", 4: "La dictadura franquista y la transición a la democracia"}

QUESTIONS = [
    card("SP-01", "familia", TEMA[1], "El cambio en la estructura familiar",
         "Hoy en día el matrimonio ha perdido toda su importancia en España.", ["Tu opinión sobre el matrimonio entre los jóvenes españoles.", "Los nuevos modelos de familia en España."],
         "Los abuelos son el pilar de la familia española.", ["El papel de los abuelos en las familias de hoy.", "Las razones de este papel."],
         ["¿Por qué crees que hay menos matrimonios en España?", "¿Qué tipos de familia existen hoy en España?"],
         ["¿Qué hacen los abuelos por sus familias?", "¿Por qué crees que los abuelos tienen tanta importancia en España?"],
         ["Fewer marriages and a later age of marriage (around 35); more cohabiting couples; divorce legal since 1981, 'divorcio exprés' 2005.",
          "Same-sex marriage legal since 2005; single-parent and reconstituted families; people living alone.",
          "Grandparents care for grandchildren while parents work; financial support during the 2008 crisis.",
          "Low birth rate (about 1.1–1.2), ageing population, young people leaving home at around 30."]),
    card("SP-02", "trabajo", TEMA[1], "El mundo laboral",
         "La igualdad entre hombres y mujeres en el trabajo ya es una realidad en España.", ["Tu opinión sobre la situación de la mujer en el trabajo.", "Las medidas para conseguir la igualdad."],
         "Los jóvenes españoles tienen que irse al extranjero para encontrar un buen trabajo.", ["Las oportunidades laborales de los jóvenes en España.", "Las consecuencias de la emigración de los jóvenes."],
         ["¿Crees que las mujeres tienen las mismas oportunidades que los hombres en el trabajo?", "¿Qué se está haciendo para mejorar la igualdad?"],
         ["¿Por qué es difícil para los jóvenes encontrar trabajo en España?", "¿Qué efectos tiene la emigración de los jóvenes para España?"],
         ["Gender pay gap (around 9–18% depending on measure); 'techo de cristal'; few women on company boards.",
          "Equal, non-transferable 16-week paternity and maternity leave since 2021; equality plans in companies; Ley de Igualdad 2007.",
          "Youth unemployment around 27%; temporary contracts; the 2021 labour reform increased permanent contracts.",
          "'Fuga de cerebros' after 2008: graduates to Germany, the UK; loss of talent and investment in education."]),
    card("SP-03", "turismo", TEMA[1], "El impacto turístico en España",
         "El turismo trae más problemas que beneficios a España.", ["Tu opinión sobre el impacto del turismo.", "Los problemas causados por el turismo de masas."],
         "El turismo rural puede salvar los pueblos de España.", ["Los beneficios del turismo rural.", "Los problemas de los pueblos del interior."],
         ["¿Crees que el turismo es positivo o negativo para España?", "¿Qué problemas causa el turismo de masas?"],
         ["¿Cómo puede ayudar el turismo rural a los pueblos?", "¿Por qué se están quedando vacíos muchos pueblos españoles?"],
         ["Over 85 million international tourists; around 12% of GDP and many jobs, but seasonal and low-paid.",
          "Overtourism protests in Barcelona, Málaga, Canarias, Mallorca; tourist flats push up rents; water shortages.",
          "Measures: tourist taxes, limits on licences, cruise ship restrictions.",
          "'España vaciada': depopulation of rural areas; rural tourism, sustainable tourism, Camino de Santiago."]),
    card("SP-04", "musica", TEMA[2], "La música",
         "La música latina domina el mundo.", ["Tu opinión sobre la popularidad de la música latina.", "Ejemplos de artistas hispanohablantes de éxito."],
         "La música tradicional está desapareciendo.", ["La importancia de la música tradicional.", "Las amenazas a la música tradicional."],
         ["¿Por qué crees que la música latina es tan popular?", "¿Qué artistas hispanohablantes conoces?"],
         ["¿Por qué es importante conservar la música tradicional?", "¿Qué amenaza a la música tradicional hoy en día?"],
         ["Reggaetón and Latin urban music top global streaming (Bad Bunny, Karol G, Shakira, Rosalía).",
          "Fusion: Rosalía mixes flamenco and urban sounds; collaborations across the Spanish-speaking world.",
          "Flamenco – UNESCO heritage 2010; traditional music of Galicia (gaita), Andean music, tango, cumbia.",
          "Threats: globalisation, streaming algorithms; but festivals and young artists revive tradition."]),
    card("SP-05", "medios", TEMA[2], "Los medios de comunicación",
         "Las redes sociales hacen más daño que bien a los jóvenes.", ["Tu opinión sobre el impacto de las redes sociales.", "Los riesgos para los jóvenes."],
         "Ya no podemos confiar en los medios de comunicación.", ["La credibilidad de los medios.", "El problema de las noticias falsas."],
         ["¿Crees que las redes sociales son positivas o negativas para los jóvenes?", "¿Qué riesgos tienen las redes sociales?"],
         ["¿Por qué muchos españoles no confían en los medios?", "¿Cómo se puede luchar contra las noticias falsas?"],
         ["Young people spend over 3 hours a day online; anxiety, cyberbullying, sleep; proposal to raise the minimum age to 16.",
          "Positive uses: information, activism, staying in touch with family abroad.",
          "Low trust in news in Spain (about a third); polarised media; clickbait.",
          "Bulos and disinformation; fact-checkers (Maldita, Newtral); media literacy in schools."]),
    card("SP-06", "festivales", TEMA[2], "Los festivales y las tradiciones",
         "Las corridas de toros deberían prohibirse en España.", ["Tu opinión sobre las corridas de toros.", "Los argumentos de los dos lados del debate."],
         "Las fiestas tradicionales se han convertido en un negocio turístico.", ["La importancia de las fiestas para las comunidades.", "El impacto del turismo en las fiestas."],
         ["¿Estás a favor o en contra de las corridas de toros? ¿Por qué?", "¿Qué dicen los defensores de las corridas?"],
         ["¿Por qué son importantes las fiestas tradicionales?", "¿Cómo ha cambiado el turismo las fiestas?"],
         ["Bullfighting banned in Catalonia 2010 (overturned 2016 by the Constitutional Court) and Canarias 1991; declining attendance; Ministry of Culture ended the national bullfighting prize (2024).",
          "Defenders: tradition, art, rural economy, cultural identity; critics: animal cruelty.",
          "Fiestas: San Fermín, Fallas, Semana Santa, La Tomatina; Día de Muertos in Mexico.",
          "Economic benefit vs overcrowding and loss of authenticity; limits on La Tomatina tickets."]),
    card("SP-07", "inmigracion-impacto", TEMA[3], "El impacto positivo de la inmigración en la sociedad española",
         "Sin la inmigración, la economía española no funcionaría.", ["Tu opinión sobre la contribución económica de los inmigrantes.", "Los sectores donde trabajan los inmigrantes."],
         "La inmigración ha enriquecido la cultura española.", ["Ejemplos de la influencia cultural de los inmigrantes.", "Los beneficios de una sociedad diversa."],
         ["¿Por qué necesita España a los inmigrantes?", "¿En qué sectores trabajan muchos inmigrantes?"],
         ["¿Cómo han cambiado los inmigrantes la cultura española?", "¿Qué ventajas tiene una sociedad multicultural?"],
         ["Foreign-born residents around 18% of the population; about 13% of Social Security affiliates.",
          "Key sectors: agriculture, hospitality, construction, care of the elderly.",
          "Ageing population and pensions; immigrant entrepreneurs; Latin Americans share the language.",
          "Cultural enrichment: food, music, festivals (Lavapiés, Chinese New Year in Usera), sport."]),
    card("SP-08", "integracion", TEMA[3], "Enfrentando los desafíos de la inmigración y la integración en España",
         "España no hace lo suficiente para integrar a los inmigrantes.", ["Tu opinión sobre las políticas de integración.", "Los obstáculos para la integración."],
         "La inmigración ilegal es el mayor desafío para España.", ["Las rutas de la inmigración irregular.", "La respuesta de las autoridades."],
         ["¿Crees que España integra bien a los inmigrantes?", "¿Qué dificultades tienen los inmigrantes para integrarse?"],
         ["¿Por qué llegan inmigrantes de forma irregular a España?", "¿Cómo deberían responder las autoridades?"],
         ["Obstacles: language, housing, recognition of qualifications, discrimination, ghettos.",
          "Integration: free language classes, schools, regularisation (2005; 2024 popular initiative / 2025 reform of the Reglamento de Extranjería).",
          "Irregular routes: Atlantic to Canarias (record arrivals 2023–24), Ceuta and Melilla fences, Mediterranean.",
          "Unaccompanied minors; EU cooperation; agreements with Morocco, Mauritania, Senegal; human rights concerns."]),
    card("SP-09", "reaccion", TEMA[3], "La reacción social y pública con respecto a la inmigración en España",
         "El racismo es un problema grave en España.", ["Tu opinión sobre el racismo en España.", "Ejemplos de racismo en la sociedad española."],
         "Los partidos políticos utilizan la inmigración para ganar votos.", ["El discurso político sobre la inmigración.", "La influencia de los medios en la opinión pública."],
         ["¿Crees que hay mucho racismo en España?", "¿Dónde se ve el racismo en España?"],
         ["¿Cómo hablan los partidos políticos de la inmigración?", "¿Qué papel tienen los medios en la opinión de la gente?"],
         ["Racist abuse in football (Vinícius Jr. case and convictions); discrimination in renting flats and jobs.",
          "Majority still see immigration as positive, but concern has risen (CIS barometers).",
          "Vox's anti-immigration discourse; other parties' positions; Torre Pacheco riots (2025).",
          "Media and social networks spreading bulos; NGOs (SOS Racismo, CEAR) and citizen initiatives."]),
    card("SP-10", "guerra-civil", TEMA[4], "La Guerra Civil y el ascenso de Franco",
         "La Guerra Civil fue inevitable.", ["Las causas de la Guerra Civil.", "La situación de España durante la Segunda República."],
         "La ayuda extranjera decidió el resultado de la guerra.", ["El papel de los países extranjeros.", "Otras razones de la victoria de Franco."],
         ["¿Por qué estalló la Guerra Civil?", "¿Cómo era la situación política durante la Segunda República?"],
         ["¿Qué países ayudaron a cada bando?", "¿Por qué ganó Franco la guerra?"],
         ["Second Republic 1931: reforms (land, Church, army, autonomy, women's vote) and polarisation; 1934 Asturias; Popular Front 1936.",
          "Military coup of 17–18 July 1936; Spain divided.",
          "Germany and Italy helped Franco (Legión Cóndor, Guernica); USSR helped the Republic; non-intervention by Britain and France; International Brigades.",
          "Nationalist unity under Franco vs divisions among Republicans (anarchists, communists); end April 1939."]),
    card("SP-11", "dictadura", TEMA[4], "La dictadura franquista",
         "La vida de las mujeres fue la más afectada por la dictadura.", ["La situación de las mujeres bajo Franco.", "Los cambios durante la dictadura."],
         "El desarrollo económico de los años sesenta justificó la dictadura.", ["El 'milagro económico' español.", "El precio de la dictadura para los españoles."],
         ["¿Cómo era la vida de las mujeres durante la dictadura?", "¿Cambió la situación de las mujeres a lo largo del franquismo?"],
         ["¿Qué fue el 'milagro económico'?", "¿Qué precio pagaron los españoles durante la dictadura?"],
         ["Women: 'permiso marital', Sección Femenina, loss of Republican rights; gradual change in the 1960s.",
          "Repression: executions, prisons, exile, censorship; regional languages suppressed.",
          "Autarky and hunger in the 1940s; rationing until 1952; 1959 Stabilisation Plan; tourism and emigration fuelled the 1960s boom.",
          "Role of the Church (nacionalcatolicismo); Valle de los Caídos."]),
    card("SP-12", "transicion", TEMA[4], "La transición de la dictadura a la democracia",
         "La Transición española fue un modelo para el mundo.", ["Tu opinión sobre la Transición.", "Los momentos clave de la Transición."],
         "España todavía no ha cerrado las heridas de la dictadura.", ["El debate sobre la memoria histórica.", "Las víctimas del franquismo."],
         ["¿Crees que la Transición fue un éxito?", "¿Cuáles fueron los momentos más importantes?"],
         ["¿Por qué sigue siendo polémica la memoria histórica?", "¿Qué se ha hecho por las víctimas del franquismo?"],
         ["Juan Carlos I, Adolfo Suárez, the Ley para la Reforma Política (1976), legalisation of the PCE, elections June 1977.",
          "Moncloa Pacts, Constitution of 1978 (referendum), autonomies; 23-F (1981); PSOE victory 1982.",
          "Amnesty Law 1977 and the 'pacto del olvido'; mass graves.",
          "Ley de Memoria Histórica (2007) and Ley de Memoria Democrática (2022); Franco's exhumation from the Valle de los Caídos (2019)."]),
    irp("IRP-01", "Research project: el impacto de la dictadura de Pinochet en Chile", [
        "¿Por qué elegiste este tema?", "¿Cuáles fueron las consecuencias del golpe de 1973?", "¿Cómo recuerda Chile hoy la dictadura?",
        "¿Qué fuentes te parecieron más fiables y por qué?"], ["artículos de El País y La Tercera", "informe Rettig (1991)", "página del Museo de la Memoria"],
        ["Coup of 11 September 1973 and Allende's death; repression, the disappeared, exile.",
         "Neoliberal economic model ('Chicago boys'); 1988 plebiscite; return to democracy 1990.",
         "Memory today: Museo de la Memoria, 50th anniversary debates, constitutional referendums.",
         "Evaluation of sources and personal conclusions."]),
    irp("IRP-02", "Research project: la lucha por los derechos de las mujeres en Argentina", [
        "¿Qué es el movimiento Ni Una Menos?", "¿Por qué fue importante la legalización del aborto en 2020?", "¿Qué desafíos quedan?",
        "¿Cómo se compara con la situación en España?"], ["artículos de Página/12 y La Nación", "datos del Observatorio de Femicidios", "entrevistas en El País"],
        ["Ni Una Menos (2015) against femicide; mass mobilisation.",
         "The 'marea verde' and the 2020 abortion law.",
         "Continuing challenges: violence, pay gap, political backlash.",
         "Comparison with Spain (Ley de violencia de género 2004, 8-M marches)."]),
    irp("IRP-03", "Research project: el impacto del turismo en las islas Galápagos", [
        "¿Por qué son únicas las Galápagos?", "¿Cómo afecta el turismo al ecosistema?", "¿Qué medidas ha tomado el gobierno de Ecuador?",
        "¿Es posible un turismo sostenible?"], ["informes de la UNESCO", "artículos de El Comercio (Ecuador)", "web del Parque Nacional Galápagos"],
        ["Unique biodiversity; Darwin; UNESCO World Heritage (1978).",
         "Growth in visitors and residents; invasive species; pollution.",
         "Entry fee raised (to 200 US dollars in 2024), visitor limits, licensed guides.",
         "Balancing local livelihoods and conservation; personal evaluation."]),
]
