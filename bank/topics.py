"""Pearson Edexcel A level Spanish (9SP0) topic tree, from the specification.

Papers:
  9SP0/01 Listening, reading and translation (80 marks, 2 hours, 40%): Section A listening 30 · Section B reading 30 ·
          Section C translation into English 20.  Themes 1-4.
  9SP0/02 Written response to works and translation (120 marks, 2 h 40, 30%): Section A translation into Spanish 20 ·
          two 50-mark essays (300-350 words) - two literary texts, or one literary text and one film.
  9SP0/03 Speaking (72 marks, 21-23 minutes, 30%): Task 1 discussion on a theme from a stimulus card (30) · Task 2 independent
          research project presentation and discussion (42).
`kw` (regex, weight) pairs sort the real Pearson questions into topics within each section.
"""

import re

SECTIONS = [
    {"n": 1, "name": "Tema 1 · La evolución de la sociedad española", "short": "Sociedad española", "papers": (1, 3), "letter": "1", "group": "Themes"},
    {"n": 2, "name": "Tema 2 · La cultura política y artística en el mundo hispanohablante", "short": "Cultura", "papers": (1, 3), "letter": "2", "group": "Themes"},
    {"n": 3, "name": "Tema 3 · La inmigración y la sociedad multicultural española", "short": "Inmigración", "papers": (1, 3), "letter": "3", "group": "Themes"},
    {"n": 4, "name": "Tema 4 · La dictadura franquista y la transición a la democracia", "short": "Franquismo", "papers": (1, 3), "letter": "4", "group": "Themes"},
    {"n": 5, "name": "Translation and grammar", "short": "Translation", "papers": (1, 2), "letter": "T", "group": "Skills"},
    {"n": 6, "name": "Literary texts", "short": "Literary texts", "papers": (2,), "letter": "L", "group": "Set works"},
    {"n": 7, "name": "Films", "short": "Films", "papers": (2,), "letter": "F", "group": "Set works"},
    {"n": 8, "name": "Speaking", "short": "Speaking", "papers": (3,), "letter": "S", "group": "Skills"},
]
MODULES = SECTIONS
OPTIONS = {}
OPTION_NAME = {}
OPTION_GROUP = {}
# the Pearson section heading a past question is printed under -> the sections it can test (longest match wins)
HEADING = {"Listening": (1, 2, 3, 4), "Reading": (1, 2, 3, 4), "Translation Into English": (5,), "Translation": (5,),
           "LITERARY": (6,), "FILMS": (7,)}

PAPERS = {
    1: {"code": "9SP0/01", "name": "Paper 1", "long": "Listening, reading and translation", "marks": 80, "time": "2 hours", "minutes": 120,
        "sections": (1, 2, 3, 4, 5), "layout": "Section A: listening (30 marks); Section B: reading (30 marks); Section C: translation into English (20 marks)."},
    2: {"code": "9SP0/02", "name": "Paper 2", "long": "Written response to works and translation", "marks": 120, "time": "2 hours 40 minutes", "minutes": 160,
        "sections": (5, 6, 7), "layout": "Section A: translation into Spanish (20 marks); Sections B and C: two 50-mark essays of 300–350 words "
                                         "(two literary texts, or one literary text and one film)."},
    3: {"code": "9SP0/03", "name": "Paper 3", "long": "Speaking", "marks": 72, "time": "21–23 minutes (+5 min preparation)", "minutes": 23,
        "sections": (1, 2, 3, 4, 8), "layout": "Task 1: discussion on a theme from a stimulus card (30 marks); Task 2: presentation and discussion of "
                                                "your independent research project (42 marks)."},
}
for _p in PAPERS.values():
    _p["modules"] = _p["sections"]
REQUIRED_PRACTICALS = []

