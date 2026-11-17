# -*- coding: utf-8 -*-
"""Core vocabulary curriculum.

One word per line:
hanzi|pinyin|english|category|hsk|emoji|example (space-segmented)|example pinyin|example english

The order of this file IS the curriculum order (4 new words per day).
"""

RAW = r"""
你好|nǐ hǎo|hello|everyday|1|👋|你好 ， 我 是 林 老师 。|Nǐ hǎo, wǒ shì Lín lǎoshī.|Hello, I am Teacher Lin.
谢谢|xièxie|thank you|everyday|1|🙏|谢谢 你 。|Xièxie nǐ.|Thank you.
我|wǒ|I; me|people|1|🙋|我 是 学生 。|Wǒ shì xuésheng.|I am a student.
你|nǐ|you|people|1|🫵|你 好 吗 ？|Nǐ hǎo ma?|How are you?
是|shì|to be (am / is / are)|verbs|1|🟰|他 是 我 的 朋友 。|Tā shì wǒ de péngyou.|He is my friend.
不|bù|not; no|everyday|1|🚫|我 不 是 老师 。|Wǒ bú shì lǎoshī.|I am not a teacher.
好|hǎo|good; well|adjectives|1|👍|今天 天气 很 好 。|Jīntiān tiānqì hěn hǎo.|The weather is good today.
再见|zàijiàn|goodbye|everyday|1|👋|老师 ， 再见 ！|Lǎoshī, zàijiàn!|Goodbye, teacher!
他|tā|he; him|people|1|👨|他 是 中国 人 。|Tā shì Zhōngguó rén.|He is Chinese.
她|tā|she; her|people|1|👩|她 很 忙 。|Tā hěn máng.|She is busy.
我们|wǒmen|we; us|people|1|👥|我们 是 朋友 。|Wǒmen shì péngyou.|We are friends.
人|rén|person; people|people|1|🧍|这 个 人 是 谁 ？|Zhè ge rén shì shéi?|Who is this person?
叫|jiào|to be called; to call|verbs|1|📛|我 叫 大卫 。|Wǒ jiào Dàwèi.|My name is David.
什么|shénme|what|everyday|1|❓|这 是 什么 ？|Zhè shì shénme?|What is this?
名字|míngzi|name|everyday|1|🏷️|你 叫 什么 名字 ？|Nǐ jiào shénme míngzi?|What is your name?
中国|Zhōngguó|China|places|1|🇨🇳|我 想 去 中国 。|Wǒ xiǎng qù Zhōngguó.|I want to go to China.
吗|ma|(yes/no question particle)|everyday|1|❔|你 是 学生 吗 ？|Nǐ shì xuésheng ma?|Are you a student?
很|hěn|very|adjectives|1|💯|我 很 好 。|Wǒ hěn hǎo.|I am very well.
的|de|(possessive particle) 's; of|everyday|1|🔗|这 是 我 的 书 。|Zhè shì wǒ de shū.|This is my book.
老师|lǎoshī|teacher|work|1|👩‍🏫|我 的 老师 很 好 。|Wǒ de lǎoshī hěn hǎo.|My teacher is very good.
学生|xuésheng|student|work|1|🎓|他 是 好 学生 。|Tā shì hǎo xuésheng.|He is a good student.
朋友|péngyou|friend|people|1|🤝|她 是 我 的 好 朋友 。|Tā shì wǒ de hǎo péngyou.|She is my good friend.
这|zhè|this|everyday|1|👇|这 是 我 的 朋友 。|Zhè shì wǒ de péngyou.|This is my friend.
那|nà|that|everyday|1|👉|那 是 什么 ？|Nà shì shénme?|What is that?
一|yī|one|numbers|1|1️⃣|我 有 一 个 朋友 。|Wǒ yǒu yí ge péngyou.|I have one friend.
二|èr|two|numbers|1|2️⃣|二 月 很 冷 。|Èr yuè hěn lěng.|February is cold.
三|sān|three|numbers|1|3️⃣|我 有 三 本 书 。|Wǒ yǒu sān běn shū.|I have three books.
四|sì|four|numbers|1|4️⃣|我 每天 学 四 个 词 。|Wǒ měitiān xué sì ge cí.|I learn four words every day.
五|wǔ|five|numbers|1|5️⃣|现在 五 点 。|Xiànzài wǔ diǎn.|It is five o'clock now.
六|liù|six|numbers|1|6️⃣|我 六 点 起床 。|Wǒ liù diǎn qǐchuáng.|I get up at six.
七|qī|seven|numbers|1|7️⃣|一 个 星期 有 七 天 。|Yí ge xīngqī yǒu qī tiān.|A week has seven days.
八|bā|eight|numbers|1|8️⃣|我 八 点 上班 。|Wǒ bā diǎn shàngbān.|I start work at eight.
九|jiǔ|nine|numbers|1|9️⃣|现在 九 点 。|Xiànzài jiǔ diǎn.|It is nine o'clock now.
十|shí|ten|numbers|1|🔟|我 有 十 块 钱 。|Wǒ yǒu shí kuài qián.|I have ten yuan.
有|yǒu|to have; there is|verbs|1|🎒|我 有 一 个 问题 。|Wǒ yǒu yí ge wèntí.|I have a question.
没有|méiyǒu|to not have; there isn't|verbs|1|🈳|我 没有 钱 。|Wǒ méiyǒu qián.|I don't have money.
个|gè|(general measure word)|everyday|1|🔢|三 个 人|sān ge rén|three people
几|jǐ|how many (small number)|numbers|1|🤔|你 有 几 个 孩子 ？|Nǐ yǒu jǐ ge háizi?|How many children do you have?
爸爸|bàba|dad; father|family|1|👨‍👧|我 爸爸 是 医生 。|Wǒ bàba shì yīshēng.|My dad is a doctor.
妈妈|māma|mom; mother|family|1|👩‍👧|我 妈妈 很 漂亮 。|Wǒ māma hěn piàoliang.|My mom is very pretty.
家|jiā|home; family|family|1|🏠|我 家 有 四 个 人 。|Wǒ jiā yǒu sì ge rén.|There are four people in my family.
爱|ài|to love|verbs|1|❤️|我 爱 我 的 家 。|Wǒ ài wǒ de jiā.|I love my family.
吃|chī|to eat|food|1|🍽️|你 想 吃 什么 ？|Nǐ xiǎng chī shénme?|What do you want to eat?
喝|hē|to drink|food|1|🥤|我 想 喝 水 。|Wǒ xiǎng hē shuǐ.|I want to drink water.
水|shuǐ|water|food|1|💧|请 给 我 一 杯 水 。|Qǐng gěi wǒ yì bēi shuǐ.|Please give me a glass of water.
茶|chá|tea|food|1|🍵|中国 人 爱 喝 茶 。|Zhōngguó rén ài hē chá.|Chinese people love drinking tea.
米饭|mǐfàn|cooked rice|food|1|🍚|我 喜欢 吃 米饭 。|Wǒ xǐhuan chī mǐfàn.|I like eating rice.
喜欢|xǐhuan|to like|verbs|1|😍|我 喜欢 学 中文 。|Wǒ xǐhuan xué Zhōngwén.|I like learning Chinese.
想|xiǎng|to want; to think; to miss|verbs|1|💭|我 想 去 北京 。|Wǒ xiǎng qù Běijīng.|I want to go to Beijing.
去|qù|to go|verbs|1|➡️|你 去 哪儿 ？|Nǐ qù nǎr?|Where are you going?
来|lái|to come|verbs|1|⬅️|请 来 我 家 。|Qǐng lái wǒ jiā.|Please come to my home.
看|kàn|to look; to watch; to read|verbs|1|👀|我 喜欢 看 书 。|Wǒ xǐhuan kàn shū.|I like reading books.
听|tīng|to listen|verbs|1|👂|请 听 我 说 。|Qǐng tīng wǒ shuō.|Please listen to me.
说|shuō|to speak; to say|verbs|1|🗣️|你 会 说 中文 吗 ？|Nǐ huì shuō Zhōngwén ma?|Can you speak Chinese?
中文|Zhōngwén|Chinese language|everyday|1|🀄|我 的 中文 不 好 。|Wǒ de Zhōngwén bù hǎo.|My Chinese is not good.
学习|xuéxí|to study; to learn|work|1|📚|我 每天 学习 中文 。|Wǒ měitiān xuéxí Zhōngwén.|I study Chinese every day.
会|huì|can (know how to); will|verbs|1|💪|我 会 说 一点儿 中文 。|Wǒ huì shuō yìdiǎnr Zhōngwén.|I can speak a little Chinese.
请|qǐng|please; to invite|everyday|1|🤲|请 坐 。|Qǐng zuò.|Please sit down.
对不起|duìbuqǐ|sorry|everyday|1|🙇|对不起 ， 我 来 晚 了 。|Duìbuqǐ, wǒ lái wǎn le.|Sorry, I'm late.
没关系|méi guānxi|it's okay; never mind|everyday|1|😌|没关系 ， 我们 再 来 。|Méi guānxi, wǒmen zài lái.|It's okay, let's do it again.
今天|jīntiān|today|time|1|📅|今天 我 很 忙 。|Jīntiān wǒ hěn máng.|I am very busy today.
明天|míngtiān|tomorrow|time|1|🌅|明天 见 ！|Míngtiān jiàn!|See you tomorrow!
昨天|zuótiān|yesterday|time|1|⏪|昨天 我 没 去 。|Zuótiān wǒ méi qù.|I didn't go yesterday.
现在|xiànzài|now|time|1|⏰|现在 几 点 ？|Xiànzài jǐ diǎn?|What time is it now?
点|diǎn|o'clock; dot|time|1|🕒|我们 三 点 见 。|Wǒmen sān diǎn jiàn.|Let's meet at three o'clock.
年|nián|year|time|1|🗓️|我 学 了 一 年 中文 。|Wǒ xué le yì nián Zhōngwén.|I have studied Chinese for a year.
月|yuè|month; moon|time|1|🌙|我 八 月 去 中国 。|Wǒ bā yuè qù Zhōngguó.|I am going to China in August.
星期|xīngqī|week|time|1|📆|今天 星期 几 ？|Jīntiān xīngqī jǐ?|What day of the week is it today?
大|dà|big|adjectives|1|🐘|这 个 工厂 很 大 。|Zhè ge gōngchǎng hěn dà.|This factory is very big.
小|xiǎo|small|adjectives|1|🐜|我 的 家 很 小 。|Wǒ de jiā hěn xiǎo.|My home is very small.
多|duō|many; much|adjectives|1|📈|这里 人 很 多 。|Zhèlǐ rén hěn duō.|There are many people here.
少|shǎo|few; little|adjectives|1|📉|今天 人 很 少 。|Jīntiān rén hěn shǎo.|There are few people today.
钱|qián|money|business|1|💰|我 没有 钱 。|Wǒ méiyǒu qián.|I have no money.
多少|duōshao|how much; how many|numbers|1|🧮|这 个 多少 钱 ？|Zhè ge duōshao qián?|How much is this?
买|mǎi|to buy|business|1|🛒|我 想 买 这 个 。|Wǒ xiǎng mǎi zhè ge.|I want to buy this.
块|kuài|yuan (spoken); piece|business|1|💴|这 个 五 块 钱 。|Zhè ge wǔ kuài qián.|This costs five yuan.
哪儿|nǎr|where|everyday|1|🗺️|你 家 在 哪儿 ？|Nǐ jiā zài nǎr?|Where is your home?
在|zài|to be at; in; at|verbs|1|📍|我 在 家 。|Wǒ zài jiā.|I am at home.
谁|shéi|who|everyday|1|🕵️|他 是 谁 ？|Tā shì shéi?|Who is he?
工作|gōngzuò|work; job; to work|work|1|💼|你 做 什么 工作 ？|Nǐ zuò shénme gōngzuò?|What work do you do?
做|zuò|to do; to make|verbs|1|🛠️|你 在 做 什么 ？|Nǐ zài zuò shénme?|What are you doing?
忙|máng|busy|adjectives|1|🏃|我 今天 很 忙 。|Wǒ jīntiān hěn máng.|I am very busy today.
累|lèi|tired|adjectives|1|😩|我 很 累 。|Wǒ hěn lèi.|I am very tired.
高兴|gāoxìng|happy; glad|adjectives|1|😊|认识 你 很 高兴 。|Rènshi nǐ hěn gāoxìng.|Nice to meet you.
认识|rènshi|to know (someone); to recognize|verbs|1|🤝|我 不 认识 他 。|Wǒ bú rènshi tā.|I don't know him.
也|yě|also; too|everyday|1|➕|我 也 是 学生 。|Wǒ yě shì xuésheng.|I am also a student.
都|dōu|all; both|everyday|1|🫂|我们 都 很 好 。|Wǒmen dōu hěn hǎo.|We are all well.
和|hé|and; with|everyday|1|🔀|我 和 你 是 朋友 。|Wǒ hé nǐ shì péngyou.|You and I are friends.
书|shū|book|everyday|1|📖|这 本 书 很 好 。|Zhè běn shū hěn hǎo.|This book is very good.
电话|diànhuà|telephone; phone call|technology|1|☎️|请 给 我 打 电话 。|Qǐng gěi wǒ dǎ diànhuà.|Please give me a call.
手机|shǒujī|mobile phone|technology|1|📱|我 的 手机 在 哪儿 ？|Wǒ de shǒujī zài nǎr?|Where is my phone?
电脑|diànnǎo|computer|technology|1|💻|我 用 电脑 工作 。|Wǒ yòng diànnǎo gōngzuò.|I work with a computer.
天气|tiānqì|weather|everyday|1|🌤️|今天 天气 怎么样 ？|Jīntiān tiānqì zěnmeyàng?|How is the weather today?
冷|lěng|cold|adjectives|1|🥶|今天 很 冷 。|Jīntiān hěn lěng.|It is very cold today.
热|rè|hot|adjectives|1|🥵|这 杯 茶 很 热 。|Zhè bēi chá hěn rè.|This cup of tea is very hot.
怎么样|zěnmeyàng|how is it; how about|everyday|1|🤷|你 的 工作 怎么样 ？|Nǐ de gōngzuò zěnmeyàng?|How is your job?
饭店|fàndiàn|restaurant; hotel|places|1|🏨|这 个 饭店 很 好 。|Zhè ge fàndiàn hěn hǎo.|This restaurant is very good.
菜|cài|dish; vegetable|food|1|🥬|这 个 菜 很 好吃 。|Zhè ge cài hěn hǎochī.|This dish is delicious.
好吃|hǎochī|delicious|food|1|😋|中国 菜 很 好吃 。|Zhōngguó cài hěn hǎochī.|Chinese food is delicious.
咖啡|kāfēi|coffee|food|1|☕|我 每天 喝 咖啡 。|Wǒ měitiān hē kāfēi.|I drink coffee every day.
儿子|érzi|son|family|1|👦|我 儿子 六 岁 。|Wǒ érzi liù suì.|My son is six years old.
女儿|nǚ'ér|daughter|family|1|👧|我 女儿 很 可爱 。|Wǒ nǚ'ér hěn kě'ài.|My daughter is very cute.
岁|suì|years old|numbers|1|🎂|你 几 岁 ？|Nǐ jǐ suì?|How old are you?
医生|yīshēng|doctor|work|1|🧑‍⚕️|我 想 看 医生 。|Wǒ xiǎng kàn yīshēng.|I want to see a doctor.
医院|yīyuàn|hospital|places|1|🏥|医院 在 哪儿 ？|Yīyuàn zài nǎr?|Where is the hospital?
学校|xuéxiào|school|places|1|🏫|我 的 学校 很 大 。|Wǒ de xuéxiào hěn dà.|My school is very big.
商店|shāngdiàn|shop; store|places|1|🏪|我 去 商店 买 东西 。|Wǒ qù shāngdiàn mǎi dōngxi.|I go to the shop to buy things.
东西|dōngxi|thing; stuff|everyday|1|📦|这 是 什么 东西 ？|Zhè shì shénme dōngxi?|What is this thing?
能|néng|can; to be able to|verbs|1|✅|你 能 帮 我 吗 ？|Nǐ néng bāng wǒ ma?|Can you help me?
坐|zuò|to sit; to take (transport)|verbs|1|🪑|我 坐 飞机 去 上海 。|Wǒ zuò fēijī qù Shànghǎi.|I am flying to Shanghai.
飞机|fēijī|airplane|travel|1|✈️|飞机 几 点 到 ？|Fēijī jǐ diǎn dào?|What time does the plane arrive?
出租车|chūzūchē|taxi|travel|1|🚕|我们 坐 出租车 吧 。|Wǒmen zuò chūzūchē ba.|Let's take a taxi.
火车站|huǒchēzhàn|train station|travel|1|🚉|火车站 在 哪儿 ？|Huǒchēzhàn zài nǎr?|Where is the train station?
北京|Běijīng|Beijing|places|1|🏯|我 住 在 北京 。|Wǒ zhù zài Běijīng.|I live in Beijing.
住|zhù|to live; to stay|verbs|1|🛏️|你 住 在 哪儿 ？|Nǐ zhù zài nǎr?|Where do you live?
睡觉|shuìjiào|to sleep|verbs|1|😴|我 十 点 睡觉 。|Wǒ shí diǎn shuìjiào.|I go to sleep at ten.
上午|shàngwǔ|morning (a.m.)|time|1|🌄|我 上午 工作 。|Wǒ shàngwǔ gōngzuò.|I work in the morning.
下午|xiàwǔ|afternoon|time|1|🌇|下午 我 有 一 个 会 。|Xiàwǔ wǒ yǒu yí ge huì.|I have a meeting in the afternoon.
时候|shíhou|time; moment (when)|time|1|⌛|你 什么 时候 来 ？|Nǐ shénme shíhou lái?|When are you coming?
分钟|fēnzhōng|minute|time|1|⏱️|请 等 五 分钟 。|Qǐng děng wǔ fēnzhōng.|Please wait five minutes.
漂亮|piàoliang|pretty; beautiful|adjectives|1|🌸|这 个 城市 很 漂亮 。|Zhè ge chéngshì hěn piàoliang.|This city is very beautiful.
太|tài|too; extremely|adjectives|1|‼️|太 贵 了 ！|Tài guì le!|Too expensive!
贵|guì|expensive|business|2|💎|这 个 手机 太 贵 了 。|Zhè ge shǒujī tài guì le.|This phone is too expensive.
便宜|piányi|cheap|business|2|🏷️|能 便宜 一点儿 吗 ？|Néng piányi yìdiǎnr ma?|Can it be a little cheaper?
红色|hóngsè|red|colors|2|🟥|我 喜欢 红色 。|Wǒ xǐhuan hóngsè.|I like red.
白色|báisè|white|colors|2|⬜|他 有 一 个 白色 的 手机 。|Tā yǒu yí ge báisè de shǒujī.|He has a white phone.
黑色|hēisè|black|colors|2|⬛|我 想 买 黑色 的 。|Wǒ xiǎng mǎi hēisè de.|I want to buy the black one.
蓝色|lánsè|blue|colors|3|🟦|天 是 蓝色 的 。|Tiān shì lánsè de.|The sky is blue.
绿色|lǜsè|green|colors|3|🟩|我 喜欢 喝 绿色 的 茶 。|Wǒ xǐhuan hē lǜsè de chá.|I like drinking green tea.
黄色|huángsè|yellow|colors|3|🟨|那 个 黄色 的 是 我 的 。|Nà ge huángsè de shì wǒ de.|That yellow one is mine.
颜色|yánsè|color|colors|2|🎨|你 喜欢 什么 颜色 ？|Nǐ xǐhuan shénme yánsè?|What color do you like?
百|bǎi|hundred|numbers|2|💯|这 个 三 百 块 。|Zhè ge sān bǎi kuài.|This costs three hundred yuan.
千|qiān|thousand|numbers|2|🔢|工厂 有 两 千 个 人 。|Gōngchǎng yǒu liǎng qiān ge rén.|The factory has two thousand people.
万|wàn|ten thousand|numbers|3|🏦|我们 每 月 做 一 万 个 。|Wǒmen měi yuè zuò yí wàn ge.|We make ten thousand per month.
两|liǎng|two (before measure words)|numbers|2|✌️|我 要 两 杯 咖啡 。|Wǒ yào liǎng bēi kāfēi.|I want two cups of coffee.
零|líng|zero|numbers|2|0️⃣|今天 零 度 。|Jīntiān líng dù.|It is zero degrees today.
要|yào|to want; to need; will|verbs|2|🫴|我 要 一 杯 茶 。|Wǒ yào yì bēi chá.|I want a cup of tea.
可以|kěyǐ|can; may|verbs|2|🆗|我 可以 进来 吗 ？|Wǒ kěyǐ jìnlái ma?|May I come in?
知道|zhīdào|to know (a fact)|verbs|2|💡|我 不 知道 。|Wǒ bù zhīdào.|I don't know.
觉得|juéde|to think; to feel|verbs|2|🧠|我 觉得 很 好 。|Wǒ juéde hěn hǎo.|I think it's very good.
问题|wèntí|question; problem|work|2|⁉️|没 问题 ！|Méi wèntí!|No problem!
问|wèn|to ask|verbs|2|🙋‍♂️|我 可以 问 一 个 问题 吗 ？|Wǒ kěyǐ wèn yí ge wèntí ma?|May I ask a question?
帮助|bāngzhù|help; to help|verbs|2|🆘|谢谢 你 的 帮助 。|Xièxie nǐ de bāngzhù.|Thank you for your help.
等|děng|to wait|verbs|2|⏳|请 等 一下 。|Qǐng děng yíxià.|Please wait a moment.
公司|gōngsī|company|business|2|🏢|我 在 一 家 大 公司 工作 。|Wǒ zài yì jiā dà gōngsī gōngzuò.|I work at a big company.
上班|shàngbān|to go to work|work|2|🕘|我 每天 八 点 上班 。|Wǒ měitiān bā diǎn shàngbān.|I go to work at eight every day.
开始|kāishǐ|to start; to begin|verbs|2|▶️|我们 开始 吧 。|Wǒmen kāishǐ ba.|Let's begin.
完|wán|to finish|verbs|2|🏁|我 做 完 了 。|Wǒ zuò wán le.|I have finished.
时间|shíjiān|time|time|2|🕰️|我 没有 时间 。|Wǒ méiyǒu shíjiān.|I don't have time.
每天|měitiān|every day|time|2|🔁|我 每天 学习 中文 。|Wǒ měitiān xuéxí Zhōngwén.|I study Chinese every day.
已经|yǐjīng|already|time|2|☑️|我 已经 吃 了 。|Wǒ yǐjīng chī le.|I have already eaten.
快|kuài|fast; quick|adjectives|2|⚡|请 说 快 一点儿 。|Qǐng shuō kuài yìdiǎnr.|Please speak a little faster.
慢|màn|slow|adjectives|2|🐢|请 说 慢 一点儿 。|Qǐng shuō màn yìdiǎnr.|Please speak a little slower.
新|xīn|new|adjectives|2|🆕|这 是 我 的 新 手机 。|Zhè shì wǒ de xīn shǒujī.|This is my new phone.
远|yuǎn|far|adjectives|2|🔭|机场 很 远 。|Jīchǎng hěn yuǎn.|The airport is far.
近|jìn|near; close|adjectives|2|📌|我 家 离 公司 很 近 。|Wǒ jiā lí gōngsī hěn jìn.|My home is close to the company.
机场|jīchǎng|airport|travel|2|🛫|我 要 去 机场 。|Wǒ yào qù jīchǎng.|I need to go to the airport.
宾馆|bīnguǎn|hotel|travel|2|🏩|这 个 宾馆 不 贵 。|Zhè ge bīnguǎn bú guì.|This hotel is not expensive.
票|piào|ticket|travel|2|🎫|我 要 买 一 张 票 。|Wǒ yào mǎi yì zhāng piào.|I want to buy a ticket.
旅游|lǚyóu|to travel; tourism|travel|2|🧳|我 喜欢 旅游 。|Wǒ xǐhuan lǚyóu.|I like traveling.
护照|hùzhào|passport|travel|3|🛂|请 给 我 看 你 的 护照 。|Qǐng gěi wǒ kàn nǐ de hùzhào.|Please show me your passport.
地铁|dìtiě|subway; metro|travel|3|🚇|我 坐 地铁 上班 。|Wǒ zuò dìtiě shàngbān.|I take the subway to work.
左边|zuǒbian|left side|travel|2|⬅️|商店 在 左边 。|Shāngdiàn zài zuǒbian.|The shop is on the left.
右边|yòubian|right side|travel|2|➡️|宾馆 在 右边 。|Bīnguǎn zài yòubian.|The hotel is on the right.
鸡蛋|jīdàn|egg|food|2|🥚|我 吃 了 两 个 鸡蛋 。|Wǒ chī le liǎng ge jīdàn.|I ate two eggs.
牛奶|niúnǎi|milk|food|2|🥛|我 女儿 爱 喝 牛奶 。|Wǒ nǚ'ér ài hē niúnǎi.|My daughter loves drinking milk.
面条|miàntiáo|noodles|food|2|🍜|我 想 吃 面条 。|Wǒ xiǎng chī miàntiáo.|I want to eat noodles.
鱼|yú|fish|food|2|🐟|这 个 鱼 很 好吃 。|Zhè ge yú hěn hǎochī.|This fish is delicious.
牛肉|niúròu|beef|food|2|🥩|我 不 吃 牛肉 。|Wǒ bù chī niúròu.|I don't eat beef.
水果|shuǐguǒ|fruit|food|2|🍎|我 每天 吃 水果 。|Wǒ měitiān chī shuǐguǒ.|I eat fruit every day.
啤酒|píjiǔ|beer|food|3|🍺|我们 喝 啤酒 吧 。|Wǒmen hē píjiǔ ba.|Let's drink beer.
饿|è|hungry|food|3|🤤|我 很 饿 。|Wǒ hěn è.|I am very hungry.
服务员|fúwùyuán|waiter; attendant|food|2|🧑‍🍳|服务员 ， 买单 ！|Fúwùyuán, mǎidān!|Waiter, the bill please!
菜单|càidān|menu|food|3|📋|请 给 我 菜单 。|Qǐng gěi wǒ càidān.|Please give me the menu.
哥哥|gēge|older brother|family|2|👱‍♂️|我 哥哥 在 北京 工作 。|Wǒ gēge zài Běijīng gōngzuò.|My older brother works in Beijing.
姐姐|jiějie|older sister|family|2|👱‍♀️|我 姐姐 是 老师 。|Wǒ jiějie shì lǎoshī.|My older sister is a teacher.
弟弟|dìdi|younger brother|family|2|🧒|我 弟弟 十 岁 。|Wǒ dìdi shí suì.|My younger brother is ten.
妹妹|mèimei|younger sister|family|2|👧|我 妹妹 很 可爱 。|Wǒ mèimei hěn kě'ài.|My younger sister is very cute.
孩子|háizi|child|family|2|🧒|你 有 孩子 吗 ？|Nǐ yǒu háizi ma?|Do you have children?
妻子|qīzi|wife|family|2|👰|我 妻子 是 医生 。|Wǒ qīzi shì yīshēng.|My wife is a doctor.
丈夫|zhàngfu|husband|family|2|🤵|她 丈夫 很 忙 。|Tā zhàngfu hěn máng.|Her husband is very busy.
同事|tóngshì|colleague|work|3|🧑‍💼|他 是 我 的 同事 。|Tā shì wǒ de tóngshì.|He is my colleague.
经理|jīnglǐ|manager|work|3|👔|经理 在 开会 。|Jīnglǐ zài kāihuì.|The manager is in a meeting.
开会|kāihuì|to have a meeting|work|3|🗣️|我们 下午 开会 。|Wǒmen xiàwǔ kāihuì.|We have a meeting this afternoon.
办公室|bàngōngshì|office|work|3|🏢|我 的 办公室 在 三 楼 。|Wǒ de bàngōngshì zài sān lóu.|My office is on the third floor.
会议|huìyì|meeting; conference|work|3|📊|明天 有 一 个 会议 。|Míngtiān yǒu yí ge huìyì.|There is a meeting tomorrow.
准备|zhǔnbèi|to prepare|work|2|🧰|我 准备 好 了 。|Wǒ zhǔnbèi hǎo le.|I am ready.
休息|xiūxi|to rest|work|2|🛋️|我们 休息 一下 吧 。|Wǒmen xiūxi yíxià ba.|Let's take a break.
下班|xiàbān|to get off work|work|2|🌆|你 几 点 下班 ？|Nǐ jǐ diǎn xiàbān?|What time do you get off work?
上网|shàngwǎng|to go online|technology|3|🌐|我 喜欢 上网 。|Wǒ xǐhuan shàngwǎng.|I like going online.
电子邮件|diànzǐ yóujiàn|email|technology|3|📧|我 给 你 发 电子邮件 。|Wǒ gěi nǐ fā diànzǐ yóujiàn.|I will send you an email.
网站|wǎngzhàn|website|technology|4|🕸️|这 个 网站 很 有用 。|Zhè ge wǎngzhàn hěn yǒuyòng.|This website is very useful.
密码|mìmǎ|password|technology|4|🔑|我 忘 了 密码 。|Wǒ wàng le mìmǎ.|I forgot the password.
软件|ruǎnjiàn|software|technology|5|💾|这 个 软件 很 好用 。|Zhè ge ruǎnjiàn hěn hǎoyòng.|This software is easy to use.
数据|shùjù|data|technology|5|🗄️|请 给 我 看 数据 。|Qǐng gěi wǒ kàn shùjù.|Please show me the data.
手机号|shǒujī hào|mobile number|technology|3|🔢|你 的 手机号 是 多少 ？|Nǐ de shǒujī hào shì duōshao?|What is your mobile number?
微信|Wēixìn|WeChat|technology|3|💬|你 有 微信 吗 ？|Nǐ yǒu Wēixìn ma?|Do you have WeChat?
工厂|gōngchǎng|factory|business|4|🏭|我们 的 工厂 在 上海 。|Wǒmen de gōngchǎng zài Shànghǎi.|Our factory is in Shanghai.
生产|shēngchǎn|to produce; production|business|4|⚙️|我们 生产 电池 。|Wǒmen shēngchǎn diànchí.|We produce batteries.
产品|chǎnpǐn|product|business|4|📦|这 是 我们 的 新 产品 。|Zhè shì wǒmen de xīn chǎnpǐn.|This is our new product.
质量|zhìliàng|quality|business|4|🏅|产品 的 质量 很 好 。|Chǎnpǐn de zhìliàng hěn hǎo.|The product quality is very good.
客户|kèhù|customer; client|business|4|🧑‍🤝‍🧑|客户 明天 来 工厂 。|Kèhù míngtiān lái gōngchǎng.|The customer is coming to the factory tomorrow.
价格|jiàgé|price|business|4|💲|价格 是 多少 ？|Jiàgé shì duōshao?|What is the price?
订单|dìngdān|order (purchase)|business|5|🧾|我们 有 一 个 新 订单 。|Wǒmen yǒu yí ge xīn dìngdān.|We have a new order.
合同|hétong|contract|business|4|📝|请 看 一下 合同 。|Qǐng kàn yíxià hétong.|Please take a look at the contract.
供应商|gōngyìngshāng|supplier|business|5|🚚|他 是 我们 的 供应商 。|Tā shì wǒmen de gōngyìngshāng.|He is our supplier.
材料|cáiliào|material|business|4|🧱|材料 什么 时候 到 ？|Cáiliào shénme shíhou dào?|When will the materials arrive?
机器|jīqì|machine|business|4|🤖|这 个 机器 是 新 的 。|Zhè ge jīqì shì xīn de.|This machine is new.
工人|gōngrén|worker|business|4|👷|工厂 有 五 百 个 工人 。|Gōngchǎng yǒu wǔ bǎi ge gōngrén.|The factory has five hundred workers.
检查|jiǎnchá|to inspect; to check|business|3|🔍|请 检查 一下 质量 。|Qǐng jiǎnchá yíxià zhìliàng.|Please check the quality.
交货|jiāohuò|to deliver goods|business|5|📬|你们 什么 时候 交货 ？|Nǐmen shénme shíhou jiāohuò?|When will you deliver?
样品|yàngpǐn|sample|business|5|🧪|请 给 我们 一 个 样品 。|Qǐng gěi wǒmen yí ge yàngpǐn.|Please give us a sample.
库存|kùcún|inventory; stock|business|5|🗃️|我们 没有 库存 了 。|Wǒmen méiyǒu kùcún le.|We are out of stock.
成本|chéngběn|cost|business|5|🧮|成本 太 高 了 。|Chéngběn tài gāo le.|The cost is too high.
计划|jìhuà|plan; to plan|business|4|🗒️|这 是 我们 的 生产 计划 。|Zhè shì wǒmen de shēngchǎn jìhuà.|This is our production plan.
安全|ānquán|safe; safety|business|4|🦺|安全 很 重要 。|Ānquán hěn zhòngyào.|Safety is very important.
重要|zhòngyào|important|adjectives|3|⭐|这 个 会议 很 重要 。|Zhè ge huìyì hěn zhòngyào.|This meeting is very important.
电池|diànchí|battery|business|4|🔋|我 的 手机 没有 电池 了 。|Wǒ de shǒujī méiyǒu diànchí le.|My phone is out of battery.
合作|hézuò|to cooperate; cooperation|business|4|🤝|我们 合作 吧 。|Wǒmen hézuò ba.|Let's work together.
因为|yīnwèi|because|everyday|2|🧩|因为 我 很 忙 ， 我 不 能 去 。|Yīnwèi wǒ hěn máng, wǒ bù néng qù.|Because I am busy, I can't go.
所以|suǒyǐ|so; therefore|everyday|2|➡️|我 很 累 ， 所以 想 睡觉 。|Wǒ hěn lèi, suǒyǐ xiǎng shuìjiào.|I am tired, so I want to sleep.
但是|dànshì|but; however|everyday|2|↩️|我 想 去 ， 但是 没有 时间 。|Wǒ xiǎng qù, dànshì méiyǒu shíjiān.|I want to go, but I don't have time.
可能|kěnéng|maybe; possible|everyday|2|🎲|他 可能 不 来 了 。|Tā kěnéng bù lái le.|He may not come.
为什么|wèi shénme|why|everyday|2|🧐|你 为什么 学 中文 ？|Nǐ wèi shénme xué Zhōngwén?|Why are you learning Chinese?
怎么|zěnme|how|everyday|1|🛤️|这 个 怎么 说 ？|Zhè ge zěnme shuō?|How do you say this?
一起|yìqǐ|together|everyday|2|👫|我们 一起 吃饭 吧 。|Wǒmen yìqǐ chīfàn ba.|Let's eat together.
懂|dǒng|to understand|verbs|2|🤓|我 不 懂 。|Wǒ bù dǒng.|I don't understand.
告诉|gàosu|to tell|verbs|2|📣|请 告诉 我 你 的 名字 。|Qǐng gàosu wǒ nǐ de míngzi.|Please tell me your name.
给|gěi|to give; for|verbs|2|🎁|请 给 我 一 杯 水 。|Qǐng gěi wǒ yì bēi shuǐ.|Please give me a glass of water.
找|zhǎo|to look for|verbs|2|🔎|我 在 找 我 的 手机 。|Wǒ zài zhǎo wǒ de shǒujī.|I am looking for my phone.
用|yòng|to use|verbs|3|🔧|我 可以 用 你 的 电脑 吗 ？|Wǒ kěyǐ yòng nǐ de diànnǎo ma?|May I use your computer?
走|zǒu|to walk; to leave|verbs|2|🚶|我们 走 吧 。|Wǒmen zǒu ba.|Let's go.
到|dào|to arrive; to reach|verbs|2|🎯|我 到 了 。|Wǒ dào le.|I have arrived.
回|huí|to return|verbs|1|🔙|我 想 回 家 。|Wǒ xiǎng huí jiā.|I want to go home.
开|kāi|to open; to drive|verbs|1|🚪|请 开 门 。|Qǐng kāi mén.|Please open the door.
写|xiě|to write|verbs|1|✍️|请 写 你 的 名字 。|Qǐng xiě nǐ de míngzi.|Please write your name.
读|dú|to read (aloud)|verbs|1|📰|请 读 这 个 句子 。|Qǐng dú zhè ge jùzi.|Please read this sentence.
身体|shēntǐ|body; health|everyday|2|🧘|你 身体 好 吗 ？|Nǐ shēntǐ hǎo ma?|How is your health?
生病|shēngbìng|to get sick|everyday|2|🤒|我 生病 了 。|Wǒ shēngbìng le.|I am sick.
运动|yùndòng|sports; to exercise|everyday|2|🏋️|我 每天 运动 。|Wǒ měitiān yùndòng.|I exercise every day.
高|gāo|tall; high|adjectives|2|🦒|他 很 高 。|Tā hěn gāo.|He is very tall.
长|cháng|long|adjectives|2|📏|这 个 会议 太 长 了 。|Zhè ge huìyì tài cháng le.|This meeting is too long.
难|nán|difficult|adjectives|3|🧗|中文 不 难 。|Zhōngwén bù nán.|Chinese is not difficult.
容易|róngyì|easy|adjectives|3|🍰|这 个 问题 很 容易 。|Zhè ge wèntí hěn róngyì.|This question is very easy.
有意思|yǒu yìsi|interesting; fun|adjectives|2|🎉|学 中文 很 有意思 。|Xué Zhōngwén hěn yǒu yìsi.|Learning Chinese is fun.
"""

