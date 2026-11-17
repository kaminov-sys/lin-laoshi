# -*- coding: utf-8 -*-
"""Phrases, grammar, conversation scenarios, listening dialogues,
pronunciation drills, radicals and the teacher's lines."""

# ---------------------------------------------------------------- PHRASES
# (segmented hanzi, pinyin, english, usage / grammar note)
PHRASES = {
    "intro": ("Introducing Myself", "🙋", [
        ("我 叫 …", "Wǒ jiào …", "My name is …", "叫 literally means 'to be called'. Put your name right after it — no 是 needed."),
        ("认识 你 很 高兴 。", "Rènshi nǐ hěn gāoxìng.", "Nice to meet you.", "Literally 'knowing you (is) very happy'. A fixed, polite formula."),
        ("我 是 美国 人 。", "Wǒ shì Měiguó rén.", "I am American.", "Country + 人 = nationality. Swap 美国 for your own country."),
        ("我 在 一 家 公司 工作 。", "Wǒ zài yì jiā gōngsī gōngzuò.", "I work at a company.", "在 + place comes BEFORE the verb: 'I at a company work'."),
        ("我 会 说 一点儿 中文 。", "Wǒ huì shuō yìdiǎnr Zhōngwén.", "I can speak a little Chinese.", "会 = a learned skill. 一点儿 softens it — and makes people very forgiving."),
        ("我 学 中文 学 了 三 个 月 。", "Wǒ xué Zhōngwén xué le sān ge yuè.", "I have been learning Chinese for three months.", "Verb is repeated when you state a duration after an object."),
    ]),
    "food": ("Ordering Food", "🍜", [
        ("服务员 ， 点菜 ！", "Fúwùyuán, diǎncài!", "Waiter, we'd like to order!", "Calling out 服务员 is normal and not rude in China."),
        ("我 要 这 个 。", "Wǒ yào zhè ge.", "I want this one.", "Point at the menu and say this. It works everywhere."),
        ("请 给 我 一 杯 水 。", "Qǐng gěi wǒ yì bēi shuǐ.", "Please give me a glass of water.", "请给我 + number + measure word + thing: the universal polite request."),
        ("不 要 辣 。", "Bú yào là.", "Not spicy, please.", "不 changes to 2nd tone (bú) before a 4th tone like 要."),
        ("很 好吃 ！", "Hěn hǎochī!", "Delicious!", "好 + verb = good to …: 好吃 (tasty), 好看 (good-looking), 好听 (pleasant to hear)."),
        ("买单 。", "Mǎidān.", "The bill, please.", "Short and universal. 结账 (jiézhàng) is the more formal alternative."),
    ]),
    "questions": ("Asking Questions", "❓", [
        ("这 是 什么 ？", "Zhè shì shénme?", "What is this?", "Question words stay where the answer would go — no word order change."),
        ("多少 钱 ？", "Duōshao qián?", "How much is it?", "The single most useful shopping phrase."),
        ("洗手间 在 哪儿 ？", "Xǐshǒujiān zài nǎr?", "Where is the restroom?", "Place + 在哪儿. Replace 洗手间 with anything you are looking for."),
        ("这 个 用 中文 怎么 说 ？", "Zhè ge yòng Zhōngwén zěnme shuō?", "How do you say this in Chinese?", "Your secret weapon for learning new words from real people."),
        ("你 可以 再 说 一 遍 吗 ？", "Nǐ kěyǐ zài shuō yí biàn ma?", "Can you say that again?", "再 = again (for future actions). 一遍 = one time through."),
        ("为什么 ？", "Wèi shénme?", "Why?", "Literally 'for what'."),
    ]),
    "shopping": ("Shopping", "🛍️", [
        ("我 想 买 这 个 。", "Wǒ xiǎng mǎi zhè ge.", "I'd like to buy this.", "想 + verb = would like to. Softer than 要."),
        ("太 贵 了 ！", "Tài guì le!", "Too expensive!", "太 … 了 wraps an adjective to mean 'too …'. Essential for bargaining."),
        ("能 便宜 一点儿 吗 ？", "Néng piányi yìdiǎnr ma?", "Can it be a bit cheaper?", "Adjective + 一点儿 = a bit more …"),
        ("有 没有 大 一点儿 的 ？", "Yǒu méiyǒu dà yìdiǎnr de?", "Do you have a bigger one?", "Verb-不/没-verb is another way to ask yes/no questions."),
        ("我 可以 用 手机 付 钱 吗 ？", "Wǒ kěyǐ yòng shǒujī fù qián ma?", "Can I pay by phone?", "In China nearly everyone pays by phone (WeChat / Alipay)."),
        ("我 不 要 了 ， 谢谢 。", "Wǒ bú yào le, xièxie.", "I don't want it anymore, thanks.", "了 here marks a change of mind / situation."),
    ]),
    "travel": ("Traveling", "✈️", [
        ("我 要 去 机场 。", "Wǒ yào qù jīchǎng.", "I need to go to the airport.", "Tell this to any taxi driver."),
        ("到 那儿 要 多 长 时间 ？", "Dào nàr yào duō cháng shíjiān?", "How long does it take to get there?", "多长时间 = how long (duration)."),
        ("请 在 这儿 停 。", "Qǐng zài zhèr tíng.", "Please stop here.", "在 + place + verb again: location before action."),
        ("我 订 了 一 个 房间 。", "Wǒ dìng le yí ge fángjiān.", "I booked a room.", "了 after the verb marks the completed action."),
        ("地铁站 怎么 走 ？", "Dìtiězhàn zěnme zǒu?", "How do I get to the subway station?", "Place + 怎么走 asks for directions."),
        ("我 迷路 了 。", "Wǒ mílù le.", "I'm lost.", "Hopefully you will not need it. You will need it."),
    ]),
    "work": ("Talking About Work", "💼", [
        ("你 做 什么 工作 ？", "Nǐ zuò shénme gōngzuò?", "What do you do for work?", "A normal small-talk question in China."),
        ("我 是 工程师 。", "Wǒ shì gōngchéngshī.", "I am an engineer.", "Swap in your job: 经理 manager, 老师 teacher, 医生 doctor."),
        ("我 今天 很 忙 。", "Wǒ jīntiān hěn máng.", "I'm very busy today.", "Time words go right after the subject, before the verb/adjective."),
        ("我们 几 点 开会 ？", "Wǒmen jǐ diǎn kāihuì?", "What time is our meeting?", "几点 = what time."),
        ("我 明天 给 你 发 邮件 。", "Wǒ míngtiān gěi nǐ fā yóujiàn.", "I'll send you an email tomorrow.", "给 + person + verb = do something for/to someone."),
        ("辛苦 了 ！", "Xīnkǔ le!", "Thanks for your hard work!", "Said to colleagues constantly. There is no neat English equivalent."),
    ]),
    "business": ("Professional Communication", "🏭", [
        ("这 是 我 的 名片 。", "Zhè shì wǒ de míngpiàn.", "This is my business card.", "Hand it over with both hands — it matters."),
        ("很 高兴 和 你们 合作 。", "Hěn gāoxìng hé nǐmen hézuò.", "Glad to cooperate with you.", "和 + person + verb = do something with someone."),
        ("价格 可以 谈 吗 ？", "Jiàgé kěyǐ tán ma?", "Is the price negotiable?", "谈 = to discuss / negotiate."),
        ("你们 什么 时候 可以 交货 ？", "Nǐmen shénme shíhou kěyǐ jiāohuò?", "When can you deliver?", "什么时候 sits in the time slot: after the subject."),
        ("质量 是 最 重要 的 。", "Zhìliàng shì zuì zhòngyào de.", "Quality is the most important thing.", "最 + adjective = the most …  是…的 adds emphasis."),
        ("我们 需要 看 一下 样品 。", "Wǒmen xūyào kàn yíxià yàngpǐn.", "We need to have a look at the sample.", "Verb + 一下 = do it briefly; softens a request."),
    ]),
    "daily": ("Everyday Conversations", "☀️", [
        ("你 吃 了 吗 ？", "Nǐ chī le ma?", "Have you eaten?", "A classic greeting — it means 'how are you', not a dinner invitation."),
        ("好 久 不 见 ！", "Hǎo jiǔ bú jiàn!", "Long time no see!", "Yes — English borrowed this phrase from Chinese."),
        ("没 问题 。", "Méi wèntí.", "No problem.", "没 negates 有. 'Have no problem.'"),
        ("我 听 不 懂 。", "Wǒ tīng bu dǒng.", "I don't understand (what I hear).", "Verb + 不 + result: cannot achieve the result. You will use this a lot."),
        ("慢 一点儿 ， 好 吗 ？", "Màn yìdiǎnr, hǎo ma?", "A bit slower, okay?", "Tag 好吗 onto a suggestion to make it a polite request."),
        ("加油 ！", "Jiāyóu!", "You can do it! / Go!", "Literally 'add oil'. Your teacher will say this to you. Often."),
    ]),
}

