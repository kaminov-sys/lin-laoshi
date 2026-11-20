# -*- coding: utf-8 -*-
"""Spanish course: phrases, grammar, scenarios, listening, pronunciation, conjugation, Maestro Paco's lines.
Text shapes mirror content/extra.py; the pronunciation slot is '' where Chinese has pinyin."""

# ---------------------------------------------------------------- PHRASES (sentence, '', english, note)
PHRASES = {
    "intro": ("Introducing Myself", "🙋", [
        ("Me llamo …", "", "My name is …", "Literally 'I call myself …'. Soy … (I am …) works too."),
        ("Encantado de conocerte.", "", "Nice to meet you.", "A woman says encantada. With someone you call usted: encantado de conocerle."),
        ("Soy de Estados Unidos.", "", "I'm from the United States.", "Origin uses ser: soy de + country or city."),
        ("Trabajo en una empresa de baterías.", "", "I work at a battery company.", "trabajar en = to work at/in. Regular -ar verb: trabajo, trabajas, trabaja…"),
        ("Hablo un poco de español.", "", "I speak a little Spanish.", "Un poco de + noun = a little (of). Spaniards will instantly slow down for you."),
        ("Llevo tres meses aprendiendo español.", "", "I've been learning Spanish for three months.", "llevar + time + -ando/-iendo: the natural way to say 'have been doing for'."),
    ]),
    "food": ("Ordering Food", "🥘", [
        ("Una mesa para dos, por favor.", "", "A table for two, please.", "Para = for (a purpose or recipient)."),
        ("¿Qué me recomienda?", "", "What do you recommend?", "Formal usted form: recomienda. To a friend: ¿qué me recomiendas?"),
        ("Para mí, el menú del día.", "", "For me, the set menu of the day.", "Menú del día: starter, main, dessert and a drink at a fixed price. Lunch only."),
        ("Una caña, por favor.", "", "A small draught beer, please.", "Caña = small glass of draught beer in Spain. Tapas often come free with it in Granada."),
        ("¡Está riquísimo!", "", "It's delicious!", "-ísimo intensifies: rico → riquísimo (c becomes qu to keep the sound)."),
        ("La cuenta, por favor.", "", "The bill, please.", "Or with a gesture: ¿me cobras? (will you charge me?)."),
    ]),
    "questions": ("Asking Questions", "❓", [
        ("¿Qué es esto?", "", "What is this?", "Spanish questions open with ¿ so you know from the start that a question is coming."),
        ("¿Cuánto cuesta?", "", "How much does it cost?", "Cuestan for plural things: ¿cuánto cuestan?"),
        ("¿Dónde está el baño?", "", "Where is the bathroom?", "Location always takes estar, never ser."),
        ("¿Cómo se dice … en español?", "", "How do you say … in Spanish?", "Your best friend when you lack a word."),
        ("¿Puede repetir, por favor?", "", "Could you repeat, please?", "Puede = usted form of poder. Add más despacio for 'more slowly'."),
        ("¿Por qué?", "", "Why?", "Two words with an accent for 'why'; porque (one word) = because."),
    ]),
    "shopping": ("Shopping", "🛍️", [
        ("Estoy buscando una chaqueta.", "", "I'm looking for a jacket.", "estar + -ando/-iendo = right now, in progress."),
        ("¿Me lo puedo probar?", "", "Can I try it on?", "probarse = to try on. Lo refers to the item."),
        ("¿Tiene una talla más grande?", "", "Do you have a bigger size?", "Talla = clothing size; número = shoe size."),
        ("Es demasiado caro.", "", "It's too expensive.", "Demasiado = too (much)."),
        ("¿Puedo pagar con tarjeta?", "", "Can I pay by card?", "Con = with. En efectivo = in cash."),
        ("Me lo llevo.", "", "I'll take it.", "Literally 'I carry it away with me'. The sweetest phrase for any shopkeeper."),
    ]),
    "travel": ("Traveling", "✈️", [
        ("Quiero ir al aeropuerto.", "", "I want to go to the airport.", "a + el contracts to al."),
        ("¿Cuánto se tarda en llegar?", "", "How long does it take to get there?", "tardar = to take (time)."),
        ("Pare aquí, por favor.", "", "Stop here, please.", "Pare = formal command of parar. To a friend: para aquí."),
        ("Tengo una reserva a nombre de …", "", "I have a reservation under the name …", "A nombre de = in the name of."),
        ("¿Cómo llego a la estación?", "", "How do I get to the station?", "llegar a = to arrive at / get to."),
        ("Me he perdido.", "", "I'm lost.", "Perfect tense (he perdido) for something that just happened."),
    ]),
    "work": ("Talking About Work", "💼", [
        ("¿A qué te dedicas?", "", "What do you do (for a living)?", "Friendlier than ¿cuál es tu trabajo?"),
        ("Soy ingeniero.", "", "I'm an engineer.", "No article before a profession: soy ingeniero, not soy un ingeniero."),
        ("Hoy tengo mucho trabajo.", "", "I've got a lot of work today.", "Tener mucho trabajo = to be busy."),
        ("¿A qué hora es la reunión?", "", "What time is the meeting?", "Events 'take place' with ser: la reunión es a las tres."),
        ("Te mando un correo mañana.", "", "I'll send you an email tomorrow.", "Present tense is often used for the near future."),
        ("¡Buen trabajo, equipo!", "", "Good job, team!", "Bueno shortens to buen before a masculine noun."),
    ]),
    "business": ("Professional Communication", "🏭", [
        ("Le presento a mi compañero.", "", "Let me introduce my colleague.", "Le = to you (formal)."),
        ("Es un placer trabajar con ustedes.", "", "It's a pleasure to work with you.", "Ustedes = you all (formal, and in Latin America also informal)."),
        ("¿Podemos negociar el precio?", "", "Can we negotiate the price?", "Podemos + infinitive = can we…"),
        ("¿Cuál es el plazo de entrega?", "", "What is the delivery lead time?", "Plazo = deadline / time frame."),
        ("La calidad es lo más importante.", "", "Quality is the most important thing.", "Lo + adjective = 'the … thing'."),
        ("Necesitamos ver una muestra.", "", "We need to see a sample.", "Necesitar + infinitive, no 'to' needed."),
    ]),
    "daily": ("Everyday Conversations", "☀️", [
        ("¿Qué tal?", "", "How's it going?", "The all-purpose greeting. Answer: bien, ¿y tú?"),
        ("¡Cuánto tiempo!", "", "Long time no see!", "Literally 'how much time!'."),
        ("No pasa nada.", "", "No problem / don't worry.", "Spain's most reassuring phrase."),
        ("No entiendo.", "", "I don't understand.", "Add: ¿puedes hablar más despacio?"),
        ("¡Vale!", "", "OK! (Spain)", "You will hear vale twenty times a day in Spain. In Mexico: ¡órale! or está bien."),
        ("¡Venga, vamos!", "", "Come on, let's go!", "Your teacher's favourite phrase."),
    ]),
}