FIELDS = ["hanzi", "pinyin", "english", "category", "hsk", "emoji",
          "ex_seg", "ex_pinyin", "ex_english"]

CATEGORIES = {
    "everyday":   ("Everyday Expressions", "💬"),
    "people":     ("People & Pronouns", "🧑"),
    "verbs":      ("Essential Verbs", "🏃"),
    "adjectives": ("Describing Things", "✨"),
    "numbers":    ("Numbers", "🔢"),
    "colors":     ("Colors", "🎨"),
    "food":       ("Food & Drink", "🍜"),
    "family":     ("Family", "👨‍👩‍👧"),
    "work":       ("Work & Study", "💼"),
    "travel":     ("Travel", "✈️"),
    "technology": ("Technology", "💻"),
    "business":   ("Business & Manufacturing", "🏭"),
    "time":       ("Time", "⏰"),
    "places":     ("Places", "📍"),
}


def load_words():
    words = []
    for line in RAW.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        parts = line.split("|")
        if len(parts) != len(FIELDS):
            raise ValueError("Bad word line: " + line)
        w = dict(zip(FIELDS, parts))
        w["hsk"] = int(w["hsk"])
        w["example"] = w["ex_seg"].replace(" ", "")
        words.append(w)
    seen = set()
    for i, w in enumerate(words):
        if w["hanzi"] in seen:
            raise ValueError("Duplicate word: " + w["hanzi"])
        seen.add(w["hanzi"])
        w["id"] = i + 1
        w["order"] = i + 1
    return words
