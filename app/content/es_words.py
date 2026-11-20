# -*- coding: utf-8 -*-
"""Spanish core vocabulary. One word per line:
term|english|category|level|emoji|example with the *term* marked|example english

Nouns carry their article (el / la) so gender is learned with the word. The marked text in the
example must equal the term (case-insensitive). Level: 1 = A1, 2 = A2, 3 = B1.
File order is curriculum order (4 new words per day)."""
from content import es_phon

RAW = r"""
hola|hello|everyday|1|👋|*Hola*, me llamo Paco.|Hello, my name is Paco.
gracias|thank you|everyday|1|🙏|Muchas *gracias*, amigo.|Thank you very much, friend.
sí|yes|everyday|1|✅|*Sí*, claro.|Yes, of course.
no|no; not|everyday|1|🚫|*No* hablo francés.|I don't speak French.
buenos días|good morning|everyday|1|☀️|*Buenos días*, señora.|Good morning, madam.
adiós|goodbye|everyday|1|🫡|*Adiós*, ¡hasta mañana!|Goodbye, see you tomorrow!
por favor|please|everyday|1|🤲|Un café, *por favor*.|A coffee, please.
encantado|nice to meet you (said by a man)|everyday|1|😄|*Encantado*, soy Paco.|Nice to meet you, I'm Paco.
yo|I|people|1|🙋|*Yo* soy de Madrid.|I am from Madrid.
tú|you (informal)|people|1|🫵|¿Y *tú*, de dónde eres?|And you, where are you from?
me llamo|my name is|everyday|1|📛|*Me llamo* Ana.|My name is Ana.
cómo|how|everyday|1|🛤️|¿*Cómo* estás?|How are you?
ser|to be (identity, origin, job)|verbs|1|🟰|Quiero *ser* médico.|I want to be a doctor.
estar|to be (place, mood, state)|verbs|1|📍|Me gusta *estar* en casa.|I like being at home.
él|he; him|people|1|👨|*Él* es mi amigo.|He is my friend.
ella|she; her|people|1|👩|*Ella* es profesora.|She is a teacher.
bien|well; fine|adjectives|1|👍|Estoy muy *bien*.|I am very well.
mal|badly; unwell|adjectives|1|👎|Hoy estoy *mal*.|Today I'm unwell.
muy|very|adjectives|1|💯|Es *muy* bonito.|It's very pretty.
qué|what|everyday|1|❓|¿*Qué* es esto?|What is this?
nosotros|we|people|1|👥|*Nosotros* somos amigos.|We are friends.
usted|you (formal)|people|1|🎩|¿Cómo está *usted*?|How are you? (formal)
el amigo|friend (male)|people|1|🤝|*El amigo* de Paco es simpático.|Paco's friend is nice.
la amiga|friend (female)|people|1|💐|*La amiga* de Ana vive aquí.|Ana's friend lives here.
uno|one|numbers|1|1️⃣|Solo tengo *uno*.|I only have one.
dos|two|numbers|1|2️⃣|Quiero *dos* cafés.|I want two coffees.
tres|three|numbers|1|3️⃣|Tengo *tres* hermanos.|I have three siblings.
cuatro|four|numbers|1|4️⃣|Aprendo *cuatro* palabras cada día.|I learn four words every day.
cinco|five|numbers|1|5️⃣|Son las *cinco*.|It's five o'clock.
seis|six|numbers|1|6️⃣|Me levanto a las *seis*.|I get up at six.
siete|seven|numbers|1|7️⃣|La semana tiene *siete* días.|The week has seven days.
ocho|eight|numbers|1|8️⃣|Trabajo *ocho* horas.|I work eight hours.
nueve|nine|numbers|1|9️⃣|Mi hijo tiene *nueve* años.|My son is nine years old.
diez|ten|numbers|1|🔟|Cuesta *diez* euros.|It costs ten euros.
tener|to have|verbs|1|🎒|Quiero *tener* un perro.|I want to have a dog.
hablar|to speak|verbs|1|🗣️|Me gusta *hablar* español.|I like speaking Spanish.
el profesor|teacher (male)|work|1|👨‍🏫|*El profesor* habla despacio.|The teacher speaks slowly.
el estudiante|student|work|1|🎓|*El estudiante* tiene una pregunta.|The student has a question.
el padre|father|family|1|👨‍👧|*El padre* de Ana es médico.|Ana's father is a doctor.
la madre|mother|family|1|👩‍👧|*La madre* de Paco cocina muy bien.|Paco's mother cooks very well.
la familia|family|family|1|👨‍👩‍👧|*La familia* es muy importante.|Family is very important.
la casa|house; home|places|1|🏠|*La casa* es grande.|The house is big.
comer|to eat|food|1|🍽️|Vamos a *comer* juntos.|Let's eat together.
beber|to drink|food|1|🥤|Quiero *beber* agua.|I want to drink water.
el agua|water (feminine, but takes "el")|food|1|💧|*El agua* está fría.|The water is cold.
el café|coffee|food|1|☕|*El café* está caliente.|The coffee is hot.
el pan|bread|food|1|🥖|*El pan* está muy bueno.|The bread is very good.
gustar|to like (literally: to please)|verbs|1|😍|Te va a *gustar* mucho.|You're going to like it a lot.
querer|to want; to love|verbs|1|❤️|Te voy a *querer* siempre.|I will love you forever.
ir|to go|verbs|1|➡️|Quiero *ir* a España.|I want to go to Spain.
venir|to come|verbs|1|⬅️|¿Puedes *venir* mañana?|Can you come tomorrow?
ver|to see; to watch|verbs|1|👀|Vamos a *ver* una película.|Let's watch a film.
escuchar|to listen|verbs|1|👂|Hay que *escuchar* con atención.|You have to listen carefully.
el español|Spanish (the language)|everyday|1|📕|*El español* es fácil.|Spanish is easy.
aprender|to learn|work|1|📚|Quiero *aprender* español.|I want to learn Spanish.
poder|can; to be able to|verbs|1|💪|Vas a *poder* hacerlo.|You're going to be able to do it.
lo siento|I'm sorry|everyday|1|🙇|*Lo siento*, llego tarde.|I'm sorry, I'm late.
de nada|you're welcome|everyday|1|😌|*De nada*, amigo.|You're welcome, friend.
hoy|today|time|1|📅|*Hoy* estoy muy ocupado.|Today I'm very busy.
mañana|tomorrow|time|1|🔜|Nos vemos *mañana*.|See you tomorrow.
ayer|yesterday|time|1|⏪|*Ayer* fui al cine.|Yesterday I went to the cinema.
ahora|now|time|1|⏰|Estoy aquí *ahora*.|I'm here now.
cuándo|when|everyday|1|⌛|¿*Cuándo* llegas?|When do you arrive?
dónde|where|everyday|1|🗺️|¿*Dónde* está el baño?|Where is the bathroom?
quién|who|everyday|1|🕵️|¿*Quién* es ella?|Who is she?
el baño|bathroom; toilet|places|1|🚻|*El baño* está al fondo.|The bathroom is at the back.
la hora|hour; time (on the clock)|time|1|🕒|*La hora* de comer es a las dos.|Lunchtime is at two.
el año|year|time|1|🗓️|*El año* tiene doce meses.|The year has twelve months.
el mes|month|time|1|🌗|*El mes* que viene voy a México.|Next month I'm going to Mexico.
la semana|week|time|1|📆|*La semana* pasada estuve en Sevilla.|Last week I was in Seville.
grande|big|adjectives|1|🐘|La fábrica es muy *grande*.|The factory is very big.
pequeño|small|adjectives|1|🐜|Mi piso es *pequeño*.|My flat is small.
mucho|a lot; much|adjectives|1|📈|Trabajo *mucho*.|I work a lot.
poco|little; a bit|adjectives|1|📉|Hablo un *poco* de español.|I speak a little Spanish.
el dinero|money|business|1|💰|No tengo *el dinero* aquí.|I don't have the money here.
cuánto|how much|numbers|1|🧮|¿*Cuánto* cuesta?|How much does it cost?
comprar|to buy|business|1|🛒|Quiero *comprar* pan.|I want to buy bread.
el euro|euro|business|1|💶|*El euro* es la moneda de España.|The euro is Spain's currency.
el trabajo|work; job|work|1|💼|*El trabajo* es interesante.|The work is interesting.
trabajar|to work|work|1|🛠️|Me gusta *trabajar* aquí.|I like working here.
hacer|to do; to make|verbs|1|🔨|¿Qué vas a *hacer* hoy?|What are you going to do today?
cansado|tired|adjectives|1|😩|Estoy muy *cansado*.|I'm very tired.
contento|happy; pleased|adjectives|1|😊|Estoy *contento* con mi trabajo.|I'm happy with my job.
conocer|to know (a person, a place)|verbs|1|🤝|Quiero *conocer* Barcelona.|I want to get to know Barcelona.
saber|to know (a fact)|verbs|1|💡|Quiero *saber* la verdad.|I want to know the truth.
también|also; too|everyday|1|➕|Yo *también* soy estudiante.|I'm a student too.
y|and|everyday|1|🔀|Paco *y* Ana son amigos.|Paco and Ana are friends.
el libro|book|everyday|1|📖|*El libro* está en la mesa.|The book is on the table.
el teléfono|telephone|technology|1|☎️|*El teléfono* no funciona.|The phone doesn't work.
el móvil|mobile phone (Spain)|technology|1|📱|*El móvil* está sin batería.|The mobile is out of battery.
el ordenador|computer (Spain)|technology|1|💻|*El ordenador* es nuevo.|The computer is new.
el tiempo|weather; time|everyday|1|🌤️|*El tiempo* es bueno en Málaga.|The weather is good in Málaga.
frío|cold|adjectives|1|🥶|Hoy hace *frío*.|It's cold today.
calor|heat ("hace calor" = it's hot)|adjectives|1|🥵|En Sevilla hace *calor*.|It's hot in Seville.
el restaurante|restaurant|places|1|🍽️|*El restaurante* abre a las ocho.|The restaurant opens at eight.
la comida|food; lunch|food|1|🥘|*La comida* española es deliciosa.|Spanish food is delicious.
rico|tasty; rich|food|1|😋|¡Qué *rico*!|How tasty!
el hijo|son|family|1|👦|*El hijo* de María tiene seis años.|María's son is six.
la hija|daughter|family|1|👧|*La hija* de Paco es muy simpática.|Paco's daughter is very nice.
el médico|doctor|work|1|🧑‍⚕️|*El médico* llega a las nueve.|The doctor arrives at nine.
el hospital|hospital|places|1|🏥|*El hospital* está cerca.|The hospital is nearby.
la escuela|school|places|1|🏫|*La escuela* está al lado del parque.|The school is next to the park.
la tienda|shop|places|1|🏪|*La tienda* cierra a las nueve.|The shop closes at nine.
la cosa|thing|everyday|1|📦|*La cosa* es complicada.|The thing is complicated.
necesitar|to need|verbs|1|🧰|Vas a *necesitar* un paraguas.|You're going to need an umbrella.
el avión|plane|travel|1|✈️|*El avión* sale a las diez.|The plane leaves at ten.
el taxi|taxi|travel|1|🚕|*El taxi* está aquí.|The taxi is here.
la estación|station|travel|1|🚉|*La estación* está lejos.|The station is far.
vivir|to live|verbs|1|🛏️|Quiero *vivir* en España.|I want to live in Spain.
dormir|to sleep|verbs|1|😴|Necesito *dormir* ocho horas.|I need to sleep eight hours.
la mañana|morning|time|1|🌄|*La mañana* es para trabajar.|The morning is for working.
la tarde|afternoon; evening|time|1|🌇|*La tarde* es tranquila.|The afternoon is quiet.
la noche|night|time|1|🌙|*La noche* en Madrid es larga.|Night in Madrid is long.
bonito|pretty; nice|adjectives|1|🌸|Es un pueblo muy *bonito*.|It's a very pretty village.
buenas noches|good night; good evening|everyday|1|🌃|*Buenas noches*, hasta mañana.|Good night, see you tomorrow.
caro|expensive|business|2|💎|Este móvil es muy *caro*.|This mobile is very expensive.
barato|cheap|business|2|🏷️|El menú del día es *barato*.|The set lunch is cheap.
rojo|red|colors|2|🟥|Mi coche es *rojo*.|My car is red.
blanco|white|colors|2|⬜|El vino *blanco* está frío.|The white wine is cold.
negro|black|colors|2|⬛|Quiero el abrigo *negro*.|I want the black coat.
azul|blue|colors|2|🟦|El mar es *azul*.|The sea is blue.
verde|green|colors|2|🟩|Me gusta el té *verde*.|I like green tea.
amarillo|yellow|colors|2|🟨|El limón es *amarillo*.|The lemon is yellow.
el color|colour|colors|2|🎨|*El color* azul es mi favorito.|Blue is my favourite colour.
veinte|twenty|numbers|2|🎲|Tengo *veinte* minutos.|I have twenty minutes.
cien|a hundred|numbers|2|💯|Cuesta *cien* euros.|It costs a hundred euros.
mil|a thousand|numbers|2|🔢|La fábrica tiene *mil* trabajadores.|The factory has a thousand workers.
el número|number|numbers|2|#️⃣|*El número* de teléfono es nuevo.|The phone number is new.
preguntar|to ask|verbs|2|🙋‍♂️|Quiero *preguntar* una cosa.|I want to ask something.
la pregunta|question|work|2|⁉️|*La pregunta* es fácil.|The question is easy.
ayudar|to help|verbs|2|🫶|¿Me puedes *ayudar*?|Can you help me?
esperar|to wait; to hope|verbs|2|⏳|Tenemos que *esperar* un poco.|We have to wait a bit.
la empresa|company|business|2|🏢|*La empresa* tiene oficinas en Valencia.|The company has offices in Valencia.
la oficina|office|work|2|🗄️|*La oficina* está en el tercer piso.|The office is on the third floor.
empezar|to start; to begin|verbs|2|▶️|Vamos a *empezar*.|Let's begin.
terminar|to finish|verbs|2|🏁|Tengo que *terminar* el informe.|I have to finish the report.
temprano|early|time|2|🐓|Me levanto *temprano*.|I get up early.
tarde|late|time|2|🐌|Siempre llegas *tarde*.|You're always late.
siempre|always|time|2|🔁|*Siempre* estudio por la mañana.|I always study in the morning.
nunca|never|time|2|🙅|*Nunca* bebo café por la noche.|I never drink coffee at night.
rápido|fast|adjectives|2|⚡|El tren es muy *rápido*.|The train is very fast.
despacio|slowly|adjectives|2|🐢|Habla más *despacio*, por favor.|Speak more slowly, please.
nuevo|new|adjectives|2|🆕|Mi móvil es *nuevo*.|My mobile is new.
lejos|far|adjectives|2|🔭|El aeropuerto está *lejos*.|The airport is far.
cerca|near; close|adjectives|2|📌|El hotel está *cerca*.|The hotel is close.
el aeropuerto|airport|travel|2|🛫|*El aeropuerto* está a veinte minutos.|The airport is twenty minutes away.
el hotel|hotel|travel|2|🏨|*El hotel* tiene piscina.|The hotel has a pool.
el billete|ticket (Spain)|travel|2|🎫|*El billete* cuesta treinta euros.|The ticket costs thirty euros.
viajar|to travel|travel|2|🧳|Me encanta *viajar*.|I love travelling.
el pasaporte|passport|travel|2|🛂|*El pasaporte*, por favor.|Your passport, please.
el metro|underground; metro|travel|2|🚇|*El metro* es rápido.|The metro is fast.
la izquierda|left|travel|2|↖️|Gira a *la izquierda*.|Turn left.
la derecha|right|travel|2|↗️|El banco está a *la derecha*.|The bank is on the right.
el huevo|egg|food|2|🥚|*El huevo* está frito.|The egg is fried.
la leche|milk|food|2|🥛|*La leche* está en la nevera.|The milk is in the fridge.
el pescado|fish (as food)|food|2|🐟|*El pescado* está fresco.|The fish is fresh.
la carne|meat|food|2|🥩|*La carne* está muy buena.|The meat is very good.
la fruta|fruit|food|2|🍎|*La fruta* es sana.|Fruit is healthy.
el vino|wine|food|2|🍷|*El vino* de Rioja es famoso.|Rioja wine is famous.
la cerveza|beer|food|2|🍺|*La cerveza* está fría.|The beer is cold.
la cuenta|the bill|food|2|🧾|*La cuenta*, por favor.|The bill, please.
el camarero|waiter|food|2|🧑‍🍳|*El camarero* es muy amable.|The waiter is very kind.
la carta|menu; letter|food|2|📋|¿Nos trae *la carta*?|Could you bring us the menu?
el hermano|brother|family|2|👱‍♂️|*El hermano* de Ana vive en Bilbao.|Ana's brother lives in Bilbao.
la hermana|sister|family|2|👱‍♀️|*La hermana* de Paco es abogada.|Paco's sister is a lawyer.
el niño|child; boy|family|2|🧒|*El niño* juega en el parque.|The boy plays in the park.
la mujer|woman; wife|family|2|👰|*La mujer* de Juan es médica.|Juan's wife is a doctor.
el marido|husband|family|2|🤵|*El marido* de Carmen cocina.|Carmen's husband cooks.
el compañero|colleague|work|2|🧑‍💼|*El compañero* de Paco es de Chile.|Paco's colleague is from Chile.
el jefe|boss|work|2|👔|*El jefe* está en una reunión.|The boss is in a meeting.
la reunión|meeting|work|2|📊|*La reunión* empieza a las diez.|The meeting starts at ten.
el correo|email; mail|technology|2|📧|*El correo* llegó ayer.|The email arrived yesterday.
internet|internet|technology|2|🌐|No hay *internet* en el hotel.|There's no internet at the hotel.
importante|important|adjectives|2|⭐|Esta reunión es muy *importante*.|This meeting is very important.
porque|because|everyday|2|🧩|Estudio *porque* me gusta.|I study because I like it.
pero|but|everyday|2|↩️|Quiero ir, *pero* no tengo tiempo.|I want to go, but I don't have time.
por qué|why|everyday|2|🧐|¿*Por qué* aprendes español?|Why are you learning Spanish?
juntos|together|everyday|2|👫|Vamos *juntos* al cine.|Let's go to the cinema together.
entender|to understand|verbs|2|🤓|No puedo *entender* nada.|I can't understand anything.
decir|to say; to tell|verbs|2|📣|¿Qué quieres *decir*?|What do you mean?
dar|to give|verbs|2|🎁|Te quiero *dar* un regalo.|I want to give you a gift.
buscar|to look for|verbs|2|🔎|Tengo que *buscar* mis llaves.|I have to look for my keys.
llegar|to arrive|verbs|2|🎯|Vamos a *llegar* tarde.|We're going to arrive late.
volver|to return; to come back|verbs|2|🔙|Quiero *volver* a casa.|I want to go back home.
abrir|to open|verbs|2|🚪|¿Puedes *abrir* la ventana?|Can you open the window?
escribir|to write|verbs|2|✍️|Tengo que *escribir* un correo.|I have to write an email.
leer|to read|verbs|2|📰|Me gusta *leer* por la noche.|I like reading at night.
la salud|health|everyday|2|🧘|*La salud* es lo más importante.|Health is the most important thing.
enfermo|sick; ill|everyday|2|🤒|Estoy *enfermo* hoy.|I'm ill today.
el deporte|sport|everyday|2|🏋️|*El deporte* es bueno para la salud.|Sport is good for your health.
alto|tall; high|adjectives|2|🦒|Mi hermano es muy *alto*.|My brother is very tall.
difícil|difficult|adjectives|2|🧗|El español no es *difícil*.|Spanish isn't difficult.
fácil|easy|adjectives|2|🍰|Esta pregunta es *fácil*.|This question is easy.
interesante|interesting|adjectives|2|🎉|El libro es muy *interesante*.|The book is very interesting.
la playa|beach|travel|2|🏖️|*La playa* está llena de gente.|The beach is full of people.
la ciudad|city|places|2|🏙️|*La ciudad* es muy bonita.|The city is very pretty.
la calle|street|places|2|🛣️|*La calle* es muy tranquila.|The street is very quiet.
la contraseña|password|technology|3|🔑|*La contraseña* no funciona.|The password doesn't work.
el programa|program; software|technology|3|💾|*El programa* es fácil de usar.|The program is easy to use.
los datos|data|technology|3|🗃️|*Los datos* están en el ordenador.|The data is on the computer.
la batería|battery|technology|3|🔋|*La batería* dura diez horas.|The battery lasts ten hours.
la fábrica|factory|business|3|🏭|*La fábrica* está en Zaragoza.|The factory is in Zaragoza.
producir|to produce|business|3|⚙️|Vamos a *producir* más este año.|We're going to produce more this year.
el producto|product|business|3|🛍️|*El producto* es nuevo.|The product is new.
la calidad|quality|business|3|🏅|*La calidad* es lo más importante.|Quality is the most important thing.
el cliente|customer; client|business|3|🧑‍🤝‍🧑|*El cliente* llega mañana.|The client arrives tomorrow.
el precio|price|business|3|💲|*El precio* es muy bueno.|The price is very good.
el pedido|order (purchase)|business|3|🗒️|*El pedido* llega el lunes.|The order arrives on Monday.
el contrato|contract|business|3|📝|*El contrato* está listo.|The contract is ready.
el proveedor|supplier|business|3|🚚|*El proveedor* es de Portugal.|The supplier is from Portugal.
el material|material|business|3|🧱|*El material* no ha llegado.|The material hasn't arrived.
la máquina|machine|business|3|🤖|*La máquina* es muy moderna.|The machine is very modern.
el trabajador|worker|business|3|👷|*El trabajador* lleva casco.|The worker wears a helmet.
revisar|to check; to inspect|business|3|🔍|Hay que *revisar* la calidad.|We need to check the quality.
la entrega|delivery|business|3|📬|*La entrega* es el viernes.|The delivery is on Friday.
la muestra|sample|business|3|🧪|*La muestra* llega mañana.|The sample arrives tomorrow.
el almacén|warehouse|business|3|🏬|*El almacén* está lleno.|The warehouse is full.
el coste|cost|business|3|💸|*El coste* es muy alto.|The cost is very high.
el plan|plan|business|3|🧭|*El plan* de producción está listo.|The production plan is ready.
la seguridad|safety; security|business|3|🦺|*La seguridad* es lo primero.|Safety comes first.
"""