# ---------------------------------------------------------------- GRAMMAR
# blocks: (label, example, colour key)
GRAMMAR = [
    {"id": "svo", "title": "Basic word order: S + V + O", "hsk": 1,
     "blocks": [("Subject", "我", "s"), ("Verb", "喝", "v"), ("Object", "茶", "o")],
     "explain": "Good news: basic Chinese word order matches English — Subject, Verb, Object. Better news: verbs NEVER change. No conjugation, no tenses to memorise, no plurals. 我喝, 他喝, 我们喝 — always 喝.",
     "examples": [("我 喝 茶 。", "Wǒ hē chá.", "I drink tea."), ("他 学习 中文 。", "Tā xuéxí Zhōngwén.", "He studies Chinese."), ("我们 吃 米饭 。", "Wǒmen chī mǐfàn.", "We eat rice.")],
     "quiz": [("How does the verb 喝 change for 'he drinks'?", ["It doesn't change: 他喝", "他喝s", "他喝了 always", "他是喝"], 0, "Chinese verbs never conjugate."),
              ("Which sentence is correct?", ["我茶喝。", "喝我茶。", "我喝茶。", "茶喝我。"], 2, "Subject + Verb + Object.")]},
    {"id": "shi", "title": "是 — linking nouns", "hsk": 1,
     "blocks": [("A", "我", "s"), ("是", "是", "v"), ("B (noun)", "学生", "o")],
     "explain": "是 links two NOUNS: A = B. Never use 是 before an adjective — for that you need 很 (next lesson). Negate with 不: 不是.",
     "examples": [("我 是 学生 。", "Wǒ shì xuésheng.", "I am a student."), ("她 不 是 老师 。", "Tā bú shì lǎoshī.", "She is not a teacher."), ("这 是 我 的 朋友 。", "Zhè shì wǒ de péngyou.", "This is my friend.")],
     "quiz": [("'I am busy' is…", ["我是忙。", "我很忙。", "我忙是。", "是我忙。"], 1, "Adjectives take 很, not 是."),
              ("How do you negate 是?", ["没是", "不是", "是不", "无是"], 1, "不是 (bú shì).")]},
    {"id": "hen", "title": "很 + adjective", "hsk": 1,
     "blocks": [("Subject", "天气", "s"), ("很", "很", "v"), ("Adjective", "好", "o")],
     "explain": "Adjectives act like verbs in Chinese, so no 'to be' is needed. But a bare adjective sounds like a comparison, so 很 is added as a neutral link. It only means 'very' when you stress it.",
     "examples": [("我 很 忙 。", "Wǒ hěn máng.", "I am busy."), ("中国 菜 很 好吃 。", "Zhōngguó cài hěn hǎochī.", "Chinese food is delicious."), ("今天 不 冷 。", "Jīntiān bù lěng.", "It is not cold today.")],
     "quiz": [("Which is natural Chinese for 'She is pretty'?", ["她是漂亮。", "她很漂亮。", "她漂亮是。", "她有漂亮。"], 1, "Subject + 很 + adjective."),
              ("To negate an adjective sentence, 很 is replaced by…", ["不", "没", "吗", "的"], 0, "我不忙 — I am not busy.")]},
    {"id": "ma", "title": "Yes/no questions with 吗", "hsk": 1,
     "blocks": [("Statement", "你是学生", "s"), ("吗", "吗", "v"), ("?", "？", "o")],
     "explain": "Take any statement, add 吗 at the end — done. No word-order gymnastics. To answer, repeat the verb (是 / 不是, 喜欢 / 不喜欢). There is no single universal word for 'yes'.",
     "examples": [("你 是 学生 吗 ？", "Nǐ shì xuésheng ma?", "Are you a student?"), ("你 喜欢 喝 茶 吗 ？", "Nǐ xǐhuan hē chá ma?", "Do you like drinking tea?"), ("他 忙 吗 ？", "Tā máng ma?", "Is he busy?")],
     "quiz": [("Turn 他是老师 into a question:", ["吗他是老师？", "他是老师吗？", "是他老师吗？", "他吗是老师？"], 1, "吗 goes at the very end."),
              ("你喜欢茶吗？ A natural 'yes' answer is…", ["是的吗", "喜欢。", "吗。", "很。"], 1, "Repeat the verb to say yes.")]},
    {"id": "bu_mei", "title": "Negation: 不 vs 没", "hsk": 1,
     "blocks": [("Subject", "我", "s"), ("不 / 没", "不", "v"), ("Verb", "去", "o")],
     "explain": "不 negates habits, the present, the future, and adjectives. 没 negates 有 (always 没有, never 不有) and things that did not happen in the past.",
     "examples": [("我 不 喝 咖啡 。", "Wǒ bù hē kāfēi.", "I don't drink coffee."), ("我 没有 时间 。", "Wǒ méiyǒu shíjiān.", "I don't have time."), ("昨天 我 没 去 。", "Zuótiān wǒ méi qù.", "I didn't go yesterday.")],
     "quiz": [("'I don't have money' is…", ["我不有钱。", "我没有钱。", "我不钱。", "我没是钱。"], 1, "有 is always negated with 没."),
              ("'I didn't eat (earlier)' is…", ["我不吃。", "我没吃。", "我吃不。", "我吃没。"], 1, "Past non-events take 没.")]},
    {"id": "de", "title": "Possession with 的", "hsk": 1,
     "blocks": [("Owner", "我", "s"), ("的", "的", "v"), ("Thing", "手机", "o")],
     "explain": "的 works like 's in English. 我的 = my, 老师的 = the teacher's. With close relationships (family, home, company) the 的 is often dropped: 我妈妈, 我家.",
     "examples": [("这 是 我 的 手机 。", "Zhè shì wǒ de shǒujī.", "This is my phone."), ("他 是 我 的 同事 。", "Tā shì wǒ de tóngshì.", "He is my colleague."), ("我 妈妈 是 医生 。", "Wǒ māma shì yīshēng.", "My mom is a doctor.")],
     "quiz": [("'The teacher's book' is…", ["书的老师", "老师的书", "老师书的", "的老师书"], 1, "Owner + 的 + thing."),
              ("Which is most natural for 'my mom'?", ["我妈妈", "妈妈我", "妈妈的我", "我是妈妈"], 0, "的 is dropped for close family.")]},
    {"id": "measure", "title": "Measure words", "hsk": 1,
     "blocks": [("Number", "三", "s"), ("Measure", "个", "v"), ("Noun", "人", "o")],
     "explain": "You cannot put a number directly before a noun. A measure word goes between: 三个人. 个 is the all-purpose one. Common others: 本 (books), 杯 (cups), 张 (flat things), 家 (companies). Before a measure word 'two' is 两, not 二.",
     "examples": [("我 有 三 个 朋友 。", "Wǒ yǒu sān ge péngyou.", "I have three friends."), ("我 要 两 杯 咖啡 。", "Wǒ yào liǎng bēi kāfēi.", "I want two cups of coffee."), ("这 本 书 很 好 。", "Zhè běn shū hěn hǎo.", "This book is very good.")],
     "quiz": [("'Two people' is…", ["二人个", "两个人", "二个人", "两人个"], 1, "两 + measure word + noun."),
              ("Which measure word goes with 书 (book)?", ["杯", "本", "张", "家"], 1, "本 is for bound things like books.")]},
    {"id": "zai", "title": "Location with 在", "hsk": 1,
     "blocks": [("Subject", "我", "s"), ("在 + Place", "在公司", "v"), ("Verb", "工作", "o")],
     "explain": "Where something happens comes BEFORE the action: 'I at-the-company work'. On its own, 在 simply means 'to be at': 我在家.",
     "examples": [("我 在 家 。", "Wǒ zài jiā.", "I am at home."), ("我 在 北京 工作 。", "Wǒ zài Běijīng gōngzuò.", "I work in Beijing."), ("他 在 饭店 吃饭 。", "Tā zài fàndiàn chīfàn.", "He is eating at the restaurant.")],
     "quiz": [("'I study at school' is…", ["我学习在学校。", "我在学校学习。", "在我学校学习。", "学校我在学习。"], 1, "Place before the verb."),
              ("你在哪儿？ asks…", ["Who are you?", "Where are you?", "What are you?", "When are you?"], 1, "在哪儿 = at where.")]},
    {"id": "time", "title": "Time goes before the verb", "hsk": 1,
     "blocks": [("Subject", "我", "s"), ("Time", "明天", "v"), ("Verb phrase", "去北京", "o")],
     "explain": "Time words go right after the subject (or right before it) — never at the end like in English. Because verbs have no tense, the time word does the work.",
     "examples": [("我 明天 去 北京 。", "Wǒ míngtiān qù Běijīng.", "I am going to Beijing tomorrow."), ("我们 三 点 开会 。", "Wǒmen sān diǎn kāihuì.", "We have a meeting at three."), ("今天 我 很 忙 。", "Jīntiān wǒ hěn máng.", "I am busy today.")],
     "quiz": [("Which is correct for 'I work today'?", ["我工作今天。", "我今天工作。", "工作我今天。", "我工今天作。"], 1, "Subject + time + verb."),
              ("How does Chinese show the future in 我明天去?", ["A future verb ending", "The time word 明天", "The particle 吗", "Tone change"], 1, "Time words carry the tense.")]},
    {"id": "le", "title": "Completed actions with 了", "hsk": 2,
     "blocks": [("Subject", "我", "s"), ("Verb + 了", "吃了", "v"), ("Object", "早饭", "o")],
     "explain": "了 after a verb marks the action as completed. It is not a past tense — it is about completion. At the end of a sentence 了 marks a new situation: 我饿了 = I've become hungry. Negate with 没 and drop the 了.",
     "examples": [("我 吃 了 。", "Wǒ chī le.", "I have eaten."), ("他 买 了 一 个 手机 。", "Tā mǎi le yí ge shǒujī.", "He bought a phone."), ("我 没 买 。", "Wǒ méi mǎi.", "I didn't buy (it).")],
     "quiz": [("The negative of 我吃了 is…", ["我不吃了。", "我没吃。", "我没吃了。", "我吃不了。"], 1, "没 + verb, and 了 disappears."),
              ("我累了 means…", ["I was tired long ago", "I've become tired", "I am never tired", "Am I tired?"], 1, "Sentence-final 了 = change of state.")]},
    {"id": "want", "title": "想 / 要 / 会 / 能 / 可以", "hsk": 2,
     "blocks": [("Subject", "我", "s"), ("Modal", "想", "v"), ("Verb phrase", "去中国", "o")],
     "explain": "想 = would like to. 要 = want / going to (firmer). 会 = know how to (learned skill). 能 = able to (circumstances allow). 可以 = may (permission). All go straight before the verb.",
     "examples": [("我 想 去 中国 。", "Wǒ xiǎng qù Zhōngguó.", "I would like to go to China."), ("我 会 说 中文 。", "Wǒ huì shuō Zhōngwén.", "I can speak Chinese."), ("我 可以 坐 这儿 吗 ？", "Wǒ kěyǐ zuò zhèr ma?", "May I sit here?")],
     "quiz": [("'I know how to drive' uses…", ["想", "会", "可以", "要"], 1, "会 is for learned skills."),
              ("Asking permission uses…", ["会", "可以", "想", "是"], 1, "可以…吗？")]},
    {"id": "compare", "title": "Comparing with 比", "hsk": 2,
     "blocks": [("A", "今天", "s"), ("比 + B", "比昨天", "v"), ("Adjective", "冷", "o")],
     "explain": "A 比 B + adjective = A is more … than B. Do NOT add 很 — to say 'much more' add 多了 after the adjective. Negative: A 没有 B + adjective.",
     "examples": [("今天 比 昨天 冷 。", "Jīntiān bǐ zuótiān lěng.", "Today is colder than yesterday."), ("这 个 比 那 个 贵 。", "Zhè ge bǐ nà ge guì.", "This one is more expensive than that one."), ("他 比 我 高 。", "Tā bǐ wǒ gāo.", "He is taller than me.")],
     "quiz": [("'I am busier than him' is…", ["我比他很忙。", "我比他忙。", "我忙比他。", "比他我忙。"], 1, "A 比 B + adjective, no 很."),
              ("这个比那个贵 means…", ["This is cheaper", "This is more expensive than that", "They cost the same", "That is more expensive"], 1, "A 比 B 贵.")]},
]