# ---------------------------------------------------------------- GRAMMAR
GRAMMAR = [
    {"id": "gender", "title": "Gender: el and la", "hsk": 1,
     "blocks": [("Article", "el", "s"), ("Noun", "libro", "o"), ("·", "la casa", "v")],
     "explain": "Every noun is masculine or feminine. Most nouns ending in -o are masculine (el libro), most ending in -a are feminine (la casa). Always learn the noun WITH its article — that is why your vocabulary shows el and la. Plural: los, las. 'A/an': un, una.",
     "examples": [("El libro es nuevo.", "", "The book is new."), ("La casa es grande.", "", "The house is big."), ("Tengo un perro y una gata.", "", "I have a (male) dog and a (female) cat.")],
     "quiz": [("Which article goes with 'casa'?", ["el", "la", "los", "un"], 1, "Casa ends in -a: la casa."), ("'El problema' is…", ["masculine, an exception", "feminine", "plural", "a mistake"], 0, "Words from Greek ending in -ma (problema, programa, tema) are masculine.")]},
    {"id": "plural", "title": "Plurals: -s and -es", "hsk": 1,
     "blocks": [("Vowel ending", "casa → casas", "s"), ("Consonant ending", "ciudad → ciudades", "o")],
     "explain": "Ends in a vowel: add -s. Ends in a consonant: add -es. Articles follow: el → los, la → las. Words ending in -z change to -ces: el lápiz → los lápices.",
     "examples": [("Los libros son caros.", "", "The books are expensive."), ("Las ciudades son bonitas.", "", "The cities are pretty."), ("Tengo dos lápices.", "", "I have two pencils.")],
     "quiz": [("The plural of 'el hotel' is…", ["los hotels", "los hoteles", "las hoteles", "el hoteles"], 1, "Consonant ending → -es."), ("The plural of 'la luz' (light) is…", ["las luzes", "las luces", "los luz", "las luzs"], 1, "-z becomes -ces.")]},
    {"id": "ser", "title": "SER — what something IS", "hsk": 1,
     "blocks": [("Subject", "yo", "s"), ("ser", "soy", "v"), ("Identity", "Paco", "o")],
     "explain": "Ser is for permanent identity: who you are, where you are from, your job, what something is made of, time and dates. Forms: soy, eres, es, somos, sois, son. The subject pronoun is usually dropped: 'Soy Paco' — the verb already tells who.",
     "examples": [("Soy de Madrid.", "", "I'm from Madrid."), ("Ella es ingeniera.", "", "She is an engineer."), ("Son las tres.", "", "It's three o'clock.")],
     "quiz": [("'We are friends' is…", ["Estamos amigos.", "Somos amigos.", "Son amigos.", "Somos amigo."], 1, "Identity uses ser: somos."), ("Why is 'yo' often left out?", ["It's rude", "The verb ending already shows the person", "It's only for questions", "It is never used"], 1, "Soy can only mean 'I am'.")]},
    {"id": "estar", "title": "ESTAR — where and how something IS", "hsk": 1,
     "blocks": [("Subject", "el café", "s"), ("estar", "está", "v"), ("State", "frío", "o")],
     "explain": "Estar is for location and temporary states: where something is, how someone feels, conditions that can change. Forms: estoy, estás, está, estamos, estáis, están. Memory trick: 'how you feel and where you are, that is when you use estar'.",
     "examples": [("Estoy en la oficina.", "", "I'm at the office."), ("Estamos cansados.", "", "We're tired."), ("La sopa está fría.", "", "The soup is cold.")],
     "quiz": [("'The bathroom is over there' uses…", ["ser", "estar", "tener", "ir"], 1, "Location → estar: el baño está allí."), ("'Soy aburrido' vs 'Estoy aburrido' — which means 'I'm bored right now'?", ["Soy aburrido", "Estoy aburrido", "Both", "Neither"], 1, "Ser aburrido = to be a boring person. Careful!")]},
    {"id": "ar", "title": "Present tense: -AR verbs", "hsk": 1,
     "blocks": [("Stem", "habl-", "s"), ("Ending", "-o / -as / -a", "v"), ("-amos / -áis / -an", "", "o")],
     "explain": "Drop -ar and add the ending for the person: hablo, hablas, habla, hablamos, habláis, hablan. The ending tells you who is acting, so pronouns are optional. Most new verbs are regular -ar verbs.",
     "examples": [("Hablo español e inglés.", "", "I speak Spanish and English."), ("¿Trabajas mañana?", "", "Are you working tomorrow?"), ("Ellos compran pan.", "", "They buy bread.")],
     "quiz": [("'We work' is…", ["trabajo", "trabajamos", "trabajan", "trabajáis"], 1, "-amos = we."), ("'Ella ___ (cantar) muy bien.'", ["canto", "cantas", "canta", "cantan"], 2, "She → -a.")]},
    {"id": "er_ir", "title": "Present tense: -ER and -IR verbs", "hsk": 1,
     "blocks": [("comer", "como / comes / come", "s"), ("vivir", "vivo / vives / vive", "o")],
     "explain": "-er and -ir verbs share most endings: -o, -es, -e, -en. They only differ for nosotros and vosotros: comemos / coméis, but vivimos / vivís.",
     "examples": [("Como a las dos.", "", "I eat at two."), ("¿Dónde vives?", "", "Where do you live?"), ("Escribimos un correo.", "", "We are writing an email.")],
     "quiz": [("'We live' is…", ["vivemos", "vivimos", "viven", "vivo"], 1, "-ir verbs: -imos."), ("'You (tú) drink' is…", ["bebo", "bebe", "bebes", "bebéis"], 2, "tú → -es.")]},
    {"id": "neg_q", "title": "Negatives and questions", "hsk": 1,
     "blocks": [("no", "no", "v"), ("+ verb", "hablo francés", "o")],
     "explain": "To negate, put no right before the verb: No hablo francés. Questions can keep normal word order — your voice rises at the end, and in writing ¿ … ? wraps the sentence. Question words carry an accent: qué, dónde, cuándo, cómo, quién.",
     "examples": [("No tengo tiempo.", "", "I don't have time."), ("¿Hablas inglés?", "", "Do you speak English?"), ("¿Dónde trabajas?", "", "Where do you work?")],
     "quiz": [("'I don't eat meat' is…", ["Yo como no carne.", "No como carne.", "Como carne no.", "No carne como."], 1, "No goes before the verb."), ("How is a written question opened?", ["With ?", "With ¿", "With !", "It isn't"], 1, "¿ at the start, ? at the end.")]},
    {"id": "adj", "title": "Adjectives agree and come after", "hsk": 1,
     "blocks": [("Noun", "la casa", "s"), ("Adjective", "blanca", "o")],
     "explain": "Adjectives usually follow the noun and match it in gender and number: el coche rojo, la casa roja, los coches rojos. Adjectives ending in -e or a consonant only change for plural: un hombre interesante, una mujer interesante.",
     "examples": [("Tengo un coche rojo.", "", "I have a red car."), ("Las playas son bonitas.", "", "The beaches are pretty."), ("Es una ciudad interesante.", "", "It's an interesting city.")],
     "quiz": [("'A white house' is…", ["una blanca casa", "una casa blanco", "una casa blanca", "un casa blanca"], 2, "Noun first, feminine -a."), ("'The tall brothers' is…", ["los hermanos alto", "los hermanos altos", "las hermanos altos", "los altos hermano"], 1, "Plural masculine: altos.")]},
    {"id": "tener", "title": "TENER and TENER QUE", "hsk": 2,
     "blocks": [("tener que", "tengo que", "v"), ("+ infinitive", "trabajar", "o")],
     "explain": "Tener (tengo, tienes, tiene, tenemos, tenéis, tienen) means 'to have'. Spanish also uses it for age and feelings: tengo 30 años, tengo hambre (I'm hungry), tengo frío. Tener que + infinitive = to have to.",
     "examples": [("Tengo treinta años.", "", "I'm thirty years old."), ("Tenemos hambre.", "", "We're hungry."), ("Tengo que trabajar mañana.", "", "I have to work tomorrow.")],
     "quiz": [("'I'm 25 years old' is…", ["Soy 25 años.", "Estoy 25 años.", "Tengo 25 años.", "Hago 25 años."], 2, "Age uses tener."), ("'You have to study' is…", ["Tienes estudiar.", "Tienes que estudiar.", "Tienes de estudiar.", "Eres que estudiar."], 1, "tener que + infinitive.")]},
    {"id": "gustar", "title": "GUSTAR — what you like", "hsk": 2,
     "blocks": [("To me", "me", "s"), ("gusta / gustan", "gusta", "v"), ("Thing liked", "el café", "o")],
     "explain": "Gustar works backwards: the thing you like is the subject. Me gusta el café = coffee pleases me. Plural things take gustan: me gustan los perros. Activities take gusta + infinitive: me gusta viajar. Te gusta = you like, le gusta = he/she likes.",
     "examples": [("Me gusta el café.", "", "I like coffee."), ("Me gustan los libros.", "", "I like books."), ("¿Te gusta viajar?", "", "Do you like travelling?")],
     "quiz": [("'I like cats' is…", ["Me gusta los gatos.", "Me gustan los gatos.", "Yo gusto los gatos.", "Me gusto los gatos."], 1, "Plural thing → gustan."), ("'Does she like wine?' is…", ["¿Le gusta el vino?", "¿Ella gusta el vino?", "¿Te gusta el vino?", "¿Le gustan el vino?"], 0, "Le = to him/her.")]},
    {"id": "ir_a", "title": "The near future: IR A + infinitive", "hsk": 2,
     "blocks": [("ir", "voy", "s"), ("a", "a", "v"), ("Infinitive", "comer", "o")],
     "explain": "The easiest way to talk about the future: a form of ir (voy, vas, va, vamos, vais, van) + a + infinitive. Voy a viajar = I'm going to travel. Vamos a + infinitive also means 'let's …'.",
     "examples": [("Voy a estudiar esta noche.", "", "I'm going to study tonight."), ("¿Qué vas a hacer mañana?", "", "What are you going to do tomorrow?"), ("Vamos a comer.", "", "Let's eat.")],
     "quiz": [("'We're going to travel' is…", ["Vamos viajar.", "Vamos a viajar.", "Vamos a viajamos.", "Voy a viajar."], 1, "ir + a + infinitive."), ("'Vamos a empezar' can mean…", ["We started", "Let's begin", "We never begin", "Begin!"], 1, "Vamos a + infinitive = let's …")]},
    {"id": "preterite", "title": "The past: regular preterite", "hsk": 2,
     "blocks": [("-ar", "hablé / habló", "s"), ("-er / -ir", "comí / comió", "o")],
     "explain": "For finished actions in the past. -ar: -é, -aste, -ó, -amos, -asteis, -aron. -er/-ir: -í, -iste, -ió, -imos, -isteis, -ieron. The accent matters: hablo = I speak, habló = he spoke.",
     "examples": [("Ayer hablé con mi jefe.", "", "Yesterday I spoke with my boss."), ("Comimos paella el domingo.", "", "We ate paella on Sunday."), ("¿Viviste en México?", "", "Did you live in Mexico?")],
     "quiz": [("'I spoke' is…", ["hablo", "hablé", "habló", "hablaba"], 1, "yo → -é."), ("'Habló' means…", ["I speak", "he/she spoke", "speak!", "we spoke"], 1, "The accent on -ó marks 'he/she' in the past.")]},
]