FIELDS = ["hanzi", "english", "category", "level", "emoji", "ex_raw", "ex_english"]

CATEGORIES = {
    "everyday":   ("Everyday Expressions", "💬"),
    "people":     ("People & Pronouns", "🧑"),
    "verbs":      ("Essential Verbs", "🏃"),
    "adjectives": ("Describing Things", "✨"),
    "numbers":    ("Numbers", "🔢"),
    "colors":     ("Colours", "🎨"),
    "food":       ("Food & Drink", "🥘"),
    "family":     ("Family", "👨‍👩‍👧"),
    "work":       ("Work & Study", "💼"),
    "travel":     ("Travel", "✈️"),
    "technology": ("Technology", "💻"),
    "business":   ("Business & Manufacturing", "🏭"),
    "time":       ("Time", "⏰"),
    "places":     ("Places", "📍"),
}


def load_words():
    words, seen = [], set()
    for line in RAW.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        parts = line.split("|")
        if len(parts) != len(FIELDS):
            raise ValueError("Bad word line: " + line)
        w = dict(zip(FIELDS, parts))
        marked = w["ex_raw"].split("*")
        if len(marked) != 3 or marked[1].lower() != w["hanzi"].lower():
            raise ValueError("Example must mark the term exactly: " + line)
        if w["hanzi"] in seen:
            raise ValueError("Duplicate word: " + w["hanzi"])
        seen.add(w["hanzi"])
        w["hsk"] = int(w.pop("level"))
        w["pinyin"] = es_phon.pron(w["hanzi"])
        w["example"] = w["ex_raw"].replace("*", "")
        w["ex_tokens"] = es_phon.tokenize(w["ex_raw"])
        w["ex_target"] = marked[1]
        w["ex_seg"] = " ".join(w["ex_tokens"])
        w["ex_pinyin"] = ""
        del w["ex_raw"]
        w["id"] = w["order"] = len(words) + 1
        words.append(w)
    return words
