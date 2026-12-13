"""A* deep dives for Edexcel A-level Spanish (9SP0): history timeline, translation walkthrough,
grammar for AO3 and an annotated literary essay paragraph."""
from _svg import *
from _langkit import translation, timeline

TL = timeline([
    (1931.3, "II República", "blue", 1, 0),
    (1936.55, "Golpe militar|(17–18 jul 1936)", "red", 1, 1),
    (1939.25, "Fin de la guerra|(1 abr 1939)", "red", 1, 3),
    (1953.7, "Pactos con EE. UU.|y Concordato", "orange", 2, 0),
    (1959.5, "Plan de|Estabilización", "orange", 2, 3),
    (1973.95, "Asesinato de|Carrero Blanco", "orange", 2, 1),
    (1975.9, "Muerte de Franco|(20 nov 1975)", "purple", 3, 0),
    (1977.45, "Elecciones|(15 jun 1977)", "green", 4, 3),
    (1978.93, "Constitución", "green", 4, 2),
    (1981.15, "23-F", "green", 4, 4),
    (1982.8, "Victoria del PSOE", "green", 4, 5),
], [(1931, 1936.5, "República", "blue"), (1936.5, 1939.25, "Guerra", "red"),
    (1939.25, 1975.9, "Dictadura franquista", "orange"), (1975.9, 1982.9, "Transición", "green")],
    title="España, 1931–1982")
TL_CAPS = [
    "<b>1931–39</b>: la Segunda República hace reformas (tierra, Iglesia, ejército, voto femenino). El golpe militar de julio de 1936 provoca la Guerra Civil; Guernica es bombardeada por la Legión Cóndor alemana; la guerra termina el 1 de abril de 1939.",
    "<b>1939–75</b>: represión y autarquía en los años 40; después, los pactos con EE. UU. y el Concordato (1953) rompen el aislamiento; el Plan de Estabilización (1959) abre el ‘milagro económico’ y el turismo. ETA asesina a Carrero Blanco en 1973.",
    "<b>20 de noviembre de 1975</b>: muere Franco; Juan Carlos I es proclamado rey.",
    "<b>La Transición</b>: Suárez y la Ley para la Reforma Política (1976), las primeras elecciones democráticas (1977), los Pactos de la Moncloa, la Constitución (1978), el intento de golpe del 23-F (1981) y la victoria del PSOE (1982), que muestra que la democracia se ha consolidado.",
]

TR = translation(
    [("If the government", "blue"), ("had invested more,", "purple"), ("young people", "green"), ("would not have had to", "orange"), ("emigrate.", "red")],
    [("Si el gobierno", "blue"), ("hubiera invertido más,", "purple"), ("los jóvenes", "green"), ("no habrían tenido que", "orange"), ("emigrar.", "red")],
    [(0, 0, 1), (1, 1, 2), (2, 2, 3), (3, 3, 4), (4, 4, 5)], "English → Spanish, one structure at a time")
TR_CAPS = [
    "<b>Si</b> + subject: a type 3 (impossible past) conditional is coming. Spot it before you write.",
    "<b>had invested</b> after si → <b>pluperfect subjunctive</b>: hubiera invertido (never ‘habría invertido’ after si).",
    "<b>young people</b> as a general group needs the definite article: <b>los jóvenes</b>.",
    "<b>would not have had to</b> → conditional perfect of tener que: <b>no habrían tenido que</b>. Plural ending agrees with los jóvenes; ‘no’ goes before the auxiliary.",
    "After tener que, the infinitive: <b>emigrar</b>. Each section is marked all-or-nothing, so check every ending and accent (más).",
]

