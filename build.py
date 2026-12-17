#!/usr/bin/env python3
"""Генерирует сайт Botumi на трёх языках: site/index.html (ka, основной), site/ru/, site/en/."""
import html, os, json

DEMO = "/demo/"
TG = "zemskovandrei"   # ник Telegram без @
WA = "995557606495"   # номер WhatsApp цифрами; пусто = без ссылки на WhatsApp
WA_USER = "zemskovandrei205"   # имя пользователя WhatsApp, показывается без @
SITE = "https://botumi.arrive.com.ge/"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")

T = {
"ru": dict(
 path="ru/index.html", lang="ru", name="RU",
 title="Botumi — чат-боты для бизнеса в Батуми",
 desc="Чат-боты для WhatsApp, Telegram, Instagram и сайта в Батуми. Отвечают клиентам 24/7 на русском, английском и грузинском, принимают записи и заявки.",
 nav=["Для кого","Как работаем","Цены","Вопросы","Обсудить бота"],
 label="Батуми · Аджария · вся Грузия",
 h1="Чат-боты для бизнеса в Батуми, которые отвечают клиентам и приносят заявки 24/7",
 lede="Бот для WhatsApp, Telegram, Instagram и сайта. Отвечает на русском, английском и грузинском, записывает, считает стоимость и передаёт готовую заявку вам. Без новых сотрудников.",
 demo="Попробовать демо-бота", wa_btn="Написать в WhatsApp", tg_btn="Написать в Telegram",
 strip=[("24/7","Отвечает ночью, в выходные и пока вы заняты"),("3 языка","Грузинский, русский и английский"),("От 3 дней","От первого созвона до работающего бота"),("Заявки вам","В Telegram, WhatsApp или вашу CRM")],
 niches_h="Боты для бизнеса Батуми",
 niches_p="Каждый бот собирается под конкретную задачу: ваши услуги, цены, вопросы клиентов и правила.",
 niches=[("Салоны красоты","Онлайн-запись к мастеру на свободное время, прайс, напоминания о визите."),
  ("Клиники и стоматологии","Ответы о ценах и лечении, запись на консультацию, общение с туристами на их языке."),
  ("Туризм и трансферы","Каталог туров, даты и цены, бронь мест и трансфера из аэропорта."),
  ("Апартаменты и отели","Свободные даты, цены, правила заселения и бронь прямо в чате."),
  ("Недвижимость","Подбор квартир по бюджету и району, горячие заявки агенту."),
  ("Рестораны и доставка","Меню, бронь столика и приём заказа в мессенджере."),
  ("Ремонт и стройка","Примерная смета по площади и виду работ, заявка на замер."),
  ("Магазины","Каталог, наличие, оформление заказа и статус доставки.")],
 how_h="Как мы работаем",
 steps=[("Созвон на 15 минут","Разбираем, какие вопросы задают клиенты и где теряются заявки."),
  ("Собираем бота","Загружаем ваши услуги, цены и ответы, настраиваем сценарии."),
  ("Тест и запуск","Вы проверяете бота сами, мы правим, и он выходит к клиентам."),
  ("Поддержка","Меняем цены и услуги по вашей просьбе, следим, чтобы всё работало.")],
 prices_h="Цены", prices_p="Фиксированная стоимость запуска и поддержка по подписке.",
 badge="Популярный",
 packs=[("Старт","450 ₾","Запуск за 3 дня",["Меню с кнопками","Ответы на частые вопросы","Сбор заявок: имя, телефон, запрос","Заявки вам в Telegram или WhatsApp","1 мессенджер"]),
  ("Бизнес","900 ₾","Запуск за 5–7 дней",["Всё из пакета «Старт»","Запись, бронь или расчёт стоимости","Напоминания клиентам","Связь с Google Таблицей или CRM","До 2 мессенджеров"]),
  ("AI-ассистент","1 800 ₾","Запуск за 7–10 дней",["Всё из пакета «Бизнес»","Понимает обычные сообщения, не только кнопки","Грузинский, русский, английский","Обучен на ваших документах и прайсе","Сложные вопросы передаёт человеку"])],
 support=("Поддержка: 100 ₾ в месяц.","Сервер, правки цен и услуг, мелкие доработки."),
 ainote="Для AI-ассистента оплата AI-сервиса отдельно, по факту.",
 faq_h="Частые вопросы",
 faq=[("Нужен ли мне сайт, чтобы был бот?","Нет. Бот работает прямо в WhatsApp, Telegram или Instagram, где вам уже пишут клиенты. На сайт его можно добавить отдельно."),
  ("Что если бот не знает ответа?","Он вежливо передаёт вопрос вам или администратору вместе с контактом клиента. Ни одно обращение не теряется."),
  ("Можно ли менять цены и услуги?","Да. В рамках поддержки обновляем всё по вашему сообщению, обычно в течение дня."),
  ("Как быстро бот начнёт работать?","Простой бот запускается за 3 дня, бот с записью или AI-ассистент за 5–10 дней после созвона."),
  ("Как оплачивать?","50% до начала работы и 50% после запуска. Поддержка оплачивается раз в месяц.")],
 contact_h="Обсудим бота для вашего бизнеса",
 contact_p="Напишите, чем вы занимаетесь, и я пришлю пример бота под вашу нишу. Первым трём клиентам скидка 40% за отзыв.",
 wa="WhatsApp", tg="Telegram", num="[ВАШ НОМЕР]", nick="[ВАШ НИК]",
 foot=("Botumi · чат-боты для бизнеса в Батуми","Батуми · Тбилиси"),
 chat=dict(biz="Batumi Day Tours", st="бот · отвечает сразу", m=["Есть тур в Мартвили на субботу?","Да! Выезд из Батуми в 9:00, каньон и водопады. Сколько вас будет?","Двое","Забронировал 2 места на субботу. Как вас зовут и ваш номер?"], c1="Новая заявка → менеджеру", c2="Мартвили · суббота · 2 человека", cap="Пример диалога"),
),
"en": dict(
 path="en/index.html", lang="en", name="EN",
 title="Botumi — chatbots for businesses in Batumi",
 desc="Chatbots for WhatsApp, Telegram, Instagram and websites in Batumi. They answer customers 24/7 in Georgian, English and Russian and take bookings and leads.",
 nav=["Who it's for","How we work","Prices","FAQ","Discuss a bot"],
 label="Batumi · Adjara · all of Georgia",
 h1="Chatbots for Batumi businesses that answer customers and bring in leads 24/7",
 lede="A bot for WhatsApp, Telegram, Instagram and your website. It replies in Georgian, English and Russian, takes bookings, quotes prices and sends you a ready lead. No new staff needed.",
 demo="Try the demo bot", wa_btn="Message on WhatsApp", tg_btn="Message on Telegram",
 strip=[("24/7","Replies at night, on weekends and while you're busy"),("3 languages","Georgian, English and Russian"),("From 3 days","From the first call to a working bot"),("Leads to you","In Telegram, WhatsApp or your CRM")],
 niches_h="Bots for Batumi businesses",
 niches_p="Every bot is built for a specific job: your services, prices, customer questions and rules.",
 niches=[("Beauty salons","Online booking with a master at a free time, price list, visit reminders."),
  ("Clinics and dentists","Answers about prices and treatment, consultation booking, tourists served in their language."),
  ("Tours and transfers","Tour catalogue, dates and prices, seat and airport transfer booking."),
  ("Apartments and hotels","Free dates, rates, check-in rules and booking right in the chat."),
  ("Real estate","Apartment matching by budget and area, hot leads sent to the agent."),
  ("Restaurants and delivery","Menu, table booking and orders taken in the messenger."),
  ("Renovation","Rough estimate by area and type of work, request for a site visit."),
  ("Shops","Catalogue, stock, checkout and delivery status.")],
 how_h="How we work",
 steps=[("A 15-minute call","We look at what customers ask and where leads get lost."),
  ("We build the bot","We load your services, prices and answers and set up the flows."),
  ("Test and launch","You try the bot yourself, we fix what's needed, and it goes live."),
  ("Support","We update prices and services on request and keep everything running.")],
 prices_h="Prices", prices_p="A fixed launch price plus a monthly support plan.",
 badge="Popular",
 packs=[("Start","450 ₾","Live in 3 days",["Button menu","Answers to common questions","Lead capture: name, phone, request","Leads sent to Telegram or WhatsApp","1 messenger"]),
  ("Business","900 ₾","Live in 5–7 days",["Everything in Start","Bookings, reservations or price quotes","Customer reminders","Google Sheets or CRM connection","Up to 2 messengers"]),
  ("AI assistant","1 800 ₾","Live in 7–10 days",["Everything in Business","Understands normal messages, not just buttons","Georgian, English, Russian","Trained on your documents and prices","Hands tricky questions to a person"])],
 support=("Support: 100 ₾ a month.","Hosting, price and service updates, small changes."),
 ainote="For the AI assistant, the AI service is billed separately at cost.",
 faq_h="Frequently asked questions",
 faq=[("Do I need a website to have a bot?","No. The bot works right inside WhatsApp, Telegram or Instagram, where customers already message you. It can be added to a website separately."),
  ("What if the bot doesn't know the answer?","It politely passes the question to you or your administrator with the customer's contact. No enquiry gets lost."),
  ("Can I change prices and services?","Yes. Under support we update everything when you message us, usually within a day."),
  ("How soon will the bot be live?","A simple bot launches in 3 days; a booking bot or AI assistant in 5–10 days after the call."),
  ("How do I pay?","50% before work starts and 50% after launch. Support is paid monthly.")],
 contact_h="Let's discuss a bot for your business",
 contact_p="Tell me what your business does and I'll send you an example bot for your field. The first three clients get 40% off in exchange for a review.",
 wa="WhatsApp", tg="Telegram", num="[YOUR NUMBER]", nick="[YOUR USERNAME]",
 foot=("Botumi · chatbots for businesses in Batumi","Batumi · Tbilisi"),
 chat=dict(biz="Batumi Day Tours", st="bot · replies instantly", m=["Do you have a Martvili tour on Saturday?","Yes! We leave Batumi at 9:00 for the canyon and waterfalls. How many of you?","Two","I've booked 2 seats for Saturday. What's your name and number?"], c1="New lead → manager", c2="Martvili · Saturday · 2 people", cap="Sample conversation"),
),
"ka": dict(
 path="index.html", lang="ka", name="KA",
 title="Botumi — ჩატბოტები ბიზნესისთვის ბათუმში",
 desc="ჩატბოტები WhatsApp-ის, Telegram-ის, Instagram-ისა და საიტისთვის ბათუმში. პასუხობენ მომხმარებლებს 24/7 ქართულად, ინგლისურად და რუსულად, იღებენ ჯავშნებსა და განაცხადებს.",
 nav=["ვისთვის","როგორ ვმუშაობთ","ფასები","კითხვები","ბოტის განხილვა"],
 label="ბათუმი · აჭარა · მთელი საქართველო",
 h1="ჩატბოტები ბათუმის ბიზნესისთვის, რომლებიც პასუხობენ მომხმარებლებს და მოაქვთ განაცხადები 24/7",
 lede="ბოტი WhatsApp-ის, Telegram-ის, Instagram-ისა და საიტისთვის. პასუხობს ქართულად, ინგლისურად და რუსულად, აკეთებს ჩაწერას, ითვლის ფასს და მზა განაცხადს გიგზავნით. ახალი თანამშრომლების გარეშე.",
 demo="სცადეთ დემო-ბოტი", wa_btn="მოგვწერეთ WhatsApp-ში", tg_btn="მოგვწერეთ Telegram-ში",
 strip=[("24/7","პასუხობს ღამით, შაბათ-კვირას და როცა დაკავებული ხართ"),("3 ენა","ქართული, ინგლისური და რუსული"),("3 დღიდან","პირველი ზარიდან მომუშავე ბოტამდე"),("განაცხადები თქვენ","Telegram-ში, WhatsApp-ში ან თქვენს CRM-ში")],
 niches_h="ბოტები ბათუმის ბიზნესისთვის",
 niches_p="ყოველი ბოტი იქმნება კონკრეტული ამოცანისთვის: თქვენი მომსახურება, ფასები, მომხმარებლების კითხვები და წესები.",
 niches=[("სილამაზის სალონები","ონლაინ ჩაწერა ოსტატთან თავისუფალ დროზე, ფასები, შეხსენება ვიზიტამდე."),
  ("კლინიკები და სტომატოლოგია","პასუხები ფასებსა და მკურნალობაზე, ჩაწერა კონსულტაციაზე, ტურისტებთან მათ ენაზე."),
  ("ტურიზმი და ტრანსფერები","ტურების კატალოგი, თარიღები და ფასები, ადგილებისა და აეროპორტიდან ტრანსფერის დაჯავშნა."),
  ("აპარტამენტები და სასტუმროები","თავისუფალი თარიღები, ფასები, შესახლების წესები და ჯავშანი პირდაპირ ჩატში."),
  ("უძრავი ქონება","ბინების შერჩევა ბიუჯეტისა და უბნის მიხედვით, ცხელი განაცხადები აგენტს."),
  ("რესტორნები და მიტანა","მენიუ, მაგიდის დაჯავშნა და შეკვეთის მიღება მესენჯერში."),
  ("რემონტი და მშენებლობა","სავარაუდო ხარჯთაღრიცხვა ფართისა და სამუშაოს მიხედვით, განაცხადი აზომვაზე."),
  ("მაღაზიები","კატალოგი, მარაგი, შეკვეთის გაფორმება და მიწოდების სტატუსი.")],
 how_h="როგორ ვმუშაობთ",
 steps=[("15-წუთიანი ზარი","ვარკვევთ, რას კითხულობენ მომხმარებლები და სად იკარგება განაცხადები."),
  ("ვქმნით ბოტს","ვტვირთავთ თქვენს მომსახურებას, ფასებსა და პასუხებს, ვაწყობთ სცენარებს."),
  ("ტესტი და გაშვება","ბოტს თავად ამოწმებთ, ვასწორებთ და ის იწყებს მუშაობას."),
  ("მხარდაჭერა","ვცვლით ფასებსა და მომსახურებას თქვენი თხოვნით და ვაკონტროლებთ, რომ ყველაფერი მუშაობდეს.")],
 prices_h="ფასები", prices_p="გაშვების ფიქსირებული ღირებულება და ყოველთვიური მხარდაჭერა.",
 badge="პოპულარული",
 packs=[("სტარტი","450 ₾","გაშვება 3 დღეში",["მენიუ ღილაკებით","პასუხები ხშირ კითხვებზე","განაცხადების მიღება: სახელი, ტელეფონი, მოთხოვნა","განაცხადები Telegram-ში ან WhatsApp-ში","1 მესენჯერი"]),
  ("ბიზნესი","900 ₾","გაშვება 5–7 დღეში",["ყველაფერი პაკეტიდან «სტარტი»","ჩაწერა, ჯავშანი ან ფასის გამოთვლა","შეხსენებები მომხმარებლებს","კავშირი Google Sheets-თან ან CRM-თან","2 მესენჯერამდე"]),
  ("AI-ასისტენტი","1 800 ₾","გაშვება 7–10 დღეში",["ყველაფერი პაკეტიდან «ბიზნესი»","ესმის ჩვეულებრივი შეტყობინებები, არა მხოლოდ ღილაკები","ქართული, ინგლისური, რუსული","ნასწავლია თქვენს დოკუმენტებსა და ფასებზე","რთულ კითხვებს ადამიანს გადასცემს"])],
 support=("მხარდაჭერა: 100 ₾ თვეში.","სერვერი, ფასებისა და მომსახურების ცვლილება, მცირე დახვეწა."),
 ainote="AI-ასისტენტისთვის AI-სერვისის საფასური ცალკე იხდება, ფაქტობრივი ხარჯით.",
 faq_h="ხშირი კითხვები",
 faq=[("მჭირდება თუ არა საიტი ბოტისთვის?","არა. ბოტი მუშაობს პირდაპირ WhatsApp-ში, Telegram-ში ან Instagram-ში, სადაც მომხმარებლები უკვე გწერენ. საიტზე მისი დამატება ცალკეც შეიძლება."),
  ("რა მოხდება, თუ ბოტმა პასუხი არ იცის?","ის თავაზიანად გადასცემს კითხვას თქვენ ან ადმინისტრატორს მომხმარებლის კონტაქტთან ერთად. არცერთი მიმართვა არ იკარგება."),
  ("შეიძლება ფასებისა და მომსახურების შეცვლა?","დიახ. მხარდაჭერის ფარგლებში ყველაფერს ვანახლებთ თქვენი შეტყობინებით, როგორც წესი, ერთ დღეში."),
  ("რამდენ ხანში ამუშავდება ბოტი?","მარტივი ბოტი 3 დღეში ეშვება, ჩაწერის ბოტი ან AI-ასისტენტი — ზარიდან 5–10 დღეში."),
  ("როგორ ხდება გადახდა?","50% სამუშაოს დაწყებამდე და 50% გაშვების შემდეგ. მხარდაჭერა თვეში ერთხელ იხდება.")],
 contact_h="განვიხილოთ ბოტი თქვენი ბიზნესისთვის",
 contact_p="მოგვწერეთ, რით საქმიანობთ, და გამოგიგზავნით ბოტის მაგალითს თქვენი სფეროსთვის. პირველ სამ კლიენტს 40%-იანი ფასდაკლება შეფასების სანაცვლოდ.",
 wa="WhatsApp", tg="Telegram", num="[თქვენი ნომერი]", nick="[თქვენი ნიკი]",
 foot=("Botumi · ჩატბოტები ბიზნესისთვის ბათუმში","ბათუმი · თბილისი"),
 chat=dict(biz="Batumi Day Tours", st="ბოტი · პასუხობს მაშინვე", m=["შაბათს მარტვილის ტური გაქვთ?","დიახ! გასვლა ბათუმიდან 9:00-ზე, კანიონი და ჩანჩქერები. რამდენი ხართ?","ორნი","შაბათისთვის 2 ადგილი დავჯავშნე. რა გქვიათ და რა არის თქვენი ნომერი?"], c1="ახალი განაცხადი → მენეჯერს", c2="მარტვილი · შაბათი · 2 ადამიანი", cap="დიალოგის მაგალითი"),
),
}

