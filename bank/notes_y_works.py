"""In-depth notes for the literary texts and films: themes, symbols and characters analysed, and a model essay paragraph."""
from gen.model import Note


def W(topic, themes, chars, para):
    return Note(topic, [("Análisis en profundidad: temas y símbolos", themes),
                        ("Personajes clave", chars),
                        ("Párrafo modelo de ensayo", para)])


NOTES = [
    W("bodas-de-sangre", [
        "El destino trágico: desde el principio, la Madre teme la navaja; la Luna y la Mendiga (la Muerte) personifican un destino inevitable.",
        "El honor y la presión social: el matrimonio es un acuerdo económico entre familias; la Novia sacrifica su pasión por la respetabilidad.",
        "Simbolismo: la sangre (vida, pasión, muerte), el caballo (pasión desenfrenada de Leonardo), la navaja (violencia), la luna (muerte).",
        "Lorca mezcla realismo y elementos poéticos y surrealistas, sobre todo en el Acto III.",
    ], [
        "La Novia: atrapada entre el deseo y el deber; huye con Leonardo el día de la boda.",
        "Leonardo: el único personaje con nombre; representa la pasión y la rebelión.",
        "La Madre: obsesionada con la muerte de su marido y su hijo mayor; termina sola.",
    ], [
        "En Bodas de sangre, Lorca presenta el destino como una fuerza ineludible. Desde la primera escena, la obsesión de la Madre por las navajas anticipa la tragedia final. Además, en el tercer acto la aparición de la Luna y de la Mendiga convierte el bosque en un espacio simbólico donde la muerte es inevitable. Por lo tanto, se puede afirmar que los personajes no controlan su destino, sino que son víctimas de fuerzas sociales y sobrenaturales.",
    ]),
    W("como-agua-para-chocolate", [
        "Realismo mágico: las emociones de Tita pasan a la comida y afectan a quienes la comen (las codornices en pétalos de rosa).",
        "La tradición opresiva: Mamá Elena impone que la hija menor no se case para cuidarla.",
        "La comida como expresión y resistencia femenina; la estructura de recetas mensuales.",
        "La Revolución mexicana como fondo; Gertrudis rompe con la tradición.",
    ], [
        "Tita: la protagonista; expresa su amor y su rebelión a través de la cocina.",
        "Mamá Elena: autoritaria; representa la tradición.",
        "Pedro: se casa con Rosaura para estar cerca de Tita.",
        "John Brown: médico; ofrece a Tita amor tranquilo y la ayuda a recuperarse.",
    ], [
        "Esquivel utiliza el realismo mágico para mostrar cómo la cocina se convierte en el único medio de expresión de Tita. Por ejemplo, cuando prepara las codornices en pétalos de rosa, su pasión por Pedro provoca un deseo incontrolable en Gertrudis. Así, la autora sugiere que las emociones reprimidas por la tradición encuentran otras formas de salir.",
    ]),
    W("cronica-muerte-anunciada", [
        "El honor y la responsabilidad colectiva: todo el pueblo sabe que los gemelos Vicario van a matar a Santiago Nasar y nadie lo impide.",
        "Estructura: narración no cronológica, estilo periodístico; el narrador reconstruye los hechos 27 años después.",
        "La ambigüedad: nunca se confirma que Santiago fuera culpable.",
        "Crítica de la sociedad machista y del papel de la Iglesia.",
    ], [
        "Santiago Nasar: la víctima; joven, rico, arrogante.",
        "Ángela Vicario: devuelta a su familia la noche de bodas por no ser virgen; nombra a Santiago.",
        "Los gemelos Pedro y Pablo Vicario: matan para defender el honor, pero parecen querer que alguien los detenga.",
    ], [
        "García Márquez critica la responsabilidad colectiva del pueblo. Aunque los gemelos anuncian su intención a todos, nadie actúa para salvar a Santiago, ya sea por indiferencia, por miedo o porque creen que el honor justifica el crimen. De este modo, el autor sugiere que la culpa no es solo de los asesinos, sino de toda la comunidad.",
    ]),
    W("eva-luna", [
        "El poder de contar historias: Eva sobrevive y transforma su realidad mediante la narración.",
        "La situación de la mujer y la marginación; el contexto político de dictadura y guerrilla.",
        "Realismo mágico y picaresca.",
    ], [
        "Eva Luna: narradora huérfana, independiente, imaginativa.",
        "Rolf Carlé: periodista europeo cuya historia se cruza con la de Eva.",
        "Riad Halabí: protector de Eva.",
    ], [
        "Para Eva, contar historias no es solo un entretenimiento, sino una herramienta de supervivencia. Gracias a su imaginación, consigue escapar de la pobreza y de la opresión. Así, Allende presenta la literatura como una forma de libertad, especialmente para las mujeres.",
    ]),
    W("el-coronel", [
        "La espera y la esperanza: el coronel espera durante quince años una pensión que nunca llega.",
        "La dignidad frente a la pobreza; el gallo como símbolo de esperanza y del hijo muerto (Agustín).",
        "La corrupción política y la censura.",
    ], [
        "El coronel: digno, orgulloso, optimista hasta el absurdo.",
        "Su esposa: práctica, enferma, pide vender el gallo.",
    ], [
        "La espera del coronel simboliza la de toda una generación abandonada por el Estado. A pesar de la pobreza extrema, se niega a vender el gallo, lo cual demuestra su dignidad. La famosa última palabra, 'Mierda', expresa a la vez su desesperación y su resistencia.",
    ]),
    W("el-tunel", [
        "La soledad y la incomunicación: el túnel como metáfora del aislamiento de Castel.",
        "La obsesión y los celos; narración en primera persona de un narrador poco fiable que confiesa su crimen.",
        "Influencias existencialistas.",
    ], [
        "Juan Pablo Castel: pintor obsesivo, paranoico.",
        "María Iribarne: la única que comprende su cuadro; Castel la mata.",
    ], [
        "Sábato utiliza un narrador en primera persona para mostrar la mente obsesiva de Castel. Desde el principio sabemos que ha matado a María, y su intento de justificarse revela su paranoia. Por consiguiente, el lector se siente atrapado en el mismo túnel de soledad que el protagonista.",
    ]),
    W("ficciones", [
        "Laberintos, espejos, el infinito y la naturaleza de la realidad.",
        "Cuentos clave: 'La biblioteca de Babel', 'El jardín de senderos que se bifurcan', 'Las ruinas circulares'.",
        "Juego entre realidad y ficción; erudición inventada.",
    ], [
        "Narradores eruditos y a menudo poco fiables.",
    ], [
        "En Ficciones, Borges cuestiona la naturaleza de la realidad mediante el símbolo del laberinto. En 'La biblioteca de Babel', el universo es una biblioteca infinita donde la búsqueda de sentido parece imposible. Así, el autor sugiere que el conocimiento humano es limitado.",
    ]),
    W("bernarda-alba", [
        "La represión y el autoritarismo: Bernarda impone ocho años de luto a sus hijas.",
        "El honor y las apariencias; la sexualidad reprimida.",
        "Simbolismo: el bastón (autoridad), los colores blanco y negro, el caballo semental (deseo), el agua (libertad, deseo).",
        "Final: suicidio de Adela; Bernarda insiste en que murió virgen – las apariencias por encima de todo.",
    ], [
        "Bernarda: tiránica, obsesionada con el qué dirán.",
        "Adela: la hija menor, rebelde; rompe el bastón.",
        "Pepe el Romano: nunca aparece en escena, pero causa el conflicto.",
        "Poncia: criada, crítica de Bernarda.",
    ], [
        "Lorca presenta a Bernarda como un símbolo del autoritarismo. Su bastón representa el poder absoluto con el que controla a sus hijas. Cuando Adela lo rompe, desafía ese poder, pero su rebelión termina trágicamente. Por tanto, la obra puede interpretarse como una crítica de una sociedad que reprime la libertad, especialmente de las mujeres.",
    ]),
    W("casa-espiritus", [
        "Historia familiar de los Trueba a lo largo de cuatro generaciones; realismo mágico (Clara y su clarividencia).",
        "La lucha de clases y la violencia política; el golpe de Estado en Chile.",
        "El papel de las mujeres y la memoria.",
    ], [
        "Esteban Trueba: patriarca violento y conservador.",
        "Clara: espiritual, clarividente.",
        "Alba: nieta; sobrevive a la tortura y escribe para recordar.",
    ], [
        "Allende muestra cómo la violencia se repite de generación en generación. La violación de Pancha García por Esteban Trueba tiene consecuencias cuando su nieto, Esteban García, tortura a Alba. Sin embargo, Alba decide no vengarse, lo que sugiere que solo el perdón puede romper el ciclo.",
    ]),
    W("modelos-de-mujer", [
        "Cuentos de Almudena Grandes sobre mujeres de diferentes edades y situaciones; identidad, cuerpo y deseo.",
        "Crítica de los modelos sociales impuestos a las mujeres.",
    ], [
        "Protagonistas femeninas diversas, a menudo marginales.",
    ], [
        "Grandes presenta mujeres que no se ajustan a los modelos tradicionales. A través de sus experiencias, la autora critica las expectativas sociales sobre el cuerpo y el comportamiento femenino.",
    ]),
    W("nada", [
        "La posguerra en Barcelona: hambre, pobreza y decadencia.",
        "La casa de la calle Aribau como símbolo de una sociedad en ruinas.",
        "La búsqueda de independencia de Andrea.",
    ], [
        "Andrea: narradora, estudiante universitaria.",
        "Román y Juan: tíos violentos y frustrados.",
        "Ena: amiga de Andrea.",
    ], [
        "Laforet utiliza la casa de Aribau para reflejar la miseria de la posguerra. El ambiente opresivo y la violencia de Juan simbolizan una sociedad destrozada por la guerra. Sin embargo, al final Andrea se marcha a Madrid, lo que sugiere esperanza.",
    ]),
    W("primera-memoria", [
        "La pérdida de la inocencia durante la Guerra Civil; Mallorca como espacio aislado.",
        "La traición: Matia traiciona a Manuel.",
    ], [
        "Matia: narradora adolescente.",
        "Borja: primo manipulador.",
        "Manuel: hijo de un republicano asesinado.",
    ], [
        "Matute presenta la adolescencia de Matia como una pérdida de la inocencia paralela a la división del país en la Guerra Civil.",
    ]),
    W("requiem", [
        "La complicidad de la Iglesia: Mosén Millán no salva a Paco.",
        "La culpa y la memoria; estructura de flashback durante la misa de réquiem.",
    ], [
        "Paco el del Molino: joven idealista, ejecutado.",
        "Mosén Millán: sacerdote; revela el paradero de Paco.",
    ], [
        "Sender critica el papel de la Iglesia durante la Guerra Civil a través de Mosén Millán, cuya traición provoca la muerte de Paco.",
    ]),
    W("diarios-de-motocicleta", [
        "Viaje de Ernesto Guevara y Alberto Granado por Sudamérica (1952); despertar de la conciencia social.",
        "La injusticia social y la unidad latinoamericana.",
    ], [
        "Ernesto: idealista, honesto.",
        "Alberto: alegre, práctico.",
    ], [
        "Salles muestra la transformación de Ernesto, que pasa de ser un joven estudiante a alguien comprometido con la justicia social, especialmente tras conocer a los mineros y a los enfermos de lepra.",
    ]),
    W("laberinto-del-fauno", [
        "1944, posguerra; la fantasía como escape de la brutalidad.",
        "La desobediencia frente a la obediencia ciega (el capitán Vidal).",
    ], [
        "Ofelia: niña que escapa a un mundo de fantasía.",
        "Capitán Vidal: militar franquista cruel.",
        "Mercedes: ayuda a la guerrilla.",
    ], [
        "Del Toro contrasta la obediencia ciega del capitán Vidal con la desobediencia de Ofelia, que se niega a sacrificar a su hermano.",
    ]),
    W("historia-oficial", [
        "Dictadura argentina; desaparecidos y apropiación de bebés.",
        "Alicia descubre la verdad sobre su hija adoptiva.",
    ], [
        "Alicia: profesora de historia.",
        "Roberto: su marido, cómplice del régimen.",
    ], [
        "Puenzo muestra el despertar de conciencia de Alicia, que pasa de aceptar la historia oficial a buscar la verdad.",
    ]),
    W("lengua-mariposas", [
        "Galicia, 1936; la relación entre Moncho y don Gregorio; la educación y la libertad.",
        "El final: Moncho grita insultos a don Gregorio por presión social.",
    ], [
        "Moncho: niño.",
        "Don Gregorio: maestro republicano.",
    ], [
        "Cuerda muestra cómo la guerra destruye la inocencia y la libertad; el grito final de Moncho simboliza la victoria del miedo.",
    ]),
    W("la-misma-luna", [
        "La inmigración mexicana a EE. UU.; la separación familiar.",
    ], [
        "Carlitos y su madre Rosario.",
    ], [
        "Riggen humaniza la inmigración a través del viaje de Carlitos para reunirse con su madre.",
    ]),
    W("las-13-rosas", [
        "La represión franquista; ejecución de trece jóvenes en 1939.",
    ], [
        "Las jóvenes militantes.",
    ], [
        "Martínez-Lázaro denuncia la crueldad de la represión de la posguerra.",
    ]),
    W("machuca", [
        "Chile, 1973; desigualdad social y amistad entre clases.",
    ], [
        "Gonzalo y Pedro Machuca.",
    ], [
        "Wood utiliza la amistad entre Gonzalo y Pedro para mostrar las divisiones de clase en Chile antes del golpe.",
    ]),
    W("mar-adentro", [
        "La eutanasia y el derecho a morir dignamente; Ramón Sampedro.",
    ], [
        "Ramón, Julia, Rosa.",
    ], [
        "Amenábar plantea el debate sobre la eutanasia a través de la historia de Ramón Sampedro.",
    ]),
    W("tambien-la-lluvia", [
        "La guerra del agua de Cochabamba (2000); paralelismo con la conquista.",
    ], [
        "Sebastián, Costa, Daniel.",
    ], [
        "Bollaín establece un paralelismo entre la explotación colonial y la privatización del agua.",
    ]),
    W("todo-sobre-mi-madre", [
        "Maternidad, identidad, solidaridad femenina.",
    ], [
        "Manuela, Huma, Agrado, la hermana Rosa.",
    ], [
        "Almodóvar celebra la solidaridad entre mujeres y la diversidad de identidades.",
    ]),
    W("voces-inocentes", [
        "Guerra civil en El Salvador; reclutamiento de niños soldados.",
    ], [
        "Chava, su madre Kella.",
    ], [
        "Mandoki muestra la guerra desde la perspectiva de un niño, denunciando el reclutamiento forzoso.",
    ]),
    W("volver", [
        "Muerte, maternidad, secretos familiares; La Mancha.",
    ], [
        "Raimunda, Sole, Irene, Paula.",
    ], [
        "Almodóvar explora la relación entre madres e hijas y los secretos familiares.",
    ]),
]