# ---------------------------------------------------------------- CONVERSATION SCENARIOS (scripted, clearly labelled in UI)
# each step: teacher line + list of acceptable replies (first is the model answer)
SCENARIOS = [
    {"id": "meet", "title": "First meeting", "emoji": "🤝", "hsk": 1, "desc": "Introduce yourself to someone new.",
     "steps": [
        {"t": ("你好！你叫什么名字？", "Nǐ hǎo! Nǐ jiào shénme míngzi?", "Hello! What is your name?"),
         "replies": [("我叫{name}。", "Wǒ jiào {name}.", "My name is {name}."), ("你好，我是{name}。", "Nǐ hǎo, wǒ shì {name}.", "Hello, I am {name}.")]},
        {"t": ("认识你很高兴！你是哪国人？", "Rènshi nǐ hěn gāoxìng! Nǐ shì nǎ guó rén?", "Nice to meet you! Which country are you from?"),
         "replies": [("我是美国人。", "Wǒ shì Měiguó rén.", "I am American."), ("我是法国人。", "Wǒ shì Fǎguó rén.", "I am French."), ("我是德国人。", "Wǒ shì Déguó rén.", "I am German.")]},
        {"t": ("你做什么工作？", "Nǐ zuò shénme gōngzuò?", "What work do you do?"),
         "replies": [("我在一家公司工作。", "Wǒ zài yì jiā gōngsī gōngzuò.", "I work at a company."), ("我是经理。", "Wǒ shì jīnglǐ.", "I am a manager."), ("我是学生。", "Wǒ shì xuésheng.", "I am a student.")]},
        {"t": ("你的中文很好！", "Nǐ de Zhōngwén hěn hǎo!", "Your Chinese is very good!"),
         "replies": [("哪里哪里，我会说一点儿。", "Nǎlǐ nǎlǐ, wǒ huì shuō yìdiǎnr.", "Not at all, I speak a little."), ("谢谢！", "Xièxie!", "Thank you!")]},
        {"t": ("再见！明天见！", "Zàijiàn! Míngtiān jiàn!", "Goodbye! See you tomorrow!"),
         "replies": [("再见！", "Zàijiàn!", "Goodbye!"), ("明天见！", "Míngtiān jiàn!", "See you tomorrow!")]},
     ]},
    {"id": "restaurant", "title": "At the restaurant", "emoji": "🍜", "hsk": 1, "desc": "Order food and pay the bill.",
     "steps": [
        {"t": ("你好！几位？", "Nǐ hǎo! Jǐ wèi?", "Hello! How many people?"),
         "replies": [("两个人。", "Liǎng ge rén.", "Two people."), ("一个人。", "Yí ge rén.", "One person.")]},
        {"t": ("请坐。你想吃什么？", "Qǐng zuò. Nǐ xiǎng chī shénme?", "Please sit. What would you like to eat?"),
         "replies": [("我要面条。", "Wǒ yào miàntiáo.", "I want noodles."), ("我想吃米饭和鱼。", "Wǒ xiǎng chī mǐfàn hé yú.", "I'd like rice and fish."), ("我要牛肉。", "Wǒ yào niúròu.", "I want beef.")]},
        {"t": ("你想喝什么？", "Nǐ xiǎng hē shénme?", "What would you like to drink?"),
         "replies": [("我要一杯茶。", "Wǒ yào yì bēi chá.", "I want a cup of tea."), ("请给我一杯水。", "Qǐng gěi wǒ yì bēi shuǐ.", "Please give me a glass of water."), ("我要啤酒。", "Wǒ yào píjiǔ.", "I want a beer.")]},
        {"t": ("菜怎么样？", "Cài zěnmeyàng?", "How is the food?"),
         "replies": [("很好吃！", "Hěn hǎochī!", "Delicious!"), ("太好吃了！", "Tài hǎochī le!", "So delicious!")]},
        {"t": ("还要别的吗？", "Hái yào bié de ma?", "Anything else?"),
         "replies": [("不要了，买单。", "Bú yào le, mǎidān.", "No more, the bill please."), ("服务员，买单！", "Fúwùyuán, mǎidān!", "Waiter, the bill!")]},
     ]},
    {"id": "shop", "title": "Bargaining at the market", "emoji": "🛍️", "hsk": 2, "desc": "Ask the price and negotiate.",
     "steps": [
        {"t": ("你好！你想买什么？", "Nǐ hǎo! Nǐ xiǎng mǎi shénme?", "Hello! What would you like to buy?"),
         "replies": [("我想买这个。", "Wǒ xiǎng mǎi zhè ge.", "I'd like to buy this."), ("这个多少钱？", "Zhè ge duōshao qián?", "How much is this?")]},
        {"t": ("这个三百块。", "Zhè ge sān bǎi kuài.", "This is three hundred yuan."),
         "replies": [("太贵了！", "Tài guì le!", "Too expensive!"), ("能便宜一点儿吗？", "Néng piányi yìdiǎnr ma?", "Can it be a bit cheaper?")]},
        {"t": ("好吧，两百五十块。", "Hǎo ba, liǎng bǎi wǔshí kuài.", "All right, two hundred and fifty."),
         "replies": [("两百块，可以吗？", "Liǎng bǎi kuài, kěyǐ ma?", "Two hundred, okay?"), ("还是太贵了。", "Háishi tài guì le.", "Still too expensive.")]},
        {"t": ("好，两百块。你很会买东西！", "Hǎo, liǎng bǎi kuài. Nǐ hěn huì mǎi dōngxi!", "Fine, two hundred. You are good at shopping!"),
         "replies": [("谢谢！我可以用手机付钱吗？", "Xièxie! Wǒ kěyǐ yòng shǒujī fù qián ma?", "Thanks! Can I pay by phone?"), ("谢谢！", "Xièxie!", "Thank you!")]},
     ]},
    {"id": "taxi", "title": "Taking a taxi", "emoji": "🚕", "hsk": 2, "desc": "Tell the driver where to go.",
     "steps": [
        {"t": ("你好，你去哪儿？", "Nǐ hǎo, nǐ qù nǎr?", "Hello, where are you going?"),
         "replies": [("我要去机场。", "Wǒ yào qù jīchǎng.", "I need to go to the airport."), ("我去火车站。", "Wǒ qù huǒchēzhàn.", "I am going to the train station."), ("我要去宾馆。", "Wǒ yào qù bīnguǎn.", "I need to go to the hotel.")]},
        {"t": ("好的。你是来旅游的吗？", "Hǎo de. Nǐ shì lái lǚyóu de ma?", "OK. Are you here for tourism?"),
         "replies": [("不是，我来工作。", "Bú shì, wǒ lái gōngzuò.", "No, I am here for work."), ("是的，我喜欢旅游。", "Shì de, wǒ xǐhuan lǚyóu.", "Yes, I like traveling.")]},
        {"t": ("到了。五十块。", "Dào le. Wǔshí kuài.", "We have arrived. Fifty yuan."),
         "replies": [("给你钱，谢谢！", "Gěi nǐ qián, xièxie!", "Here is the money, thanks!"), ("谢谢，再见！", "Xièxie, zàijiàn!", "Thanks, goodbye!")]},
     ]},
    {"id": "factory", "title": "Factory visit", "emoji": "🏭", "hsk": 4, "desc": "Talk with a supplier about products and delivery.",
     "steps": [
        {"t": ("欢迎来我们的工厂！", "Huānyíng lái wǒmen de gōngchǎng!", "Welcome to our factory!"),
         "replies": [("谢谢！你们的工厂很大。", "Xièxie! Nǐmen de gōngchǎng hěn dà.", "Thanks! Your factory is very big."), ("很高兴和你们合作。", "Hěn gāoxìng hé nǐmen hézuò.", "Glad to cooperate with you.")]},
        {"t": ("这是我们的新产品。", "Zhè shì wǒmen de xīn chǎnpǐn.", "This is our new product."),
         "replies": [("质量怎么样？", "Zhìliàng zěnmeyàng?", "How is the quality?"), ("价格是多少？", "Jiàgé shì duōshao?", "What is the price?"), ("我们需要看一下样品。", "Wǒmen xūyào kàn yíxià yàngpǐn.", "We need to look at a sample.")]},
        {"t": ("质量很好，价格也不贵。", "Zhìliàng hěn hǎo, jiàgé yě bú guì.", "The quality is good and the price is not high either."),
         "replies": [("你们什么时候可以交货？", "Nǐmen shénme shíhou kěyǐ jiāohuò?", "When can you deliver?"), ("你们有库存吗？", "Nǐmen yǒu kùcún ma?", "Do you have stock?")]},
        {"t": ("下个月可以交货。", "Xià ge yuè kěyǐ jiāohuò.", "We can deliver next month."),
         "replies": [("好，没问题。我们合作吧！", "Hǎo, méi wèntí. Wǒmen hézuò ba!", "Good, no problem. Let's work together!"), ("请给我看一下合同。", "Qǐng gěi wǒ kàn yíxià hétong.", "Please show me the contract.")]},
     ]},
]