WORK = {
 "ka": ("ნახეთ, როგორ მუშაობს", [("დემო-ბოტი სალონისთვის","დააჭირეთ ღილაკებს და ჩაეწერეთ ვირტუალურ სალონში — ისე, როგორც ამას თქვენი მომხმარებლები გააკეთებენ.","დემოს გახსნა","demo/"),("საიტი-ვიზიტკა + ბოტი","ერთგვერდიანი საიტი 3 ენაზე: ფასები, რუკა და WhatsApp ღილაკი. მზად იქნება 2–3 დღეში.","მაგალითების ნახვა","examples/")], "ბეჭდავს…"),
 "ru": ("Посмотрите, как это работает", [("Демо-бот для салона","Нажимайте кнопки и запишитесь в виртуальный салон — так же, как это сделают ваши клиенты.","Открыть демо","demo/"),("Сайт-визитка + бот","Одностраничный сайт на 3 языках: цены, карта и кнопка WhatsApp. Готов за 2–3 дня.","Смотреть примеры","examples/")], "печатает…"),
 "en": ("See it in action", [("Salon demo bot","Tap the buttons and book a visit in a virtual salon — just like your customers would.","Open the demo","demo/"),("One-page website + bot","A site in 3 languages with prices, a map and a WhatsApp button. Ready in 2–3 days.","See examples","examples/")], "typing…"),
}
_I = lambda d: f'<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
ICONS = [_I('<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.1 15.9M14.5 14.5 20 20M8.1 8.1 12 12"/>'),
 _I('<path d="M12 5.5c-1.5-1.3-3.5-2-5-1-2 1.3-1.7 4.5-1 7 .6 2.2 1 6.5 2.5 6.5s1.5-4 3.5-4 2 4 3.5 4 1.9-4.3 2.5-6.5c.7-2.5 1-5.7-1-7-1.5-1-3.5-.3-5 1z"/>'),
 _I('<path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/>'),
 _I('<circle cx="7.5" cy="15.5" r="5.5"/><path d="m21 2-9.6 9.6M15.5 7.5l3 3L22 7l-3-3"/>'),
 _I('<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9v12h14V9"/><path d="M10 21v-6h4v6"/>'),
 _I('<path d="M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2M7 2v20M21 15V2a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2h3zm0 0v7"/>'),
 _I('<path d="m15 12-8.4 8.4a2.1 2.1 0 0 1-3-3L12 9"/><path d="M17.6 15 22 10.6M20.9 11.7l-1.3-1.3a2 2 0 0 1-.6-1.4V7.9L16.6 5.5a6 6 0 0 0-4.2-1.7H9l.9.8a6.2 6.2 0 0 1 2.1 4.6V11l2 2h1.2a2 2 0 0 1 1.4.6l1.3 1.3"/>'),
 _I('<path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"/><path d="M3 6h18M16 10a4 4 0 0 1-8 0"/>')]