DEEP = [
    dict(topic="transicion", title="De la guerra a la democracia: la cronología",
         intro="Theme 4 is tested in Paper 1 (listening and reading) and in the speaking discussion, not in the Paper 2 essays, which are on your works. Answers there reward <b>precise dates and named facts</b>. Step through the three periods, then use the connectors to evaluate.",
         blocks=[
             ("anim", "España 1931–1982", TL, TL_CAPS),
             ("table", ["Para evaluar", "Ejemplo"], [
                 ["Si bien es cierto que…, no se puede negar que…", "Si bien es cierto que el Rey impulsó el cambio, no se puede negar que la presión social fue decisiva."],
                 ["Lo que más llama la atención es…", "Lo que más llama la atención es la rapidez de la Transición."],
                 ["Habría sido imposible… sin…", "Habría sido imposible aprobar la Constitución sin el consenso de los partidos."],
             ]),
         ]),
    dict(topic="guerra-civil", title="La Guerra Civil en contexto",
         intro="Place the war within the longer story from the Republic to democracy.",
         blocks=[
             ("anim", "España 1931–1982", TL, TL_CAPS),
             ("table", ["¿Por qué ganó Franco?", "Evidencia"], [
                 ["Mando unificado", "Franco, Generalísimo desde octubre de 1936; los republicanos, divididos (Barcelona, mayo de 1937)"],
                 ["Ayuda extranjera", "Alemania (Legión Cóndor) e Italia; la No Intervención perjudicó a la República"],
                 ["Ejército profesional", "El Ejército de África, trasladado a la península en 1936"],
             ]),
         ]),
    dict(topic="trans-es", title="Translation into Spanish: a worked sentence",
         intro="The passage is built to test specific structures. Watch a typical exam sentence being translated chunk by chunk.",
         blocks=[
             ("anim", "Translating a conditional sentence", TR, TR_CAPS),
             ("table", ["English trigger", "Spanish structure", "Example"], [
                 ["It is important that…", "present subjunctive", "Es importante que los jóvenes <b>voten</b>."],
                 ["so that (past context)", "imperfect subjunctive", "Lo hicieron para que todos <b>pudieran</b> participar."],
                 ["when + future idea", "cuando + present subjunctive", "Cuando <b>termine</b> la carrera, buscaré trabajo."],
                 ["It was built / is said", "passive with se", "<b>Se construyó</b> en 1992. <b>Se dice</b> que…"],
             ]),
         ]),
    dict(topic="grammar", title="Sequence of tenses: the A* pattern",
         intro="Range and accuracy (AO3) reward the subjunctive used <b>in more than one tense</b>. The tense of the main verb decides which one you need.",
         blocks=[
             ("table", ["Main clause", "Subordinate clause", "Example"], [
                 ["Present / future / imperative", "Present subjunctive", "Quiero que <b>vengas</b>."],
                 ["Present perfect", "Present (or perfect) subjunctive", "Les he pedido que <b>lleguen</b> pronto."],
                 ["Preterite / imperfect / conditional", "Imperfect subjunctive", "Quería que <b>vinieras</b>. Me gustaría que <b>vinieras</b>."],
                 ["Pluperfect / conditional perfect", "Pluperfect subjunctive", "Habría preferido que <b>hubieras venido</b>."],
             ]),
             ("table", ["Si-clause type", "Si + …", "Main clause", "Example"], [
                 ["1: real", "present", "future / present", "Si estudio, aprobaré."],
                 ["2: unlikely", "imperfect subjunctive", "conditional", "Si tuviera dinero, viajaría."],
                 ["3: impossible past", "pluperfect subjunctive", "conditional perfect", "Si hubiera estudiado, habría aprobado."],
             ]),
             ("tip", "Plan two or three ‘showcase’ structures per essay paragraph (a si-clause, a subjunctive after a value judgement, a relative with lo que or cuyo), but keep them natural and accurate."),
         ]),
    dict(topic="bernarda-alba", title="Un párrafo de nota máxima, anotado",
         intro="The literary essay is marked for critical response (AO4) and language (AO3). Here is a top-band paragraph with the features that earn marks.",
         blocks=[
             ("essay", "Analiza cómo Lorca presenta la tiranía de Bernarda y sus consecuencias. (Un párrafo)", [
                 ("Lorca presenta la tiranía de Bernarda desde su primera palabra en escena: «¡Silencio!». Este imperativo, que se repite al final de la obra, enmarca el drama y sugiere que nada ha cambiado a pesar de la muerte de Adela.", "AO4: a clear argument backed by a precise quotation and its structural effect. AO3: relative clause (que se repite), a pesar de."),
                 ("Al imponer ocho años de luto, Bernarda declara que en esa casa no ha de entrar «el viento de la calle», una metáfora que convierte el hogar en una cárcel.", "Analyses imagery, not just plot. Al + infinitive and haber de add range."),
                 ("Aunque se podría argumentar que Bernarda solo refleja las normas de una sociedad rural obsesionada con la honra, Lorca deja claro que ella las aplica con una crueldad que destruye a sus propias hijas. Si Bernarda hubiera escuchado las advertencias de La Poncia, quizás la tragedia se habría evitado.", "Evaluation with a counter-argument and context (honra, 1936 rural Spain). A type 3 si-clause and passive se show AO3 range."),
             ], "Top band: an argument that responds to the question, precise quotations analysed for effect, and a wide range of accurate complex language."),
         ]),
]