# ---------------------------------------------------------------- LISTENING DIALOGUES
LISTENING = [
    {"id": "l1", "title": "At the café", "hsk": 1,
     "lines": [("A", "你好，你想喝什么？", "Nǐ hǎo, nǐ xiǎng hē shénme?", "Hello, what would you like to drink?"),
               ("B", "我要一杯咖啡。", "Wǒ yào yì bēi kāfēi.", "I want a cup of coffee."),
               ("A", "好的，十块钱。", "Hǎo de, shí kuài qián.", "OK, ten yuan.")],
     "qs": [("What does the customer order?", ["Tea", "Coffee", "Water", "Milk"], 1), ("How much is it?", ["5 yuan", "8 yuan", "10 yuan", "100 yuan"], 2)]},
    {"id": "l2", "title": "Family talk", "hsk": 1,
     "lines": [("A", "你家有几个人？", "Nǐ jiā yǒu jǐ ge rén?", "How many people are in your family?"),
               ("B", "我家有四个人：爸爸、妈妈、我和我女儿。", "Wǒ jiā yǒu sì ge rén: bàba, māma, wǒ hé wǒ nǚ'ér.", "Four: dad, mom, me and my daughter."),
               ("A", "你女儿几岁？", "Nǐ nǚ'ér jǐ suì?", "How old is your daughter?"),
               ("B", "她六岁。", "Tā liù suì.", "She is six.")],
     "qs": [("How many people are in B's family?", ["Three", "Four", "Five", "Six"], 1), ("How old is the daughter?", ["4", "5", "6", "10"], 2)]},
    {"id": "l3", "title": "Making plans", "hsk": 1,
     "lines": [("A", "明天你忙吗？", "Míngtiān nǐ máng ma?", "Are you busy tomorrow?"),
               ("B", "上午我工作，下午不忙。", "Shàngwǔ wǒ gōngzuò, xiàwǔ bù máng.", "I work in the morning; the afternoon is free."),
               ("A", "下午三点我们去喝茶，好吗？", "Xiàwǔ sān diǎn wǒmen qù hē chá, hǎo ma?", "Shall we go for tea at 3 p.m.?"),
               ("B", "好，明天见！", "Hǎo, míngtiān jiàn!", "Sure, see you tomorrow!")],
     "qs": [("When is B free?", ["Tomorrow morning", "Tomorrow afternoon", "Today", "Never"], 1), ("What will they do?", ["Eat noodles", "Go to work", "Drink tea", "Buy a phone"], 2), ("What time?", ["2 o'clock", "3 o'clock", "5 o'clock", "8 o'clock"], 1)]},
    {"id": "l4", "title": "Lost phone", "hsk": 2,
     "lines": [("A", "你在找什么？", "Nǐ zài zhǎo shénme?", "What are you looking for?"),
               ("B", "我在找我的手机。我的新手机很贵！", "Wǒ zài zhǎo wǒ de shǒujī. Wǒ de xīn shǒujī hěn guì!", "My phone. My new phone is expensive!"),
               ("A", "是黑色的吗？在电脑的左边。", "Shì hēisè de ma? Zài diànnǎo de zuǒbian.", "Is it black? It's to the left of the computer."),
               ("B", "太好了，谢谢你！", "Tài hǎo le, xièxie nǐ!", "Great, thank you!")],
     "qs": [("What is B looking for?", ["A computer", "A phone", "A book", "Money"], 1), ("What colour is it?", ["White", "Red", "Black", "Blue"], 2), ("Where is it?", ["Left of the computer", "Right of the computer", "At home", "In the taxi"], 0)]},
    {"id": "l5", "title": "Running late", "hsk": 2,
     "lines": [("A", "你到了吗？会议已经开始了。", "Nǐ dào le ma? Huìyì yǐjīng kāishǐ le.", "Have you arrived? The meeting has already started."),
               ("B", "对不起，我还在出租车上。机场很远。", "Duìbuqǐ, wǒ hái zài chūzūchē shang. Jīchǎng hěn yuǎn.", "Sorry, I'm still in the taxi. The airport is far."),
               ("A", "没关系。你几点能到？", "Méi guānxi. Nǐ jǐ diǎn néng dào?", "No problem. What time can you get here?"),
               ("B", "二十分钟。请等我一下！", "Èrshí fēnzhōng. Qǐng děng wǒ yíxià!", "Twenty minutes. Please wait for me!")],
     "qs": [("Where is B now?", ["In the office", "In a taxi", "On a plane", "At home"], 1), ("Why is B late?", ["The airport is far", "B is sick", "B forgot", "The taxi is expensive"], 0), ("How long until B arrives?", ["5 minutes", "10 minutes", "20 minutes", "2 hours"], 2)]},
    {"id": "l6", "title": "Supplier call", "hsk": 4,
     "lines": [("A", "你好，我们的订单怎么样了？", "Nǐ hǎo, wǒmen de dìngdān zěnmeyàng le?", "Hello, how is our order going?"),
               ("B", "我们已经开始生产了，但是材料有一个问题。", "Wǒmen yǐjīng kāishǐ shēngchǎn le, dànshì cáiliào yǒu yí ge wèntí.", "We've started production, but there is a problem with the materials."),
               ("A", "什么时候可以交货？", "Shénme shíhou kěyǐ jiāohuò?", "When can you deliver?"),
               ("B", "下个星期五。我们会检查质量，请放心。", "Xià ge xīngqī wǔ. Wǒmen huì jiǎnchá zhìliàng, qǐng fàngxīn.", "Next Friday. We will check the quality, don't worry.")],
     "qs": [("What is the problem about?", ["The price", "The materials", "The contract", "The workers"], 1), ("When is delivery?", ["Tomorrow", "Next Monday", "Next Friday", "Next month"], 2), ("What does the supplier promise?", ["A lower price", "To check quality", "A new sample", "More stock"], 1)]},
]