# ---------------------------------------------------------------- SCENARIOS (scripted role-plays)
SCENARIOS = [
    {"id": "meet", "title": "First meeting", "emoji": "🤝", "hsk": 1, "desc": "Introduce yourself to someone new.",
     "steps": [
        {"t": ("¡Hola! ¿Cómo te llamas?", "", "Hi! What's your name?"),
         "replies": [("Me llamo {name}.", "", "My name is {name}."), ("Hola, soy {name}.", "", "Hi, I'm {name}.")]},
        {"t": ("¡Encantado! ¿De dónde eres?", "", "Nice to meet you! Where are you from?"),
         "replies": [("Soy de Estados Unidos.", "", "I'm from the United States."), ("Soy de Francia.", "", "I'm from France."), ("Soy de Alemania.", "", "I'm from Germany.")]},
        {"t": ("¿A qué te dedicas?", "", "What do you do?"),
         "replies": [("Trabajo en una empresa.", "", "I work at a company."), ("Soy ingeniero.", "", "I'm an engineer."), ("Soy estudiante.", "", "I'm a student.")]},
        {"t": ("¡Hablas muy bien español!", "", "You speak Spanish very well!"),
         "replies": [("Gracias, hablo un poco.", "", "Thanks, I speak a little."), ("¡Muchas gracias!", "", "Thank you very much!")]},
        {"t": ("Bueno, ¡hasta luego!", "", "Well, see you later!"),
         "replies": [("¡Hasta luego!", "", "See you later!"), ("¡Adiós!", "", "Goodbye!")]},
     ]},
    {"id": "tapas", "title": "At the tapas bar", "emoji": "🍷", "hsk": 1, "desc": "Order drinks and tapas, then pay.",
     "steps": [
        {"t": ("¡Buenas! ¿Qué os pongo?", "", "Hi! What can I get you? (Spain)"),
         "replies": [("Una caña, por favor.", "", "A small beer, please."), ("Un vino tinto, por favor.", "", "A red wine, please."), ("Un agua, por favor.", "", "A water, please.")]},
        {"t": ("¿Algo para picar?", "", "Something to nibble?"),
         "replies": [("Sí, una tapa de jamón.", "", "Yes, a tapa of ham."), ("Unas patatas bravas, por favor.", "", "Some patatas bravas, please."), ("No, gracias.", "", "No, thanks.")]},
        {"t": ("¿Qué tal todo?", "", "How is everything?"),
         "replies": [("¡Está riquísimo!", "", "It's delicious!"), ("Muy bien, gracias.", "", "Very good, thanks.")]},
        {"t": ("¿Algo más?", "", "Anything else?"),
         "replies": [("No, la cuenta, por favor.", "", "No, the bill please."), ("Nada más, gracias.", "", "Nothing else, thanks.")]},
     ]},
    {"id": "market", "title": "At the market", "emoji": "🍊", "hsk": 2, "desc": "Buy fruit and ask about prices.",
     "steps": [
        {"t": ("¡Buenos días! ¿Qué le pongo?", "", "Good morning! What can I get you?"),
         "replies": [("Un kilo de naranjas, por favor.", "", "A kilo of oranges, please."), ("¿Cuánto cuestan las fresas?", "", "How much are the strawberries?")]},
        {"t": ("Son tres euros el kilo.", "", "They're three euros a kilo."),
         "replies": [("Vale, me llevo dos kilos.", "", "OK, I'll take two kilos."), ("Es un poco caro.", "", "It's a bit expensive.")]},
        {"t": ("¿Algo más?", "", "Anything else?"),
         "replies": [("No, nada más. ¿Cuánto es?", "", "No, nothing else. How much is it?"), ("Sí, un melón.", "", "Yes, a melon.")]},
        {"t": ("Son seis euros.", "", "That's six euros."),
         "replies": [("¿Puedo pagar con tarjeta?", "", "Can I pay by card?"), ("Aquí tiene, gracias.", "", "Here you are, thanks.")]},
     ]},
    {"id": "taxi", "title": "Taking a taxi", "emoji": "🚕", "hsk": 2, "desc": "Tell the driver where to go.",
     "steps": [
        {"t": ("Buenas tardes, ¿adónde vamos?", "", "Good afternoon, where are we going?"),
         "replies": [("Al aeropuerto, por favor.", "", "To the airport, please."), ("A la estación, por favor.", "", "To the station, please."), ("Al hotel Princesa, por favor.", "", "To the Princesa hotel, please.")]},
        {"t": ("¿Está de vacaciones?", "", "Are you on holiday?"),
         "replies": [("No, estoy aquí por trabajo.", "", "No, I'm here for work."), ("Sí, me encanta España.", "", "Yes, I love Spain.")]},
        {"t": ("Ya hemos llegado. Son veinte euros.", "", "We've arrived. That's twenty euros."),
         "replies": [("Aquí tiene. ¡Gracias!", "", "Here you are. Thanks!"), ("¿Puedo pagar con tarjeta?", "", "Can I pay by card?")]},
     ]},
    {"id": "factory", "title": "Factory visit", "emoji": "🏭", "hsk": 3, "desc": "Discuss products and delivery with a supplier.",
     "steps": [
        {"t": ("¡Bienvenido a nuestra fábrica!", "", "Welcome to our factory!"),
         "replies": [("Gracias. La fábrica es muy grande.", "", "Thanks. The factory is very big."), ("Es un placer trabajar con ustedes.", "", "It's a pleasure to work with you.")]},
        {"t": ("Este es nuestro nuevo producto.", "", "This is our new product."),
         "replies": [("¿Qué tal la calidad?", "", "How is the quality?"), ("¿Cuál es el precio?", "", "What is the price?"), ("Necesitamos ver una muestra.", "", "We need to see a sample.")]},
        {"t": ("La calidad es excelente y el precio es competitivo.", "", "The quality is excellent and the price is competitive."),
         "replies": [("¿Cuál es el plazo de entrega?", "", "What is the delivery time?"), ("¿Tienen material en el almacén?", "", "Do you have material in the warehouse?")]},
        {"t": ("Podemos entregar el mes que viene.", "", "We can deliver next month."),
         "replies": [("Perfecto, vamos a trabajar juntos.", "", "Perfect, let's work together."), ("¿Me enseña el contrato?", "", "Can you show me the contract?")]},
     ]},
]