ROBOT = '<defs> <radialGradient id="bg" cx=".5" cy=".35" r=".75"><stop offset="0" stop-color="#4fc3ff"/><stop offset=".6" stop-color="#1786d8"/><stop offset="1" stop-color="#0b4f8f"/></radialGradient> <radialGradient id="white" cx=".35" cy=".28" r=".85"><stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="#eef3f8"/><stop offset="1" stop-color="#b9c6d4"/></radialGradient> <radialGradient id="visor" cx=".4" cy=".3" r=".9"><stop offset="0" stop-color="#2a4d7a"/><stop offset=".7" stop-color="#0d1f3a"/><stop offset="1" stop-color="#060f1f"/></radialGradient> <radialGradient id="eye" cx=".5" cy=".45" r=".6"><stop offset="0" stop-color="#d9fbff"/><stop offset=".45" stop-color="#5ee7ff"/><stop offset="1" stop-color="#0aa4d6"/></radialGradient> <radialGradient id="gold" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff1a8"/><stop offset=".5" stop-color="#ffc531"/><stop offset="1" stop-color="#d98a00"/></radialGradient> <filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="18" stdDeviation="18" flood-color="#00261f" flood-opacity=".55"/></filter> <filter id="glow"><feGaussianBlur stdDeviation="8"/></filter> </defs> <ellipse class="rshadow" cx="360" cy="650" rx="170" ry="22" fill="#00261f" opacity=".35"/> <g class="rbody" filter="url(#sh)" transform="translate(360 395) scale(.86) translate(-375 -370)"> <path d="M255 520 Q255 470 300 465 H420 Q465 470 465 520 V600 Q465 640 425 640 H295 Q255 640 255 600Z" fill="url(#white)"/> <circle cx="360" cy="550" r="26" fill="url(#eye)" opacity=".9"/> <path d="M255 500 Q215 520 220 590" stroke="url(#white)" stroke-width="38" stroke-linecap="round" fill="none"/> <circle cx="221" cy="596" r="24" fill="url(#gold)"/> <g class="wave"><path d="M462 505 Q575 480 600 330" stroke="url(#white)" stroke-width="38" stroke-linecap="round" fill="none"/> <g transform="translate(58,-58) rotate(12 545 368)"><rect x="520" y="330" width="52" height="62" rx="24" fill="url(#gold)"/><rect x="523" y="306" width="13" height="34" rx="6.5" fill="url(#gold)"/><rect x="539" y="298" width="13" height="40" rx="6.5" fill="url(#gold)"/><rect x="555" y="302" width="13" height="38" rx="6.5" fill="url(#gold)"/></g></g> <rect x="330" y="440" width="60" height="34" rx="12" fill="#9fb0c2"/> <rect x="165" y="270" width="46" height="120" rx="23" fill="url(#gold)"/><rect x="509" y="270" width="46" height="120" rx="23" fill="url(#gold)"/> <path d="M360 165 Q352 130 372 105" stroke="#d7e1ea" stroke-width="10" fill="none" stroke-linecap="round"/> <circle cx="375" cy="98" r="22" fill="url(#gold)"/><circle cx="368" cy="91" r="6" fill="#fff" opacity=".8"/> <rect x="190" y="160" width="340" height="290" rx="120" fill="url(#white)"/> <rect x="232" y="228" width="256" height="150" rx="72" fill="url(#visor)"/> <path d="M262 250 Q330 232 420 240" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity=".28" fill="none"/> <g class="eyes"><ellipse cx="310" cy="305" rx="27" ry="34" fill="url(#eye)"/><ellipse cx="410" cy="305" rx="27" ry="34" fill="url(#eye)"/> <circle cx="318" cy="293" r="9" fill="#fff"/><circle cx="418" cy="293" r="9" fill="#fff"/> <circle cx="303" cy="318" r="4" fill="#fff" opacity=".7"/><circle cx="403" cy="318" r="4" fill="#fff" opacity=".7"/> </g><ellipse cx="270" cy="345" rx="18" ry="10" fill="#ff7aa8" opacity=".55"/><ellipse cx="450" cy="345" rx="18" ry="10" fill="#ff7aa8" opacity=".55"/> <path d="M325 348 Q360 375 395 348" fill="none" stroke="#5ee7ff" stroke-width="10" stroke-linecap="round"/> <ellipse cx="270" cy="195" rx="55" ry="20" fill="#fff" opacity=".7" transform="rotate(-15 270 195)"/> </g>'
ORDER = ["ka", "ru", "en"]
e = html.escape