# ---------------------------------------------------------------- PRONUNCIATION
TONE_SETS = [  # same syllable, four tones (char, pinyin, meaning)
    [("妈", "mā", "mom"), ("麻", "má", "hemp"), ("马", "mǎ", "horse"), ("骂", "mà", "to scold")],
    [("汤", "tāng", "soup"), ("糖", "táng", "sugar"), ("躺", "tǎng", "to lie down"), ("烫", "tàng", "scalding")],
    [("书", "shū", "book"), ("熟", "shú", "ripe"), ("数", "shǔ", "to count"), ("树", "shù", "tree")],
    [("飞", "fēi", "to fly"), ("肥", "féi", "fat"), ("匪", "fěi", "bandit"), ("费", "fèi", "fee")],
    [("妻", "qī", "wife"), ("骑", "qí", "to ride"), ("起", "qǐ", "to rise"), ("气", "qì", "air")],
    [("烟", "yān", "smoke"), ("盐", "yán", "salt"), ("眼", "yǎn", "eye"), ("燕", "yàn", "swallow")],
    [("猪", "zhū", "pig"), ("竹", "zhú", "bamboo"), ("煮", "zhǔ", "to boil"), ("住", "zhù", "to live")],
    [("通", "tōng", "through"), ("同", "tóng", "same"), ("桶", "tǒng", "bucket"), ("痛", "tòng", "pain")],
]
TONE_PAIRS = [  # confusable real words differing mainly by tone
    (("买", "mǎi", "to buy"), ("卖", "mài", "to sell")),
    (("问", "wèn", "to ask"), ("吻", "wěn", "to kiss")),
    (("睡觉", "shuìjiào", "to sleep"), ("水饺", "shuǐjiǎo", "dumplings")),
    (("眼镜", "yǎnjìng", "glasses"), ("眼睛", "yǎnjing", "eyes")),
    (("杯子", "bēizi", "cup"), ("被子", "bèizi", "quilt")),
    (("老师", "lǎoshī", "teacher"), ("老实", "lǎoshi", "honest")),
    (("那", "nà", "that"), ("哪", "nǎ", "which")),
    (("四", "sì", "four"), ("死", "sǐ", "to die")),
]
INITIALS = [  # (pinyin initial, example char, example pinyin, how-to)
    ("b", "爸", "bà", "Like English 'b' in 'spy' — no puff of air."),
    ("p", "怕", "pà", "Like 'p' in 'pie' — with a strong puff of air."),
    ("m", "妈", "mā", "Same as English 'm'."),
    ("f", "发", "fā", "Same as English 'f'."),
    ("d", "大", "dà", "Like 't' in 'stay' — no puff."),
    ("t", "他", "tā", "Like 't' in 'tie' — strong puff."),
    ("n", "你", "nǐ", "Same as English 'n'."),
    ("l", "来", "lái", "Same as English 'l'."),
    ("g", "哥", "gē", "Like 'k' in 'sky' — no puff."),
    ("k", "看", "kàn", "Like 'k' in 'kite' — strong puff."),
    ("h", "好", "hǎo", "Rougher than English 'h', from the back of the throat."),
    ("j", "家", "jiā", "Tongue tip DOWN behind lower teeth; like 'jee' but flatter. No puff."),
    ("q", "七", "qī", "Same position as j, with a strong puff: like 'chee' with a smile."),
    ("x", "小", "xiǎo", "Same position again: a soft 'sh' made with a smile."),
    ("zh", "这", "zhè", "Curl tongue tip back; like 'j' in 'judge'. No puff."),
    ("ch", "吃", "chī", "Curled tongue + puff; like 'ch' in 'church'."),
    ("sh", "是", "shì", "Curled tongue; like 'sh' in 'shirt'."),
    ("r", "人", "rén", "Curled tongue; between English 'r' and the 's' in 'measure'."),
    ("z", "在", "zài", "Like 'ds' in 'kids'. No puff."),
    ("c", "菜", "cài", "Like 'ts' in 'cats' — with a strong puff. Never like 'k'!"),
    ("s", "三", "sān", "Same as English 's'."),
]
FINALS = [
    ("a", "他", "tā", "Open 'ah' as in 'father'."), ("o", "我", "wǒ", "Like 'aw' with rounded lips."),
    ("e", "喝", "hē", "Like 'uh' — the sound of mild disgust. Not 'ee'!"), ("i", "你", "nǐ", "Like 'ee' in 'see'."),
    ("u", "不", "bù", "Like 'oo' in 'food'."), ("ü", "女", "nǚ", "Say 'ee', then round your lips tight. Written 'u' after j/q/x/y."),
    ("ai", "来", "lái", "Like 'eye'."), ("ei", "给", "gěi", "Like 'ay' in 'day'."),
    ("ao", "好", "hǎo", "Like 'ow' in 'how'."), ("ou", "都", "dōu", "Like 'oh'."),
    ("an", "看", "kàn", "'ahn' — tongue finishes at the front."), ("en", "很", "hěn", "Like 'un' in 'under'."),
    ("ang", "忙", "máng", "'ahng' — finishes at the back of the mouth."), ("eng", "冷", "lěng", "Like 'ung' in 'hung'."),
    ("ong", "中", "zhōng", "'oong' with rounded lips."), ("er", "二", "èr", "Like American 'are', tongue curled."),
    ("ia", "家", "jiā", "'ee-ah' said quickly."), ("ie", "谢", "xiè", "'ee-eh' — like 'yeah' cut short."),
    ("iu", "六", "liù", "Actually 'i-ou': like 'yo'."), ("ian", "天", "tiān", "Sounds like 'yen', NOT 'yan'."),
    ("uo", "多", "duō", "'oo-aw'."), ("ui", "对", "duì", "Actually 'u-ei': like 'way'."),
    ("un", "问", "wèn", "Actually 'u-en': like 'wun'."), ("üe", "学", "xué", "'ü-eh'."),
]
TRICKY = [  # minimal pairs for discrimination: ((char, py), (char, py), tip)
    (("七", "qī"), ("吃", "chī"), "q: tongue flat & smiling.  ch: tongue curled back."),
    (("西", "xī"), ("师", "shī"), "x: tongue tip down, smile.  sh: tongue curled back."),
    (("鸡", "jī"), ("知", "zhī"), "j: flat tongue.  zh: curled tongue."),
    (("四", "sì"), ("是", "shì"), "s: tongue at the teeth.  sh: tongue curled back."),
    (("菜", "cài"), ("在", "zài"), "c has a strong puff of air; z has none."),
    (("女", "nǚ"), ("努", "nǔ"), "ü: lips rounded while saying 'ee'.  u: plain 'oo'."),
    (("去", "qù"), ("出", "chū"), "qu is really 'qü' — rounded 'ee'.  chu is 'choo'."),
    (("看", "kàn"), ("抗", "kàng"), "-n ends at the front of the mouth; -ng at the back."),
    (("人", "rén"), ("冷", "lěng"), "r: curled tongue buzz.  l: plain 'l'."),
    (("跑", "pǎo"), ("饱", "bǎo"), "p: puff of air.  b: no puff."),
]

