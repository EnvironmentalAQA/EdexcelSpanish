"""Fuller notes on the skills components: both translations, grammar for the AO3 grids, speaking Task 1 and the IRP."""
from gen.model import Note

NOTES = [
    Note("trans-en", [
        ("How it is marked", [
            "The passage is split into short sections (about 20); each section scores 1 mark only if the meaning is fully conveyed in correct English. One wrong word can cost the section.",
            "There are many acceptable versions – examiners reward accurate meaning, not one 'right' answer. Natural English is rewarded; nonsense English is not.",
            "Do not give two alternatives (e.g. 'rise/increase'): the examiner will not choose for you."]),
        ("Traps examiners keep reporting", [
            "Missing small words – articles, prepositions ('permitía ejercer' needs 'allowed them to practise'), 'ya' (already / now), 'todavía' (still).",
            "Tense slips: imperfect for ongoing or habitual past ('used to / was -ing'); 'llevar + time + gerund' = 'have been -ing for'; 'acabar de' = 'to have just'.",
            "False friends: 'actualmente' (currently), 'la carrera' (degree course or career), 'el suceso' (event), 'la librería' (bookshop), 'realizar' (to carry out), 'molestar' (to bother).",
            "Reflexive and impersonal 'se': 'se vendieron' = 'were sold'; 'se cree que' = 'it is believed that'.",
            "Word order: Spanish puts the subject after the verb more often – 'Lo anunció ayer el Gobierno' = 'The government announced it yesterday'."]),
        ("Method", [
            "Read the whole passage once for gist; then translate section by section.",
            "Re-read your English as if you were someone who knows no Spanish – does every sentence make sense?",
            "Check numbers, dates and names copied exactly; check every verb's person and tense."]),
    ], keys=[("llevar + gerundio", "to have been doing"), ("acabar de + inf.", "to have just"), ("volver a + inf.", "to do again"),
             ("soler + inf.", "to usually do"), ("cada vez más", "more and more"), ("a pesar de", "despite")],
       mistakes=["Leaving a section blank – a sensible guess can still score.", "Over-literal English ('it has been three years that…' instead of 'for three years').",
                 "Ignoring 'ya' and 'todavía', which change meaning."]),
    Note("trans-es", [
        ("How it is marked", [
            "About 20 sections, 1 mark each: the whole section must be accurate – meaning, verb ending, agreement, spelling and accents.",
            "Accents count when they change the meaning or the tense (más/mas, él/el, habló/hablo, está/esta).",
            "The passage is built to test specific structures – spot them before you write."]),
        ("Structures the passage tests", [
            "Subjunctive after triggers: 'es importante que', 'para que', 'antes de que', 'cuando' + future idea, 'no creo que', 'quizás'.",
            "Conditional sentences: 'if they had…, they would have…' = si hubieran + participle, habrían + participle.",
            "Continuous tenses: 'has been increasing' = ha estado aumentando; 'had been living' = había estado viviendo (estado, not sido).",
            "Passive: 'was built' = fue construido / se construyó; 'is said that' = se dice que.",
            "Phrases with no word-for-word equivalent: 'not only… but also' = no solo… sino también; 'to some extent' = hasta cierto punto; 'more and more' = cada vez más; 'in order to' = para (not 'en orden a').",
            "Compound nouns: 'financial crisis' = la crisis económica/financiera; 'viewing figures' = los índices de audiencia; 'advertising space' = el espacio publicitario."]),
        ("Method", [
            "Underline every verb in the English and decide tense, person and mood before writing.",
            "Check agreements (gente is singular; la mayoría + singular is safest; problema/tema/sistema are masculine).",
            "Don't invent Spanish from English ('comprehensión' is not accepted – it is 'comprensión')."]),
    ], keys=[("sino", "but (after a negative)"), ("hasta cierto punto", "to some extent"), ("en los últimos años", "in recent years"),
             ("la mayoría de", "most"), ("aumentar / disminuir", "to increase / decrease"), ("el descenso", "decline / fall")],
       mistakes=["'Ha sido aumentando' – continuous perfect uses 'estado'.", "Missing accents on preterites (habló) and on 'más'.",
                 "'Pero' after a negative where 'sino' is needed."]),
    Note("grammar", [
        ("What the AO3 grids reward", [
            "Two grids per essay: range of structures and vocabulary (up to 12) and accuracy (up to 8). Top band: a wide variety of complex structures used confidently, errors rare and not affecting meaning.",
            "Complex language means: subjunctive in several tenses, conditional and si-clauses, passive and impersonal se, relative clauses (lo que, el cual, cuyo), varied connectors, idiom.",
            "Variety matters – the same structure repeated ten times shows less range than five different structures."]),
        ("Subjunctive at a glance", [
            "Wish / influence: quiero que, prefiero que, exigen que, es necesario que.",
            "Emotion: me alegra que, me preocupa que, es una pena que.",
            "Doubt / denial: no creo que, dudo que, no es cierto que.",
            "Purpose / time: para que, sin que, antes de que, cuando (future), hasta que (future).",
            "Sequence: present main verb → present subjunctive; past or conditional main verb → imperfect subjunctive ('quería que viniera')."]),
        ("Ready-made complex sentences", [
            "Si el Gobierno hubiera actuado antes, se habrían evitado muchos problemas.",
            "Lo que más me preocupa es que los jóvenes no tengan acceso a una vivienda.",
            "Aunque se hayan producido avances, queda mucho por hacer.",
            "Por mucho que se critique, la tradición sigue viva.",
            "Es un tema del que se habla mucho, cuyas consecuencias todavía no conocemos."]),
    ], keys=[("el modo subjuntivo", "subjunctive mood"), ("la oración condicional", "conditional sentence"), ("el pronombre relativo", "relative pronoun"),
             ("la voz pasiva", "passive voice"), ("cuyo/a/os/as", "whose")],
       mistakes=["Forcing a subjunctive where it is wrong (after 'creo que' it is indicative).", "Using memorised phrases that do not fit the argument – examiners notice."]),
    Note("speaking-task1", [
        ("How it is marked", [
            "Marks for responding to the card's questions, developing and justifying opinions, and interaction (taking the lead, asking the examiner's opinion), plus range and accuracy of language and pronunciation.",
            "Top band: spontaneous, developed responses with clear opinions justified by evidence, and evidence of knowledge of Spanish-speaking society."]),
        ("A strong 6-minute structure", [
            "Prep (5 minutes): read both statements, pick the one you can say most about; note 3 facts and 3 complex structures for each question.",
            "Question 1 (usually about the text): summarise its main point in your own words, then give your opinion.",
            "Question 2 (wider): give your view with a fact or example; consider the opposite view; conclude.",
            "Follow-up: each answer = opinion + reason + example + evaluation ('Por eso creo que…').",
            "Interaction: at least once, ask '¿Qué opina usted?' or '¿No le parece que…?' – and respond to what the examiner says."]),
        ("Phrases that buy time naturally", [
            "Es una pregunta interesante / difícil…",
            "Depende de cómo se mire…",
            "Hay que tener en cuenta que…",
            "Volviendo a lo que decía antes…"]),
    ], keys=[("tomar la iniciativa", "to take the initiative"), ("matizar", "to qualify / nuance"), ("dar un ejemplo concreto", "to give a concrete example")],
       mistakes=["Reading the card aloud instead of summarising it.", "Short, undeveloped answers that wait for the next question.",
                 "Only talking about Spain when the card is about Latin America (or vice versa)."]),
    Note("irp", [
        ("How it is marked", [
            "Presentation and discussion assess knowledge and understanding of the research, analysis and evaluation of findings, interaction, and language.",
            "The best IRPs ask an arguable question, not a topic: '¿Ha mejorado la situación de la mujer indígena en Guatemala?' beats 'Las mujeres de Guatemala'."]),
        ("Building a strong project", [
            "Choose a question with two sides and evidence available in Spanish.",
            "Use a range of sources (articles, reports, interviews, statistics) and be ready to compare and judge them: '¿Es fiable esta fuente? ¿Por qué?'.",
            "Know 4–5 key findings with figures and examples, and what you concluded and why.",
            "Prepare for questions on causes, consequences, comparisons with Spain or the UK, and what could change in future."]),
        ("Presentation (up to 2 minutes)", [
            "Say what you researched and why; name two sources and what each showed; give your main findings and conclusion.",
            "Use evaluative verbs: demuestra, sugiere, pone de manifiesto, contradice."]),
    ], keys=[("la fuente", "source"), ("fiable", "reliable"), ("poner de manifiesto", "to reveal / show"), ("la conclusión", "conclusion"),
             ("el hallazgo", "finding")],
       mistakes=["Choosing a purely descriptive topic with nothing to evaluate.", "Being unable to say where a fact came from."]),
]