LIT = [  # (slug, title, author) - the 9SP0 literary texts, in Pearson's order
    ("bodas-de-sangre", "Bodas de sangre", "Federico García Lorca"),
    ("como-agua-para-chocolate", "Como agua para chocolate", "Laura Esquivel"),
    ("cronica-muerte-anunciada", "Crónica de una muerte anunciada", "Gabriel García Márquez"),
    ("eva-luna", "Eva Luna", "Isabel Allende"),
    ("el-coronel", "El coronel no tiene quien le escriba", "Gabriel García Márquez"),
    ("el-tunel", "El túnel", "Ernesto Sabato"),
    ("ficciones", "Ficciones", "Jorge Luis Borges"),
    ("bernarda-alba", "La casa de Bernarda Alba", "Federico García Lorca"),
    ("casa-espiritus", "La casa de los espíritus", "Isabel Allende"),
    ("modelos-de-mujer", "Modelos de mujer", "Almudena Grandes"),
    ("nada", "Nada", "Carmen Laforet"),
    ("primera-memoria", "Primera memoria", "Ana María Matute"),
    ("requiem", "Réquiem por un campesino español", "Ramón J. Sender"),
]
FILMS = [
    ("diarios-de-motocicleta", "Diarios de motocicleta", "Walter Salles"),
    ("laberinto-del-fauno", "El laberinto del fauno", "Guillermo del Toro"),
    ("historia-oficial", "La historia oficial", "Luis Puenzo"),
    ("lengua-mariposas", "La lengua de las mariposas", "José Luis Cuerda"),
    ("la-misma-luna", "La misma luna", "Patricia Riggen"),
    ("las-13-rosas", "Las 13 rosas", "Emilio Martínez-Lázaro"),
    ("machuca", "Machuca", "Andrés Wood"),
    ("mar-adentro", "Mar adentro", "Alejandro Amenábar"),
    ("tambien-la-lluvia", "También la lluvia", "Icíar Bollaín"),
    ("todo-sobre-mi-madre", "Todo sobre mi madre", "Pedro Almodóvar"),
    ("voces-inocentes", "Voces inocentes", "Luis Mandoki"),
    ("volver", "Volver", "Pedro Almodóvar"),
]
WORKS = [s for s, _, _ in LIT + FILMS]
WORK_TITLE = {s: f"{t} ({a})" for s, t, a in LIT + FILMS}