# ---------------------------------------------------------------- RADICALS
RADICALS = [
    ("亻", "person", "你 他 们 住 做"), ("口", "mouth", "吃 喝 叫 吗 呢"), ("女", "woman", "她 妈 好 姐 妹"),
    ("氵", "water", "汉 没 洗 河 海"), ("讠", "speech", "说 话 请 谢 读"), ("扌", "hand", "打 找 把 提 换"),
    ("木", "tree / wood", "机 样 桌 椅 树"), ("日", "sun / day", "明 时 是 早 晚"), ("月", "moon / flesh", "朋 服 期 脑 有"),
    ("心", "heart", "想 您 忙 怎 意"), ("忄", "heart (side)", "忙 快 慢 情 懂"), ("辶", "walk", "这 远 近 进 道"),
    ("钅", "metal", "钱 钟 错 银 铁"), ("饣", "food", "饭 饿 饺 馆 饱"), ("火", "fire", "火 灯 热 烧 点"),
    ("土", "earth", "在 地 城 场 坐"), ("宀", "roof", "家 字 客 室 完"), ("艹", "grass", "菜 茶 药 花 英"),
    ("目", "eye", "看 眼 睡 睛 着"), ("门", "door", "们 问 间 闻 开"), ("纟", "silk / thread", "红 绿 给 经 纸"),
    ("子", "child", "学 孩 字 好 李"), ("贝", "shell / money", "贵 员 费 货 购"), ("车", "vehicle", "车 轻 辆 输 较"),
]