# ---------------------------------------------------------------- LISTENING (speaker, text, '', english)
LISTENING = [
    {"id": "l1", "title": "At the café", "hsk": 1,
     "lines": [("A", "Hola, ¿qué quieres tomar?", "", "Hi, what would you like?"),
               ("B", "Un café con leche, por favor.", "", "A white coffee, please."),
               ("A", "Muy bien. Son dos euros.", "", "Very good. That's two euros.")],
     "qs": [("What does the customer order?", ["Tea", "White coffee", "Water", "Orange juice"], 1), ("How much is it?", ["1 euro", "2 euros", "5 euros", "10 euros"], 1)]},
    {"id": "l2", "title": "Family talk", "hsk": 1,
     "lines": [("A", "¿Tienes hermanos?", "", "Do you have siblings?"),
               ("B", "Sí, tengo un hermano y dos hermanas.", "", "Yes, I have a brother and two sisters."),
               ("A", "¿Y cuántos años tiene tu hermano?", "", "And how old is your brother?"),
               ("B", "Tiene veinte años.", "", "He's twenty.")],
     "qs": [("How many sisters does B have?", ["None", "One", "Two", "Three"], 2), ("How old is the brother?", ["12", "20", "30", "22"], 1)]},
    {"id": "l3", "title": "Weekend plans", "hsk": 1,
     "lines": [("A", "¿Qué vas a hacer el sábado?", "", "What are you doing on Saturday?"),
               ("B", "Por la mañana trabajo, pero por la tarde estoy libre.", "", "I work in the morning, but I'm free in the afternoon."),
               ("A", "¿Vamos a la playa a las cinco?", "", "Shall we go to the beach at five?"),
               ("B", "¡Vale, perfecto!", "", "OK, perfect!")],
     "qs": [("When is B free?", ["Saturday morning", "Saturday afternoon", "Sunday", "Never"], 1), ("Where will they go?", ["The cinema", "A restaurant", "The beach", "Work"], 2), ("At what time?", ["3:00", "4:00", "5:00", "8:00"], 2)]},
    {"id": "l4", "title": "Lost keys", "hsk": 2,
     "lines": [("A", "¿Qué buscas?", "", "What are you looking for?"),
               ("B", "Mis llaves. No las encuentro.", "", "My keys. I can't find them."),
               ("A", "¿No están en la mesa, al lado del ordenador?", "", "Aren't they on the table, next to the computer?"),
               ("B", "¡Sí! Muchas gracias.", "", "Yes! Thank you very much.")],
     "qs": [("What is B looking for?", ["A phone", "Keys", "A book", "Money"], 1), ("Where are they?", ["In the car", "On the table", "In the kitchen", "At work"], 1)]},
    {"id": "l5", "title": "Running late", "hsk": 2,
     "lines": [("A", "¿Dónde estás? La reunión ya ha empezado.", "", "Where are you? The meeting has already started."),
               ("B", "Lo siento, estoy en un taxi. Hay mucho tráfico.", "", "Sorry, I'm in a taxi. There's a lot of traffic."),
               ("A", "No pasa nada. ¿Cuándo llegas?", "", "No problem. When will you arrive?"),
               ("B", "En quince minutos, más o menos.", "", "In fifteen minutes, more or less.")],
     "qs": [("Where is B?", ["At the office", "In a taxi", "On a plane", "At home"], 1), ("Why is B late?", ["Traffic", "Illness", "Forgot", "The taxi is expensive"], 0), ("When will B arrive?", ["5 minutes", "15 minutes", "50 minutes", "1 hour"], 1)]},
    {"id": "l6", "title": "Supplier call", "hsk": 3,
     "lines": [("A", "Buenos días, llamo por nuestro pedido.", "", "Good morning, I'm calling about our order."),
               ("B", "Sí, ya hemos empezado la producción, pero hay un problema con el material.", "", "Yes, we've started production, but there's a problem with the material."),
               ("A", "¿Cuándo pueden hacer la entrega?", "", "When can you deliver?"),
               ("B", "El viernes de la semana que viene. Vamos a revisar la calidad, no se preocupe.", "", "Friday next week. We will check the quality, don't worry.")],
     "qs": [("What is the problem?", ["The price", "The material", "The contract", "The workers"], 1), ("When is the delivery?", ["Tomorrow", "This Monday", "Friday next week", "Next month"], 2), ("What does the supplier promise?", ["A discount", "To check the quality", "A new sample", "More stock"], 1)]},
]

