"""Further detail for the films and the thinner texts: key scenes to quote and techniques to analyse."""
from gen.model import Note

S = "Escenas clave y técnicas para analizar"


def N(t, pts):
    return Note(t, [(S, pts)])


NOTES = [
    N("primera-memoria", [
        "Narración retrospectiva: Matia adulta recuerda el verano de 1936 en la isla; la distancia temporal añade culpa y amargura.",
        "La abuela representa el poder conservador y las apariencias; Borja manipula y chantajea a Matia.",
        "Clímax: Borja acusa falsamente a Manuel de un robo y Matia, por cobardía, guarda silencio – la traición marca su entrada en el mundo adulto.",
        "Los Taronjí: familia de origen judío converso, marginada por el pueblo – tema de la exclusión.",
    ]),
    N("requiem", [
        "Estructura circular: Mosén Millán espera en la sacristía antes de la misa por Paco; los recuerdos aparecen mientras el monaguillo canta el romance de Paco.",
        "El potro de Paco entra en la iglesia: símbolo de Paco y de la conciencia que persigue al cura.",
        "Los ricos (don Valeriano, don Gumersindo) ofrecen pagar la misa, pero nadie del pueblo asiste: la comunidad no perdona.",
        "Tema: la Iglesia al lado del poder; Mosén Millán revela el escondite de Paco creyendo que lo juzgarán, y lo fusilan.",
    ]),
    N("modelos-de-mujer", [
        "Colección de relatos con voces femeninas variadas; frecuente narración en primera persona.",
        "Temas recurrentes: el cuerpo, la belleza y la presión social; la soledad; el paso de la infancia a la edad adulta.",
        "Técnicas: ironía, finales abiertos, humor y crudeza; contraste entre lo que las protagonistas desean y lo que la sociedad espera.",
    ]),
    N("diarios-de-motocicleta", [
        "Salles combina el road movie con el documental: los primeros planos en blanco y negro de personas reales que miran a la cámara.",
        "Escenas: la pareja de mineros comunistas en Chile y la mina de Chuquicamata; la visita a Machu Picchu; el leprosario de San Pablo en Perú.",
        "Clímax simbólico: Ernesto cruza el río a nado la noche de su cumpleaños para estar con los enfermos – rompe la separación entre 'sanos' y 'enfermos'.",
        "Música y paisaje refuerzan la idea de una América Latina unida.",
    ]),
    N("laberinto-del-fauno", [
        "Paralelismo entre el mundo real (el molino, el capitán Vidal) y el mundo fantástico (el fauno, el Hombre Pálido); colores fríos y cálidos.",
        "El Hombre Pálido, con los ojos en las manos y una mesa llena de comida, refleja la crueldad de Vidal.",
        "El doctor Ferreiro: 'obedecer por obedecer... eso solo lo hacen las gentes como usted'.",
        "Final: Ofelia se niega a derramar la sangre de su hermano; muere, pero renace como princesa – final ambiguo.",
    ]),
    N("historia-oficial", [
        "Contexto: Argentina, 1983, al final de la dictadura militar; los desaparecidos y las Abuelas de Plaza de Mayo.",
        "Alicia, profesora de historia que enseña la versión oficial, empieza a dudar del origen de su hija Gaby.",
        "La amiga Ana relata su tortura y la apropiación de bebés; Alicia busca la verdad y conoce a Sara, posible abuela de Gaby.",
        "Final: Roberto agrede a Alicia; ella se marcha – la verdad destruye la familia construida sobre la mentira.",
    ]),
    N("lengua-mariposas", [
        "Galicia, 1936: Moncho supera el miedo a la escuela gracias a don Gregorio, que enseña con la naturaleza (la espiritrompa de las mariposas).",
        "El golpe militar: los republicanos son detenidos y llevados en camiones.",
        "Final: la madre obliga a Moncho a gritar insultos ('¡Ateo! ¡Rojo!'); él lanza piedras y grita '¡Tilonorrinco! ¡Espiritrompa!' – mezcla de miedo e inocencia.",
    ]),
    N("la-misma-luna", [
        "Montaje paralelo entre Carlitos en México y Rosario en Los Ángeles.",
        "La luna y las llamadas telefónicas de los domingos unen a madre e hijo.",
        "Carlitos cruza la frontera escondido en un coche; encuentra a Enrique, que se convierte en figura paterna.",
        "Tema: los sacrificios de los inmigrantes indocumentados y la separación familiar.",
    ]),
    N("las-13-rosas", [
        "Madrid, 1939: jóvenes militantes detenidas y fusiladas el 5 de agosto de 1939.",
        "La película contrasta la alegría juvenil del principio con la represión: interrogatorios, cárcel de Ventas, juicios sumarísimos.",
        "Las cartas de despedida y el lema 'que mi nombre no se borre de la historia' recuerdan la memoria histórica.",
    ]),
    N("machuca", [
        "Santiago de Chile, 1973: el padre McEnroe integra a niños pobres en un colegio de élite.",
        "La amistad entre Gonzalo y Pedro Machuca muestra la desigualdad: las casas, la comida, las manifestaciones a favor y en contra de Allende.",
        "Escenas: la reunión de padres sobre la integración; el golpe militar y el allanamiento de la población.",
        "Final: Gonzalo se salva gracias a su ropa y su clase social – la amistad no puede superar la división de clases.",
    ]),
    N("mar-adentro", [
        "Ramón Sampedro, tetrapléjico tras un accidente, lucha durante casi 30 años por el derecho a una muerte digna.",
        "Julia, abogada con una enfermedad degenerativa; Rosa, que primero quiere convencerlo de vivir.",
        "La secuencia del vuelo imaginario hacia el mar expresa su deseo de libertad.",
        "El debate con el sacerdote tetrapléjico muestra las posturas opuestas sobre la eutanasia.",
    ]),
    N("tambien-la-lluvia", [
        "Metacine: un equipo español rueda una película sobre Colón en Bolivia durante la guerra del agua (2000).",
        "Daniel interpreta a Hatuey y dirige las protestas contra la privatización del agua.",
        "Costa, productor que explota a los extras, cambia y rescata a la hija de Daniel.",
        "Paralelismo entre la explotación colonial y la explotación económica actual.",
    ]),
    N("todo-sobre-mi-madre", [
        "Manuela pierde a su hijo Esteban y viaja a Barcelona para buscar al padre, Lola.",
        "Referencias a Un tranvía llamado deseo y Todo sobre Eva.",
        "Agrado, la hermana Rosa y Huma Rojo forman una red de solidaridad femenina.",
        "Temas: identidad de género, maternidad, VIH.",
    ]),
    N("voces-inocentes", [
        "El Salvador, años 80; Chava tiene 11 años y teme cumplir 12, la edad de reclutamiento del ejército.",
        "Los niños se esconden en los tejados para evitar el reclutamiento; la canción 'Casas de cartón' en la radio.",
        "La madre Kella protege a sus hijos; el tío Beto es guerrillero.",
        "Final: Chava escapa y emigra a EE. UU.",
    ]),
    N("volver", [
        "Raimunda encubre a su hija Paula, que mató a Paco cuando intentó abusar de ella.",
        "La madre Irene 'vuelve' – se creía muerta en un incendio.",
        "Los secretos familiares y el abuso; La Mancha, el viento y las tradiciones del pueblo.",
        "Solidaridad femenina y perdón entre madre e hija.",
    ]),
]