# ---------------------------------------------------------------- TEACHER LINES
TEACHER = {
    "name": "Lin Yue", "title": "林老师", "title_py": "Lín lǎoshī",
    "lines": {
        "greet_morning": ["早上好！Good morning. Your brain is fresh — let's use it before it notices.", "早！You're up early. I'm impressed. Slightly suspicious, but impressed."],
        "greet_afternoon": ["下午好！Perfect time for Chinese. It is always a perfect time for Chinese.", "你好！I was starting to wonder if you'd show up today."],
        "greet_evening": ["晚上好！Long day? Good. Four words, then you can rest.", "晚上好！Cutting it close today, aren't we? Let's go."],
        "greet_done": ["今天的任务完成了！Today's mission is complete. I'm proud of you — don't tell anyone I said that.", "你今天很棒！Everything is unlocked. Go play — or practise more. I know which one I'd pick."],
        "greet_streak_lost": ["You missed a day. I waited. 没关系 — but we start a new streak today, and this one we keep.", "欢迎回来。Welcome back. I won't mention yesterday. …I just did. Let's work."],
        "correct": ["对！", "很好！", "没错！", "太棒了！", "对了！", "不错！", "厉害！", "完全正确！"],
        "correct_en": ["Correct.", "Exactly right.", "See? You do listen.", "Nice. Don't let it go to your head.", "That's the one.", "Clean answer.", "Good — next!", "Yes! I felt that one."],
        "streak3": ["三个连对！Three in a row. Who are you and what did you do with my student?", "连续答对！You're on a roll. I'm almost running out of sarcasm."],
        "wrong": ["不对。", "哎呀！", "错了。", "再想想。", "不是这个。"],
        "wrong_en": ["Not quite. Look again.", "Hmm. That was… creative.", "Wrong — but now you'll remember it.", "Close. In the way that Beijing is close to Shanghai.", "No. We'll see this one again, I promise.", "My grandmother's cat knows this one. Again!"],
        "wrong_repeat": ["This word again? It's becoming your nemesis. I'll make sure you two meet often.", "又是这个词！I'm adding it to your special list."],
        "new_word": ["New word. Listen first — don't read, listen.", "新词！Watch my mouth, listen to the tones.", "Here comes the next one. Ears open."],
        "stage_discovery": ["Stage one: discovery. Four new words. Listen, repeat, and don't rush me."],
        "stage_review": ["Before anything new — let's see what survived from the last few days."],
        "stage_recognition": ["Stage two: recognition. Let's see if they stuck for more than thirty seconds."],
        "stage_pronunciation": ["Stage three: your turn to speak. Yes, out loud. Nobody's listening except me."],
        "stage_application": ["Stage four: application. Words are useless until you use them."],
        "stage_exam": ["Final exam. Eighty percent to pass. No pressure. 加油！"],
        "stage_mistakes": ["Now let's revisit what went wrong. Mistakes are just lessons that haven't finished yet."],
        "exam_pass": ["通过了！You passed. That's what I like to see.", "考试通过！I knew you could. Mostly."],
        "exam_fail": ["Not enough. We go again — only the ones you missed. 再来一次。", "没通过。Don't sulk. Again, and this time with feeling."],
        "day_complete": ["恭喜你！今天的目标完成了。Four new words are yours. See you tomorrow — and I will be checking.", "太棒了！Today's objectives are complete. Tomorrow I'll test every single one. Sleep well!"],
        "leave_attempt": ["你要去哪儿？Where do you think you're going? Your objectives aren't finished.", "还没完呢！We're not done. Four words. That's all I ask."],
        "idle": ["还在吗？Still there? The words won't learn themselves.", "I can wait. I'm very patient. Unfortunately for you."],
        "speak_good": ["发音很好！Good pronunciation. I understood you perfectly.", "不错！That sounded like real Mandarin."],
        "speak_tone": ["I understood the sounds, but watch the tones. Tones are not decoration — they ARE the word.", "声调！The tones wandered off. Listen to me once more and copy the melody."],
        "speak_bad": ["I couldn't quite catch that. Slower, clearer, and louder.", "再说一次。Again — and open your mouth more."],
        "levelup": ["升级了！Level up! You're becoming dangerous.", "新的等级！New level. I may have to start trying harder."],
        "achievement": ["成就解锁！Achievement unlocked. Frame it.", "新成就！Look at you, collecting trophies."],
        "review_good": ["Your memory is in good shape today.", "Good retention. The spaced repetition is working — don't break the chain."],
        "known_check": ["You say you already know it? Prove it. Two questions."],
        "known_pass": ["Fine, you do know it. I'll find you something harder.", "好吧。You weren't bluffing. Replaced."],
        "known_fail": ["Mm-hm. 'Know' is a strong word. We'll learn it properly."],
        "game_win": ["赢了！Victory! That was fun to watch.", "你赢了！Well played."],
        "game_lose": ["输了。Defeated. The words won this round — rematch?", "Ouch. Review and try again."],
        "emergency": ["An emergency exit? 好吧。I hope it's a real emergency. Your streak and I will remember this."],
        "welcome": ["你好！我是林老师。I'm Teacher Lin — your personal Chinese teacher. Every day: four new words, no excuses. I'm friendly, but I am not easy. 我们开始吧！"],
    },
}