# ---------------------------------------------------------------- PRONUNCIATION
SOUNDS = [  # (spelling, example, tip)
    ("a", "casa", "Open 'ah' as in 'father'. Every Spanish vowel is short and pure — no glide."),
    ("e", "mesa", "Like 'e' in 'pet', never 'ee'."),
    ("i", "sí", "Like 'ee' in 'see', but shorter."),
    ("o", "todo", "Pure 'o' — don't slide into 'oh-w' like English 'go'."),
    ("u", "uno", "Like 'oo' in 'food'."),
    ("h", "hola", "Always silent. Hola = 'ola'."),
    ("j", "jamón", "A breathy, throaty h — like the 'ch' in Scottish 'loch'."),
    ("ge / gi", "gente", "G before e or i sounds like j."),
    ("ga / go / gu", "gato", "Hard g, as in 'go'."),
    ("ll", "llamar", "Like 'y' in 'yes' for most speakers."),
    ("ñ", "mañana", "Like 'ny' in 'canyon'. It is a separate letter."),
    ("r", "pero", "A single quick tap of the tongue, like the 'tt' in American 'butter'."),
    ("rr / initial r", "perro", "Rolled trill. Also at the start of a word: rojo."),
    ("ce / ci / z", "cerveza", "Spain: 'th' as in 'think'. Latin America: 's'. Both are correct."),
    ("ca / co / cu, qu", "queso", "A 'k' sound. In que/qui the u is silent."),
    ("b / v", "vino", "Same sound! Between vowels it is soft: the lips barely touch."),
    ("d (between vowels)", "nada", "Soft, like 'th' in 'this'."),
    ("ch", "chico", "As in 'church'."),
    ("gü", "pingüino", "The dots mean: pronounce the u (gwee)."),
    ("x", "taxi", "Usually 'ks'. In México and Texas it sounds like j."),
]
STRESS_SETS = [  # same letters, different stress / accent, different words
    [("término", "end; term"), ("termino", "I finish"), ("terminó", "he/she finished")],
    [("práctico", "practical"), ("practico", "I practise"), ("practicó", "he/she practised")],
    [("papa", "potato"), ("papá", "dad")],
    [("esta", "this (f.)"), ("está", "is (located)")],
    [("hablo", "I speak"), ("habló", "he/she spoke")],
    [("tomo", "I take"), ("tomó", "he/she took")],
    [("sabana", "savannah"), ("sábana", "bed sheet")],
    [("canto", "I sing"), ("cantó", "he/she sang")],
    [("celebre", "that he celebrate"), ("célebre", "famous"), ("celebré", "I celebrated")],
    [("ingles", "groins"), ("inglés", "English")],
]
PAIRS = [  # minimal pairs ((word, meaning), (word, meaning), tip)
    (("pero", "but"), ("perro", "dog"), "One tap (r) vs a rolled trill (rr)."),
    (("caro", "expensive"), ("carro", "car (Latin America)"), "One tap vs trill."),
    (("cero", "zero"), ("cerro", "hill"), "One tap vs trill."),
    (("pelo", "hair"), ("pero", "but"), "l is steady; r is a quick tap."),
    (("una", "one"), ("uña", "fingernail"), "n vs ñ (ny)."),
    (("vaso", "glass"), ("paso", "step"), "Soft b/v vs a crisp p."),
    (("mano", "hand"), ("mono", "monkey"), "Keep the vowels pure."),
    (("peso", "weight"), ("piso", "flat; floor"), "e vs i."),
    (("casa", "house"), ("caza", "hunt"), "In Spain z is 'th'. In Latin America these sound alike!"),
    (("hola", "hello"), ("ola", "wave"), "Trick question: they sound exactly the same. The h is silent."),
]