_T = [
    ("1.1", "familia", "El cambio en la estructura familiar", 1,
     "Changing family structures in Spain: attitudes to marriage and divorce, same-sex marriage (legal since 2005), single-parent and reconstituted "
     "families, the falling birth rate, the role of grandparents, young people living at home.",
     [(r"famil|matrimonio|boda|divorci|pareja|hij[oa]s|padres|abuel|natalidad|monoparental|hogar|madre|padre", 5)]),
    ("1.2", "trabajo", "El mundo laboral", 1,
     "The world of work: youth unemployment, temporary contracts ('contratos basura'), gender equality at work, the work-life balance, the economic "
     "crisis and emigration of young graduates, new technology and teleworking.",
     [(r"trabaj|empleo|desemple|paro|laboral|contrato|empresa|salario|sueldo|jóvenes licenciados|teletrabajo|oficina", 5)]),
    ("1.3", "turismo", "El impacto turístico en España", 1,
     "The impact of tourism: its contribution to the economy and employment, mass tourism and overtourism, environmental damage, tourist flats and "
     "housing, sustainable and rural tourism.",
     [(r"turis|turist|hotel|visitante|playa|vacaciones|alojamiento|crucero|habitaci", 6)]),
    ("2.1", "musica", "La música", 2,
     "Music: changes in Spanish and Latin American music, the influence of music on contemporary culture, flamenco, reggaetón, protest song and "
     "music festivals.",
     [(r"músic|cantante|canción|canciones|concierto|banda|flamenco|reguet|rock|disco|artista", 6)]),
    ("2.2", "medios", "Los medios de comunicación", 2,
     "The media: television, the press and social media; their influence on society and politics; fake news, freedom of expression, the digital divide.",
     [(r"medios|televisi|prensa|periódic|redes sociales|internet|móvil|digital|noticia|radio|periodis", 6)]),
    ("2.3", "festivales", "Los festivales y las tradiciones", 2,
     "Festivals and traditions in Spain and Latin America: Semana Santa, Las Fallas, San Fermín, La Tomatina, el Día de los Muertos; their cultural, "
     "religious and economic significance; bullfighting debates.",
     [(r"festival|fiesta|tradici|semana santa|fallas|san fermín|tomatina|muertos|carnaval|toros|corrida|celebra", 6)]),
    ("3.1", "inmigracion-impacto", "El impacto positivo de la inmigración", 3,
     "The positive impact of immigration on Spanish society: the economy and labour force, the pension system and ageing population, cultural "
     "enrichment, immigrant entrepreneurs.",
     [(r"inmigra|inmigrante|extranjer|empresari|aportaci|diversidad|enriquec", 5)]),
    ("3.2", "integracion", "Los desafíos de la inmigración y la integración", 3,
     "Facing the challenges of immigration and integration: irregular immigration (Canarias, Ceuta and Melilla), the reception of migrants, "
     "language, education and housing, integration policies.",
     [(r"integraci|indocumentad|irregular|patera|cayuco|frontera|ceuta|melilla|canarias|acogida|refugiad|asilo", 6)]),
    ("3.3", "reaccion", "La reacción social y pública ante la inmigración", 3,
     "The social and public reaction to immigration: public attitudes, racism and xenophobia, political parties' positions (including Vox), "
     "NGOs and the media.",
     [(r"racism|xenofob|discrimin|actitud|vox|ultraderech|partido|ong|opinión pública|rechazo", 6)]),
    ("4.1", "guerra-civil", "La Guerra Civil y el ascenso de Franco", 4,
     "The Spanish Civil War (1936–39) and Franco's rise: the Second Republic, the coup of July 1936, Nationalists and Republicans, international "
     "involvement, Guernica, the end of the war.",
     [(r"guerra civil|república|republican|nacional|golpe|guernica|brunete|batalla|1936|1939|frente", 7)]),
    ("4.2", "dictadura", "La dictadura franquista", 4,
     "The Franco dictatorship (1939–75): repression and censorship, the role of the Church, rationing and autarky, the economic 'milagro', the "
     "position of women, regional identities.",
     [(r"franquis|dictadura|franco|represi|censura|racionamiento|autarqu|posguerra|iglesia", 7)]),
    ("4.3", "transicion", "La transición de la dictadura a la democracia", 4,
     "The transition to democracy: Juan Carlos I, Adolfo Suárez, the 1977 elections, the Constitution of 1978, the 23-F coup attempt (1981), the "
     "Pacto del Olvido and the Ley de Memoria Histórica / Democrática.",
     [(r"transici|democracia|constituci|juan carlos|suárez|23-f|tejero|memoria histórica|amnist|1978", 7)]),
    ("T.1", "trans-en", "Translation into English", 5,
     "Paper 1 Section C: translating a Spanish passage of about 100 words into English (20 marks, one per section of language).",
     [(r"translate", 8)]),
    ("T.2", "trans-es", "Translation into Spanish", 5,
     "Paper 2 Section A: translating an English passage into Spanish (20 marks, one per section) - accuracy of grammar is essential.",
     [(r"traduce", 8)]),
    ("T.3", "grammar", "Grammar for A level", 5,
     "The grammar Pearson lists for A level: the subjunctive, conditional and compound tenses, the passive, ser/estar, por/para, pronouns, "
     "relative clauses, si-clauses.",
     [(r"\bgrammar\b", 1)]),
]
for i, (slug, title, author) in enumerate(LIT, 1):
    _T.append((f"L.{i}", slug, title, 6, f"{title} by {author} - plot, characters, themes, context and the writer's techniques.",
               [(re.escape(title.lower()), 20), (re.escape(author.split()[-1].lower()), 6)]))
for i, (slug, title, author) in enumerate(FILMS, 1):
    _T.append((f"F.{i}", slug, title, 7, f"{title}, directed by {author} - plot, characters, themes, context and cinematography.",
               [(re.escape(title.lower()), 20), (re.escape(author.split()[-1].lower()), 6)]))
_T += [
    ("S.1", "speaking-task1", "Task 1: discussion on a theme", 8,
     "A stimulus card with two statements (A or B) on a sub-theme; 5 minutes' preparation; 6–7 minutes' discussion: the two printed questions, "
     "then the wider theme.",
     [(r"stimulus|declaraci", 5)]),
    ("S.2", "irp", "Task 2: independent research project", 8,
     "Your own research on a Spanish-speaking country or community: a 2-minute presentation drawing on at least two written sources, then "
     "follow-up questions and a wider discussion (about 10–11 minutes).",
     [(r"research|investigaci", 5)]),
]

TOPICS = []
for i, (code, slug, name, sec, summary, kw) in enumerate(_T):
    s = next(x for x in SECTIONS if x["n"] == sec)
    TOPICS.append({"code": code, "slug": slug, "name": name, "module": sec, "section": s["name"], "summary": summary, "kw": kw, "papers": s["papers"],
                   "order": i, "option": None, "group": s["group"], "rps": []})
BY_SLUG = {t["slug"]: t for t in TOPICS}
assert len(BY_SLUG) == len(TOPICS)