CSS = """
:root{color-scheme:light;--g:#00463c;--g2:#0b5c4f;--lime:#e6f5c8;--coral:#ff6f59;--ink:#10231f;--mute:#4f6b63;--line:#dbe9e3;--soft:#f4faf7}
*{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:20px}
body{margin:0;font:17px/1.55 Inter,"Noto Sans Georgian",system-ui,sans-serif;color:var(--ink);background:#fff;overflow-x:clip}
h1,h2,.logo,.big,.num{font-family:"Inter Tight","Noto Sans Georgian",Inter,sans-serif}
:lang(ka) h1{font-size:clamp(30px,4.2vw,48px)}
a{color:var(--g)}
.w{max-width:1200px;margin:0 auto;padding-left:24px;padding-right:24px}
.top{background:var(--g);color:#fff}
nav{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px 24px;padding-top:16px;padding-bottom:16px}
.logo{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font-weight:700;font-size:22px}
.links{display:flex;flex-wrap:wrap;align-items:center;gap:6px 20px;font-size:15px}
.links a{color:var(--lime);text-decoration:none}
.links a:hover{text-decoration:underline}
.langs{display:flex;gap:4px;border:1px solid rgba(230,245,200,.4);border-radius:999px;padding:3px}
.langs a{padding:5px 10px;border-radius:999px;font-weight:600;font-size:13px}
.langs a[aria-current]{background:var(--lime);color:var(--g)}
.pill{background:var(--lime);color:var(--g)!important;font-weight:600;border-radius:999px;padding:10px 18px}
.hero{display:flex;flex-wrap:wrap;align-items:center;gap:48px;padding-top:40px;padding-bottom:88px}
.hero .t{flex:1 1 460px;display:flex;flex-direction:column;gap:22px}
.lbl{font-size:15px;font-weight:600;color:var(--lime)}
h1{margin:0;font-size:clamp(34px,4.8vw,56px);line-height:1.06;font-weight:700;letter-spacing:-.02em;text-wrap:balance}
.lede{margin:0;font-size:19px;color:#d4ebe4;max-width:580px}
.btns{display:flex;flex-wrap:wrap;gap:12px}
.b1,.b2{text-decoration:none;font-weight:600;border-radius:12px;padding:13px 22px;min-height:48px;display:inline-flex;align-items:center}
.b1{background:var(--coral);color:#fff;border:2px solid var(--coral);transition:background-color .2s,color .2s,border-color .2s,transform .2s}
.b1:hover{background:var(--lime);border-color:var(--lime);color:var(--g);transform:translateY(-2px)}
.b2{border:2px solid var(--lime);color:var(--lime);padding:13px 22px;transition:background-color .2s,color .2s,transform .2s}
.b2:hover{background:var(--lime);color:var(--g);transform:translateY(-2px)}
@media(prefers-reduced-motion:reduce){.b1,.b2{transition:none}.b1:hover,.b2:hover{transform:none}}
.ph{flex:1 1 340px;display:flex;justify-content:center}
.phone{width:100%;max-width:380px;background:var(--soft);border-radius:28px;box-shadow:0 30px 60px -24px rgba(0,0,0,.55);overflow:hidden;color:var(--ink)}
.ch{background:var(--g2);color:#fff;padding:14px 18px;display:flex;align-items:center;gap:12px}
.av{width:38px;height:38px;border-radius:50%;background:var(--lime);color:var(--g);display:grid;place-items:center;font-weight:700;flex:none}
.ch b{display:block;font-size:16px}.ch span{font-size:13px;color:#cfe8df}
.cm{padding:16px;display:flex;flex-direction:column;gap:8px;font-size:15px;line-height:1.4}
.u,.bo{padding:9px 13px;max-width:85%}
.u{align-self:flex-end;background:var(--coral);color:#fff;border-radius:16px 16px 4px 16px}
.bo{align-self:flex-start;background:#fff;border:1px solid var(--line);border-radius:16px 16px 16px 4px}
.lead{margin-top:6px;background:var(--lime);border-radius:14px;padding:11px 13px;font-size:14px}
.lead b{display:block;color:var(--g)}
.cap{padding:0 16px 14px;font-size:12px;color:var(--mute)}
.strip{background:var(--lime)}
.strip .w{display:flex;flex-wrap:wrap;gap:20px 48px;padding-top:28px;padding-bottom:28px}
.strip div div{flex:1 1 220px}
.big{font-weight:700;font-size:22px;color:var(--g)}
.strip p{margin:0;font-size:15px;color:#2f4a43}
section.s{padding-top:80px;padding-bottom:40px}
h2{margin:0 0 10px;font-size:clamp(28px,3.4vw,40px);line-height:1.1;letter-spacing:-.01em}
.sub{margin:0 0 32px;color:var(--mute);max-width:660px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:18px}
.card{border:1.5px solid var(--line);border-radius:18px;padding:22px}
.card h3{margin:0 0 6px;font-size:19px}
.card p{margin:0;color:var(--mute);font-size:16px}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:28px}
.steps div{border-top:3px solid var(--g);padding-top:16px}
.num{font-weight:700;font-size:32px;color:var(--coral)}
.steps h3{margin:4px 0 6px;font-size:19px}
.steps p{margin:0;color:var(--mute);font-size:16px}
.prices{background:var(--soft);margin-top:48px}
.prices .w{padding-top:80px;padding-bottom:80px}
.pk{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px;align-items:stretch}
.p{background:#fff;border:1.5px solid var(--line);border-radius:22px;padding:28px;display:flex;flex-direction:column;gap:12px}
.p.hot{background:var(--g);color:#fff;border-color:var(--g)}
.ph2{display:flex;justify-content:space-between;align-items:center;gap:8px;font-weight:700;font-size:21px}
.badge{background:var(--coral);color:#fff;border-radius:999px;padding:4px 12px;font-size:13px;font-weight:600}
.pr{font-family:"Inter Tight",sans-serif;font-size:46px;font-weight:700;line-height:1;color:var(--g);white-space:nowrap}
.hot .pr{color:var(--lime)}
.tm{font-size:15px;color:var(--mute)}.hot .tm{color:#cfe8df}
.p ul{list-style:none;margin:0;padding:14px 0 0;border-top:1px solid var(--line);display:flex;flex-direction:column;gap:8px;font-size:16px}
.hot ul{border-color:rgba(255,255,255,.2)}
.p li{padding-left:22px;position:relative}
.p li::before{content:"";position:absolute;left:2px;top:.55em;width:10px;height:6px;border-left:2px solid var(--coral);border-bottom:2px solid var(--coral);transform:rotate(-45deg)}
.note{margin-top:20px;display:flex;flex-wrap:wrap;gap:8px 32px;font-size:16px;color:#2f4a43}
.faq{max-width:900px}
details{border-top:1px solid var(--line);padding:18px 0}
details:last-child{border-bottom:1px solid var(--line)}
summary{font-weight:600;font-size:18px;cursor:pointer;min-height:28px}
details p{margin:10px 0 0;color:var(--mute)}
.contact{background:var(--g);color:#fff;margin-top:48px}
.contact .w{display:flex;flex-wrap:wrap;gap:32px;align-items:center;justify-content:space-between;padding-top:72px;padding-bottom:72px}
.contact .t{flex:1 1 460px}
.contact p{color:#d4ebe4;font-size:18px;max-width:540px;margin:10px 0 0}
.cb{flex:0 1 380px;display:flex;flex-direction:column;gap:12px}
.cb a,.cb div{text-align:center;justify-content:center}
.wau{cursor:text;user-select:all}
footer .w{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px 24px;padding-top:28px;padding-bottom:40px;font-size:14px;color:var(--mute)}
:focus-visible{outline:3px solid var(--coral);outline-offset:2px}

.top{position:relative;overflow:hidden;background:radial-gradient(900px 500px at 85% 20%,rgba(230,245,200,.16),transparent 60%),radial-gradient(700px 500px at 0% 100%,rgba(255,111,89,.18),transparent 60%),var(--g)}
.top::before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(230,245,200,.12) 1px,transparent 1px);background-size:26px 26px;mask-image:linear-gradient(#000,transparent 85%);pointer-events:none}
.top>*{position:relative}
.logo .rb{width:38px;height:38px}
.lbl{display:inline-flex;align-self:flex-start;align-items:center;gap:8px;background:rgba(230,245,200,.12);border:1px solid rgba(230,245,200,.25);border-radius:999px;padding:6px 14px}
.lbl::before{content:"";width:8px;height:8px;border-radius:50%;background:#6ee7a0;box-shadow:0 0 0 4px rgba(110,231,160,.25);animation:pulse 2s infinite}
h1 em{font-style:normal;color:var(--lime);background:linear-gradient(transparent 62%,rgba(255,111,89,.55) 62%)}
.ph{position:relative}
.hero .robot{position:absolute;width:190px;left:max(-60px,calc(50% - 300px));top:-60px;z-index:2;animation:float 4s ease-in-out infinite;filter:drop-shadow(0 18px 20px rgba(0,0,0,.25))}
.robot .wave{transform-box:fill-box;transform-origin:0% 100%;animation:wave 2.4s ease-in-out infinite}
.robot .eyes{transform-box:fill-box;transform-origin:50% 50%;animation:blink 5s infinite}
.phone{position:relative;z-index:1;transform:rotate(1.5deg)}
.av svg{width:34px;height:34px}
.av{background:#fff;overflow:hidden}
.cm>div{opacity:0;animation:pop .45s cubic-bezier(.2,.9,.3,1.3) forwards;animation-delay:var(--d)}
.typing{align-self:flex-start;background:#fff;border:1px solid var(--line);border-radius:16px;padding:10px 14px;display:flex;gap:4px}
.typing i{width:6px;height:6px;border-radius:50%;background:var(--mute);animation:dot 1s infinite}
.typing i:nth-child(2){animation-delay:.15s}.typing i:nth-child(3){animation-delay:.3s}
.cm .typing{animation:pop .3s forwards,gone .2s forwards;animation-delay:var(--d),var(--e)}
.big{font-size:30px}
.card{transition:transform .25s,box-shadow .25s,border-color .25s;background:#fff}
.card:hover{transform:translateY(-4px);border-color:var(--g);box-shadow:0 18px 40px -20px rgba(0,70,60,.35)}
.ic{width:48px;height:48px;border-radius:14px;background:var(--lime);color:var(--g);display:grid;place-items:center;margin-bottom:14px;transition:background .25s,color .25s}
.card:hover .ic{background:var(--coral);color:#fff}
.work{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px}
.wk{position:relative;overflow:hidden;border-radius:24px;padding:30px;min-height:230px;display:flex;flex-direction:column;gap:10px;text-decoration:none;color:var(--ink);background:var(--soft);border:1.5px solid var(--line);transition:transform .25s,box-shadow .25s}
.wk:hover{transform:translateY(-4px);box-shadow:0 24px 50px -24px rgba(0,70,60,.4)}
.wk.dark{background:var(--g);color:#fff;border-color:var(--g)}
.wk h3{margin:0;font-size:24px;font-family:"Inter Tight","Noto Sans Georgian",sans-serif}
.wk p{margin:0;max-width:420px;color:var(--mute)}.wk.dark p{color:#cfe8df}
.wk .go{margin-top:auto;display:inline-flex;align-items:center;gap:8px;font-weight:700;color:var(--coral)}
.wk .go::after{content:"→";transition:transform .2s}.wk:hover .go::after{transform:translateX(5px)}
.wk.dark .go{color:var(--lime)}
.steps div{transition:border-color .3s}
.steps div:hover{border-color:var(--coral)}
.p{transition:transform .25s,box-shadow .25s}
.p:hover{transform:translateY(-4px)}
.p.hot{box-shadow:0 30px 60px -28px rgba(0,70,60,.7);transform:scale(1.03)}
.p.hot:hover{transform:scale(1.03) translateY(-4px)}
.contact{position:relative;overflow:hidden;background:radial-gradient(600px 400px at 100% 0%,rgba(230,245,200,.15),transparent 60%),var(--g)}
.fab{position:fixed;right:18px;bottom:18px;z-index:50;width:58px;height:58px;border-radius:50%;background:#25d366;color:#fff;display:grid;place-items:center;box-shadow:0 10px 25px -6px rgba(0,0,0,.4);transition:transform .2s}
.fab:hover{transform:scale(1.08)}
.fab::before{content:"";position:absolute;inset:0;border-radius:50%;border:2px solid #25d366;animation:ring 2.2s infinite}
.js .rv{opacity:0;transform:translateY(24px);transition:opacity .7s,transform .7s}
.js .rv.in{opacity:1;transform:none}
@keyframes float{50%{transform:translateY(-10px)}}
@keyframes wave{0%,100%{transform:rotate(0)}20%{transform:rotate(-10deg)}40%{transform:rotate(4deg)}60%{transform:rotate(-8deg)}}
@keyframes blink{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.1)}}
@keyframes pop{from{opacity:0;transform:translateY(10px) scale(.96)}to{opacity:1;transform:none}}
@keyframes gone{to{opacity:0;height:0;padding:0;margin:-4px 0;border-width:0}}
@keyframes dot{50%{transform:translateY(-3px);opacity:.4}}
@keyframes pulse{50%{box-shadow:0 0 0 8px rgba(110,231,160,0)}}
@keyframes ring{from{transform:scale(1);opacity:.8}to{transform:scale(1.6);opacity:0}}
@media(max-width:760px){.links>a:not(.pill){display:none}.hero .robot{width:110px;left:-6px;top:-50px}.phone{transform:none}.p.hot,.p.hot:hover{transform:none}}
@media(prefers-reduced-motion:reduce){*,*::before{animation:none!important;transition:none!important}.cm>div{opacity:1}.cm .typing{display:none}.js .rv{opacity:1;transform:none}}
@media(max-width:600px){.hero{padding-bottom:56px}section.s{padding-top:56px}.links{gap:6px 14px}}
"""