def all_chinese_text():
    """Every piece of Chinese text used outside the core word list (for stroke data / audio caching)."""
    out = []
    for _, (_, _, items) in PHRASES.items():
        out += [p[0].replace(" ", "") for p in items]
    for g in GRAMMAR:
        out += [e[0].replace(" ", "") for e in g["examples"]]
        out += [b[1] for b in g["blocks"]]
    for s in SCENARIOS:
        for st in s["steps"]:
            out.append(st["t"][0])
            out += [r[0] for r in st["replies"]]
    for l in LISTENING:
        out += [x[1] for x in l["lines"]]
    for ts in TONE_SETS:
        out += [x[0] for x in ts]
    for a, b in TONE_PAIRS:
        out += [a[0], b[0]]
    out += [x[1] for x in INITIALS] + [x[1] for x in FINALS]
    for a, b, _ in TRICKY:
        out += [a[0], b[0]]
    for r in RADICALS:
        out += r[2].split()
    return out


def audio_texts():
    """(text, slow?) pairs worth pre-caching for offline use."""
    out = [(t, False) for t in all_chinese_text() if "{" not in t and "…" not in t]
    for ts in TONE_SETS:
        out += [(x[0], True) for x in ts]
    for k, lines in TEACHER["lines"].items():
        out += [(l, False) for l in lines]
    return out