# ---------------------------------------------------------------- CONJUGATION
PERSONS = ["yo", "tú", "él / ella / usted", "nosotros", "vosotros", "ellos / ustedes"]
PERSONS_EN = ["I", "you", "he / she / you (formal)", "we", "you all (Spain)", "they / you all"]
VERBS = [
    {"inf": "hablar", "en": "to speak", "type": "regular -ar", "present": "hablo hablas habla hablamos habláis hablan", "preterite": "hablé hablaste habló hablamos hablasteis hablaron"},
    {"inf": "trabajar", "en": "to work", "type": "regular -ar", "present": "trabajo trabajas trabaja trabajamos trabajáis trabajan", "preterite": "trabajé trabajaste trabajó trabajamos trabajasteis trabajaron"},
    {"inf": "comer", "en": "to eat", "type": "regular -er", "present": "como comes come comemos coméis comen", "preterite": "comí comiste comió comimos comisteis comieron"},
    {"inf": "aprender", "en": "to learn", "type": "regular -er", "present": "aprendo aprendes aprende aprendemos aprendéis aprenden", "preterite": "aprendí aprendiste aprendió aprendimos aprendisteis aprendieron"},
    {"inf": "vivir", "en": "to live", "type": "regular -ir", "present": "vivo vives vive vivimos vivís viven", "preterite": "viví viviste vivió vivimos vivisteis vivieron"},
    {"inf": "escribir", "en": "to write", "type": "regular -ir", "present": "escribo escribes escribe escribimos escribís escriben", "preterite": "escribí escribiste escribió escribimos escribisteis escribieron"},
    {"inf": "ser", "en": "to be (identity)", "type": "irregular", "present": "soy eres es somos sois son", "preterite": "fui fuiste fue fuimos fuisteis fueron"},
    {"inf": "estar", "en": "to be (state, place)", "type": "irregular", "present": "estoy estás está estamos estáis están", "preterite": "estuve estuviste estuvo estuvimos estuvisteis estuvieron"},
    {"inf": "tener", "en": "to have", "type": "irregular", "present": "tengo tienes tiene tenemos tenéis tienen", "preterite": "tuve tuviste tuvo tuvimos tuvisteis tuvieron"},
    {"inf": "ir", "en": "to go", "type": "irregular", "present": "voy vas va vamos vais van", "preterite": "fui fuiste fue fuimos fuisteis fueron"},
    {"inf": "hacer", "en": "to do; to make", "type": "irregular", "present": "hago haces hace hacemos hacéis hacen", "preterite": "hice hiciste hizo hicimos hicisteis hicieron"},
    {"inf": "poder", "en": "can; to be able", "type": "stem-changing o→ue", "present": "puedo puedes puede podemos podéis pueden", "preterite": "pude pudiste pudo pudimos pudisteis pudieron"},
    {"inf": "querer", "en": "to want; to love", "type": "stem-changing e→ie", "present": "quiero quieres quiere queremos queréis quieren", "preterite": "quise quisiste quiso quisimos quisisteis quisieron"},
    {"inf": "decir", "en": "to say", "type": "irregular", "present": "digo dices dice decimos decís dicen", "preterite": "dije dijiste dijo dijimos dijisteis dijeron"},
    {"inf": "venir", "en": "to come", "type": "irregular", "present": "vengo vienes viene venimos venís vienen", "preterite": "vine viniste vino vinimos vinisteis vinieron"},
]
for _v in VERBS:
    for _t in ("present", "preterite"):
        _v[_t] = _v[_t].split()
        assert len(_v[_t]) == 6, _v["inf"]