def page(k):
    d = T[k]
    depth = d["path"].count("/")
    up = "../" * depth
    href = {o: (up + T[o]["path"].replace("index.html", "")) or "./" for o in ORDER}
    absu = {o: SITE + T[o]["path"].replace("index.html", "") for o in ORDER}
    langs = "".join(f'<a href="{href[o]}" lang="{T[o]["lang"]}" hreflang="{T[o]["lang"]}"' + (' aria-current="page"' if o == k else '') + f'>{T[o]["name"]}</a>' for o in ORDER)
    alt = "".join(f'<link rel="alternate" hreflang="{T[o]["lang"]}" href="{absu[o]}">' for o in ORDER) + f'<link rel="canonical" href="{absu[k]}">'
    c = d["chat"]
    msgs, t = "", 0.6
    for i, m in enumerate(c["m"]):
        if i % 2:
            msgs += f'<div class="typing" style="--d:{t:.1f}s;--e:{t+1.1:.1f}s" aria-hidden="true"><i></i><i></i><i></i></div>'
            t += 1.2
        msgs += f'<div class="{"u" if i % 2 == 0 else "bo"}" style="--d:{t:.1f}s">{e(m)}</div>'
        t += 0.9
    lead_d = f"{t+0.3:.1f}s"
    wh, wl, typing = WORK[k]
    strip = "".join(f'<div><div class="big">{e(a)}</div><p>{e(b)}</p></div>' for a, b in d["strip"])
    niches = "".join(f'<div class="card rv"><div class="ic">{ICONS[i % len(ICONS)]}</div><h3>{e(a)}</h3><p>{e(b)}</p></div>' for i, (a, b) in enumerate(d["niches"]))
    work = "".join(f'<a class="wk rv{" dark" if i == 0 else ""}" href="{up}{u}"><h3>{e(a)}</h3><p>{e(b)}</p><span class="go">{e(g)}</span></a>' for i, (a, b, g, u) in enumerate(wl))
    steps = "".join(f'<div><div class="num">{i+1}</div><h3>{e(a)}</h3><p>{e(b)}</p></div>' for i, (a, b) in enumerate(d["steps"]))
    packs = ""
    for i, (n, pr, tm, items) in enumerate(d["packs"]):
        hot = i == 1
        packs += (f'<div class="p{" hot" if hot else ""}"><div class="ph2"><span>{e(n)}</span>'
                  + (f'<span class="badge">{e(d["badge"])}</span>' if hot else '')
                  + f'</div><div class="pr">{e(pr)}</div><div class="tm">{e(tm)}</div><ul>'
                  + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul></div>")
    faq = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in d["faq"])
    n = d["nav"]
    tgl = f"https://t.me/{TG}"
    WA_SHOW = f"+{WA[:3]} {WA[3:6]} {WA[6:8]} {WA[8:10]} {WA[10:]}" if WA.isdigit() and len(WA) == 12 else "+" + WA
    if WA:
        wal = f"https://wa.me/{WA}"
        hero2 = f'<a class="b2" href="{wal}" target="_blank" rel="noopener">{e(d["wa_btn"])}</a>'
        cbtns = f'<a class="b1" href="{wal}" target="_blank" rel="noopener">WhatsApp: {e(WA_SHOW)}</a><a class="b2" href="{tgl}" target="_blank" rel="noopener">Telegram: @{e(TG)}</a>'
    else:
        hero2 = f'<a class="b2" href="{tgl}" target="_blank" rel="noopener">{e(d["tg_btn"])}</a>'
        cbtns = f'<a class="b1" href="{tgl}" target="_blank" rel="noopener">Telegram: @{e(TG)}</a>'
        if WA_USER:
            cbtns += f'<div class="b2 wau">WhatsApp: {e(WA_USER)}</div>' 
    ld = json.dumps({"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Botumi",
                     "description": d["desc"], "areaServed": ["Batumi", "Adjara", "Georgia"],
                     "address": {"@type": "PostalAddress", "addressLocality": "Batumi", "addressCountry": "GE"}},
                    ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="{d['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(d['title'])}</title>
<meta name="description" content="{e(d['desc'])}">
<meta property="og:title" content="{e(d['title'])}">
<meta property="og:description" content="{e(d['desc'])}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#00463c">
{alt}
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 34 34'%3E%3Crect width='34' height='34' rx='10' fill='%2300463c'/%3E%3Cpath d='M9 12h16v9H15l-4 4v-4H9z' fill='none' stroke='%23e6f5c8' stroke-width='2.4' stroke-linejoin='round'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@600;700&family=Inter:wght@400;500;600&family=Noto+Sans+Georgian:wght@400;600;700&display=swap" rel="stylesheet">
<script>document.documentElement.classList.add("js")</script>
<script type="application/ld+json">{ld}</script>
<style>
/* VOICE confident local tech studio: plain, fast, trustworthy
   IDEA a messenger conversation turning into a ready lead
   PICTURE a phone chat in the hero ending in a lime "new lead" card
   COLOUR deep green ground, lime-white support, coral for actions
   TYPE Inter Tight titles, Inter text, Noto Sans Georgian for KA
   LAYOUT green hero with chat; lime fact strip; niches; steps; prices band; FAQ; green contact band */
{CSS}
</style>
</head>
<body>
<div class="top">
<div class="w"><nav>
<a class="logo" href="#top"><svg class="rb" viewBox="160 70 400 400" aria-hidden="true">{ROBOT}</svg>Botumi</a>
<div class="links">
<a href="#niches">{e(n[0])}</a><a href="#how">{e(n[1])}</a><a href="#prices">{e(n[2])}</a><a href="#faq">{e(n[3])}</a>
<div class="langs">{langs}</div>
<a class="pill" href="#contact">{e(n[4])}</a>
</div>
</nav></div>
<header id="top" class="w hero">
<div class="t">
<div class="lbl">{e(d['label'])}</div>
<h1>{e(d['h1']).replace('24/7','<em>24/7</em>')}</h1>
<p class="lede">{e(d['lede'])}</p>
<div class="btns"><a class="b1" href="{up}demo/">{e(d['demo'])}</a>{hero2}</div>
</div>
<div class="ph"><svg class="robot" viewBox="130 50 500 630" aria-hidden="true">{ROBOT}</svg><div class="phone">
<div class="ch"><div class="av" aria-hidden="true"><svg viewBox="160 70 400 400">{ROBOT}</svg></div><div><b>{e(c['biz'])}</b><span>{e(c['st'])}</span></div></div>
<div class="cm">{msgs}<div class="lead" style="--d:{lead_d}"><b>{e(c['c1'])}</b>{e(c['c2'])}</div></div>
<div class="cap">{e(c['cap'])}</div>
</div></div>
</header>
</div>
<div class="strip"><div class="w">{strip}</div></div>
<main>
<section id="niches" class="w s"><h2>{e(d['niches_h'])}</h2><p class="sub">{e(d['niches_p'])}</p><div class="grid">{niches}</div></section>
<section id="work" class="w s"><h2 style="margin-bottom:28px">{e(wh)}</h2><div class="work">{work}</div></section>
<section id="how" class="w s"><h2 style="margin-bottom:32px">{e(d['how_h'])}</h2><div class="steps rv">{steps}</div></section>
<section id="prices" class="prices"><div class="w"><h2>{e(d['prices_h'])}</h2><p class="sub">{e(d['prices_p'])}</p><div class="pk rv">{packs}</div>
<div class="note"><div><b>{e(d['support'][0])}</b> {e(d['support'][1])}</div><div>{e(d['ainote'])}</div></div></div></section>
<section id="faq" class="w s faq"><h2 style="margin-bottom:24px">{e(d['faq_h'])}</h2>{faq}</section>
<section id="contact" class="contact"><div class="w">
<div class="t"><h2>{e(d['contact_h'])}</h2><p>{e(d['contact_p'])}</p></div>
<div class="cb">{cbtns}</div>
</div></section>
</main>
<footer><div class="w"><div>{e(d['foot'][0])}</div><div>{e(d['foot'][1])}</div></div></footer>
<a class="fab" href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="WhatsApp"><svg width="30" height="30" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.6-.3z"/></svg></a>
<script>var io=new IntersectionObserver(function(es){{es.forEach(function(x){{if(x.isIntersecting){{x.target.classList.add("in");io.unobserve(x.target)}}}})}},{{threshold:.12}});document.querySelectorAll(".rv").forEach(function(el){{io.observe(el)}});</script>
</body>
</html>
"""

for k in ORDER:
    p = os.path.join(OUT, T[k]["path"])
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(page(k))
    print("wrote", p)