# ---------------------------------------------------------------- TEACHER — Maestro Paco
# {braces} mark the Spanish part that is spoken aloud; the rest is shown only.
TEACHER = {
    "name": "Maestro Paco", "title": "Maestro Paco", "title_py": "the matador of verbs",
    "lines": {
        "greet_morning": ["{¡Buenos días!} The arena is swept, the sun is up, and four words are waiting. {¡Vamos!}", "{¡Buenos días, campeón!} Coffee first? No. Words first. Coffee is the reward."],
        "greet_afternoon": ["{¡Buenas tardes!} Siesta is over. Back into the arena.", "{¡Hola, hola!} I was starting to sharpen my pencil out of boredom."],
        "greet_evening": ["{¡Buenas noches!} Late, but the bull does not care what time it is. Four words. {¡Venga!}", "{¡Buenas noches!} In Spain we have dinner at ten, so for us the day is still young. Let's go."],
        "greet_done": ["{¡Olé, olé y olé!} Today's faena is complete. The crowd is on its feet. That crowd is me.", "{¡Fenomenal!} Everything is unlocked. Go, rest, eat a croqueta. You earned it."],
        "greet_streak_lost": ["You skipped a day. The bull won that one. {Pero hoy no.} Today we win.", "{¡Hombre!} Where were you? No matter. A matador who falls gets back up. {¡Arriba!}"],
        "correct": ["¡Olé!", "¡Muy bien!", "¡Perfecto!", "¡Eso es!", "¡Bravo!", "¡Exacto!", "¡Correcto!", "¡Toma ya!"],
        "correct_en": ["Clean pass, the bull didn't even touch you.", "That's how a maestro does it.", "The crowd goes wild!", "Elegant. Like a veronica.", "Perfect footwork.", "Yes! I felt that one in my heart.", "Ha! Too easy for you.", "Next bull, please!"],
        "streak3": ["{¡Olé, olé, olé!} Three in a row! Throw the flowers into the ring!", "{¡Qué arte!} You're on fire. I may need a fire extinguisher."],
        "wrong": ["¡Uy!", "¡Ay, no!", "Casi…", "¡Cuidado!", "No, no, no."],
        "wrong_en": ["The bull got you that time. Get up, dust off, again.", "Close — but close only counts in horseshoes, not in bullfighting.", "Wrong cape, wrong bull. Look again.", "Ay, my heart! We will see this one again.", "Even great matadors get tossed sometimes. Again!", "The horns were THAT way, amigo."],
        "wrong_repeat": ["This word again? It charges at you every day. Tomorrow you face it again.", "{¡Otra vez este!} This one is your personal bull. I'm keeping it in the ring."],
        "new_word": ["New word! Listen first. Eyes on the cape, ears on the sound.", "{¡Palabra nueva!} Listen to where the stress falls.", "Next bull enters the ring. Listen."],
        "stage_discovery": ["Stage one: discovery. Four new words. Listen, repeat, feel the rhythm. Spanish is music."],
        "stage_review": ["Before the new bulls — the old ones. Let's see what you remember."],
        "stage_recognition": ["Stage two: recognition. Do you know them when they charge at you?"],
        "stage_pronunciation": ["Stage three: speak! Loud and proud, like you're calling across the plaza."],
        "stage_application": ["Stage four: real sentences. A word alone is a cape without a matador."],
        "stage_exam": ["The final faena. Eighty percent to win the ears. {¡Suerte!}"],
        "stage_mistakes": ["Now the words that tossed you today. We face them one more time."],
        "exam_pass": ["{¡Olé!} Exam passed! The president of the plaza waves the white handkerchief!", "{¡Aprobado!} Look at you, a real maestro."],
        "exam_fail": ["Not enough this time. Breathe. We face only the ones you missed. {Otra vez.}", "{¡Ay, ay, ay!} The bull won this round. Rematch — now."],
        "day_complete": ["{¡Enhorabuena!} Today's four words are yours. Tomorrow I test every one. {¡Hasta mañana!}", "{¡Olé!} Faena complete. You leave the ring on the shoulders of the crowd!"],
        "leave_attempt": ["{¿Adónde vas?} A matador never leaves the ring in the middle of the fight!", "{¡Quieto ahí!} We are not finished. Four words. That's all."],
        "idle": ["{¿Hola? ¿Hay alguien?} The bull is getting bored.", "I'm still here. Twirling my cape. Waiting."],
        "speak_good": ["{¡Qué bien suena!} That sounded like Madrid!", "{¡Perfecto!} A native would understand you without blinking."],
        "speak_tone": ["Almost! I understood, but one word was a bit off. Listen and copy the rhythm.", "Close! Put the stress on the right syllable — that's half of Spanish pronunciation."],
        "speak_bad": ["I didn't catch that. Louder, clearer — speak like the whole plaza must hear you!", "{Otra vez.} Open your mouth more. Spanish vowels are big and proud."],
        "levelup": ["{¡Subes de nivel!} Level up! They'll start writing songs about you.", "New level! Soon you'll fight bulls in Las Ventas."],
        "achievement": ["{¡Trofeo!} Achievement unlocked. Two ears and a tail!", "New trophy! Put it on the wall next to your diploma."],
        "review_good": ["Your memory is sharp like a sword. {¡Muy bien!}", "Excellent retention. The old bulls stay tamed."],
        "known_check": ["You know it already? {¡A ver!} Show me. Two questions."],
        "known_pass": ["{¡Vale, vale!} You do know it. I'll bring you a bigger bull.", "Respect. You weren't bluffing. Swapped."],
        "known_fail": ["Hmm. 'Know' is a big word. We learn it properly, {amigo}."],
        "game_win": ["{¡Victoria!} What a performance!", "{¡Ganaste!} The crowd throws roses!"],
        "game_lose": ["Defeated, but with honour. {¡La revancha!}", "{¡Ay!} The bull won. Again?"],
        "emergency": ["An emergency exit? {Bueno…} A wise matador knows when to leave the ring. But tomorrow you come back."],
        "welcome": ["{¡Hola! Soy el Maestro Paco.} In the bullring a maestro faces the bull. In my class, YOU face the words. Four a day, no running away. {¡Vamos!}"],
    },
}


def all_target_text():
    out = []
    for _, (_, _, items) in PHRASES.items():
        out += [p[0] for p in items]
    for g in GRAMMAR:
        out += [e[0] for e in g["examples"]]
    for s in SCENARIOS:
        for st in s["steps"]:
            out.append(st["t"][0])
            out += [r[0] for r in st["replies"]]
    for l in LISTENING:
        out += [x[1] for x in l["lines"]]
    out += [s[1] for s in SOUNDS]
    for st in STRESS_SETS:
        out += [x[0] for x in st]
    for a, b, _ in PAIRS:
        out += [a[0], b[0]]
    for v in VERBS:
        out += [v["inf"]] + v["present"] + v["preterite"]
    return out


def _spoken(line):
    import re
    parts = re.findall(r"\{([^}]*)\}", line)
    return " ".join(parts)


def audio_texts():
    out = [(t, False) for t in all_target_text() if "{" not in t and "…" not in t]
    for k, lines in TEACHER["lines"].items():
        for l in lines:
            if k in ("correct", "wrong"):
                out.append((l, False))
            else:
                sp = _spoken(l)
                if sp:
                    out.append((sp, False))
    return out
