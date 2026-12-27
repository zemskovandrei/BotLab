#!/usr/bin/env python3
"""Генерирует сайт Botumi на трёх языках: site/index.html (ka, основной), site/ru/, site/en/."""
import html, os, json
from brief import brief_page
from demo import make_demo

DEMO = "/demo/"
TG = "zemskovandrei"   # ник Telegram без @
WA = "995557606495"   # номер WhatsApp цифрами; пусто = без ссылки на WhatsApp
WA_USER = "zemskovandrei205"   # имя пользователя WhatsApp, показывается без @
SITE = "https://botumi.arrive.com.ge/"
OGL = {"ka": "ka_GE", "ru": "ru_RU", "en": "en_US"}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")

T = {
"ru": dict(
 path="ru/index.html", lang="ru", name="RU",
 title="Чат-боты для бизнеса в Батуми: WhatsApp, Telegram, Instagram | Botumi",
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
 title="Chatbots for businesses in Batumi: WhatsApp, Telegram, Instagram | Botumi",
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
 title="ჩატბოტები ბიზნესისთვის ბათუმში: WhatsApp, Telegram, Instagram | Botumi",
 desc="ჩატბოტები WhatsApp-ის, Telegram-ის, Instagram-ისა და საიტისთვის ბათუმში. პასუხობენ 24/7 ქართულად, რუსულად და ინგლისურად, იღებენ ჯავშნებს.",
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
ROBOT = '<defs> <radialGradient id="bg" cx=".5" cy=".35" r=".75"><stop offset="0" stop-color="#4fc3ff"/><stop offset=".6" stop-color="#1786d8"/><stop offset="1" stop-color="#0b4f8f"/></radialGradient> <radialGradient id="white" cx=".35" cy=".28" r=".85"><stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="#eef3f8"/><stop offset="1" stop-color="#b9c6d4"/></radialGradient> <radialGradient id="visor" cx=".4" cy=".3" r=".9"><stop offset="0" stop-color="#2a4d7a"/><stop offset=".7" stop-color="#0d1f3a"/><stop offset="1" stop-color="#060f1f"/></radialGradient> <radialGradient id="eye" cx=".5" cy=".45" r=".6"><stop offset="0" stop-color="#d9fbff"/><stop offset=".45" stop-color="#5ee7ff"/><stop offset="1" stop-color="#0aa4d6"/></radialGradient> <radialGradient id="gold" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff1a8"/><stop offset=".5" stop-color="#ffc531"/><stop offset="1" stop-color="#d98a00"/></radialGradient> <filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="18" stdDeviation="18" flood-color="#1b3a6b" flood-opacity=".55"/></filter> <filter id="glow"><feGaussianBlur stdDeviation="8"/></filter> </defs> <ellipse class="rshadow" cx="360" cy="650" rx="170" ry="22" fill="#1b3a6b" opacity=".35"/> <g class="rbody" filter="url(#sh)" transform="translate(360 395) scale(.86) translate(-375 -370)"> <path d="M255 520 Q255 470 300 465 H420 Q465 470 465 520 V600 Q465 640 425 640 H295 Q255 640 255 600Z" fill="url(#white)"/> <circle cx="360" cy="550" r="26" fill="url(#eye)" opacity=".9"/> <path d="M255 500 Q215 520 220 590" stroke="url(#white)" stroke-width="38" stroke-linecap="round" fill="none"/> <circle cx="221" cy="596" r="24" fill="url(#gold)"/> <g class="wave"><path d="M462 505 Q575 480 600 330" stroke="url(#white)" stroke-width="38" stroke-linecap="round" fill="none"/> <g transform="translate(58,-58) rotate(12 545 368)"><rect x="520" y="330" width="52" height="62" rx="24" fill="url(#gold)"/><rect x="523" y="306" width="13" height="34" rx="6.5" fill="url(#gold)"/><rect x="539" y="298" width="13" height="40" rx="6.5" fill="url(#gold)"/><rect x="555" y="302" width="13" height="38" rx="6.5" fill="url(#gold)"/></g></g> <rect x="330" y="440" width="60" height="34" rx="12" fill="#9fb0c2"/> <rect x="165" y="270" width="46" height="120" rx="23" fill="url(#gold)"/><rect x="509" y="270" width="46" height="120" rx="23" fill="url(#gold)"/> <path d="M360 165 Q352 130 372 105" stroke="#d7e1ea" stroke-width="10" fill="none" stroke-linecap="round"/> <circle cx="375" cy="98" r="22" fill="url(#gold)"/><circle cx="368" cy="91" r="6" fill="#fff" opacity=".8"/> <rect x="190" y="160" width="340" height="290" rx="120" fill="url(#white)"/> <rect x="232" y="228" width="256" height="150" rx="72" fill="url(#visor)"/> <path d="M262 250 Q330 232 420 240" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity=".28" fill="none"/> <g class="eyes"><ellipse cx="310" cy="305" rx="27" ry="34" fill="url(#eye)"/><ellipse cx="410" cy="305" rx="27" ry="34" fill="url(#eye)"/> <circle cx="318" cy="293" r="9" fill="#fff"/><circle cx="418" cy="293" r="9" fill="#fff"/> <circle cx="303" cy="318" r="4" fill="#fff" opacity=".7"/><circle cx="403" cy="318" r="4" fill="#fff" opacity=".7"/> </g><ellipse cx="270" cy="345" rx="18" ry="10" fill="#ff7aa8" opacity=".55"/><ellipse cx="450" cy="345" rx="18" ry="10" fill="#ff7aa8" opacity=".55"/> <path d="M325 348 Q360 375 395 348" fill="none" stroke="#5ee7ff" stroke-width="10" stroke-linecap="round"/> <ellipse cx="270" cy="195" rx="55" ry="20" fill="#fff" opacity=".7" transform="rotate(-15 270 195)"/> </g>'
ORDER = ["ka", "ru", "en"]
e = html.escape


# ---------- interface strings for the light design ----------
UI = {
 "ru": dict(demo_btn="Демо", start="Начать", chip="Запуск бота за 3 дня", price_btn="Цены",
   feats=["24/7 без выходных", "3 языка", "Заявки вам в мессенджер"],
   who="Клиент:", bot="Botumi:", channels=["WhatsApp", "Telegram", "Instagram"],
   how_h=("Как мы запускаем бота", "за 3 дня"), prices_h=("Цены и", "пакеты"),
   pick="Выбрать", pick_msg="Здравствуйте! Хочу пакет «{}».",
   faq_h=("Отвечаем", "на вопросы"),
   form_h=("Запросите", "демо и расчёт"), form_p="Опишите ваш бизнес и где пишут клиенты. Пришлю пример бота и цену.",
   bullets=["Запуск за 3 дня", "Грузинский, русский, английский", "Скидка 40% первым трём клиентам"],
   f_name="Имя", f_name_ph="Например, Нино", f_biz="Ваш бизнес", f_biz_ph="Салон красоты, Батуми",
   f_msg="Что нужно сделать?", f_msg_ph="Запись клиентов в WhatsApp и Instagram",
   f_send="Отправить в WhatsApp", f_note="Откроется WhatsApp с готовым сообщением.",
   f_intro="Здравствуйте! Хочу чат-бота.", f_l=("Имя", "Бизнес", "Задача"),
   fab="Подобрать бота", fab_tag="Бесплатная консультация"),
 "en": dict(demo_btn="Demo", start="Start", chip="Bot live in 3 days", price_btn="Prices",
   feats=["24/7, no days off", "3 languages", "Leads sent to your messenger"],
   who="Customer:", bot="Botumi:", channels=["WhatsApp", "Telegram", "Instagram"],
   how_h=("How we launch a bot", "in 3 days"), prices_h=("Prices and", "plans"),
   pick="Choose", pick_msg="Hello! I'd like the “{}” plan.",
   faq_h=("Answers", "to your questions"),
   form_h=("Request", "a demo and a quote"), form_p="Tell us about your business and where customers message you. I'll send a sample bot and a price.",
   bullets=["Live in 3 days", "Georgian, Russian, English", "40% off for the first three clients"],
   f_name="Name", f_name_ph="e.g. Nino", f_biz="Your business", f_biz_ph="Beauty salon, Batumi",
   f_msg="What do you need?", f_msg_ph="Booking customers on WhatsApp and Instagram",
   f_send="Send on WhatsApp", f_note="WhatsApp opens with the message ready.",
   f_intro="Hello! I'd like a chatbot.", f_l=("Name", "Business", "Task"),
   fab="Find my bot", fab_tag="Free consultation"),
 "ka": dict(demo_btn="დემო", start="დაწყება", chip="ბოტის გაშვება 3 დღეში", price_btn="ფასები",
   feats=["24/7 დასვენების გარეშე", "3 ენა", "განაცხადები თქვენს მესენჯერში"],
   who="მომხმარებელი:", bot="Botumi:", channels=["WhatsApp", "Telegram", "Instagram"],
   how_h=("როგორ ვუშვებთ ბოტს", "3 დღეში"), prices_h=("ფასები და", "პაკეტები"),
   pick="არჩევა", pick_msg="გამარჯობა! მინდა პაკეტი „{}“.",
   faq_h=("ვპასუხობთ", "კითხვებს"),
   form_h=("მოითხოვეთ", "დემო და ფასი"), form_p="მოგვიყევით თქვენი ბიზნესის შესახებ და სად გწერენ მომხმარებლები. გამოგიგზავნით ბოტის მაგალითს და ფასს.",
   bullets=["გაშვება 3 დღეში", "ქართული, რუსული, ინგლისური", "40% ფასდაკლება პირველ სამ კლიენტს"],
   f_name="სახელი", f_name_ph="მაგ., ნინო", f_biz="თქვენი ბიზნესი", f_biz_ph="სილამაზის სალონი, ბათუმი",
   f_msg="რა გჭირდებათ?", f_msg_ph="მომხმარებლების ჩაწერა WhatsApp-სა და Instagram-ში",
   f_send="გაგზავნა WhatsApp-ში", f_note="გაიხსნება WhatsApp მზა შეტყობინებით.",
   f_intro="გამარჯობა! მინდა ჩატბოტი.", f_l=("სახელი", "ბიზნესი", "ამოცანა"),
   fab="ბოტის შერჩევა", fab_tag="უფასო კონსულტაცია"),
}

STEP_ICONS = [_I('<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>'),
 _I('<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/><path d="M10 6.5h4M17.5 10v4"/>'),
 _I('<path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6"/>'),
 _I('<path d="M4.5 16.5c-1.5 1.3-2 5-2 5s3.7-.5 5-2c.7-.8.7-2.1-.1-2.9a2.2 2.2 0 0 0-2.9-.1z"/><path d="m12 15-3-3a22 22 0 0 1 2-4A12.9 12.9 0 0 1 22 2c0 2.7-.8 7.5-6 11a22.4 22.4 0 0 1-4 2z"/><path d="M9 12H4s.6-3 2-4c1.6-1.1 5 0 5 0M12 15v5s3-.6 4-2c1.1-1.6 0-5 0-5"/>')]
ROCKET = STEP_ICONS[3]

# AI-картинки (Higgsfield), лежат в site/img/
IMG_R1 = "img/robot-hand.webp"
IMG_R2 = "img/robot-wave.webp"
IMG_R3 = "img/robot-hands.webp"
IMG_R4 = "img/robot-wheels.webp"

CSS = """
:root{color-scheme:light;--ink:#12162a;--mute:#566079;--line:#e4e8f2;--pale:#f5f8ff;--a:#3d5afe;--a2:#22c3f3;--hot:#ff6f59;
--grad:linear-gradient(95deg,#4a5cff 0%,#2f8bff 55%,#22c3f3 100%);--r:28px}
*{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:90px}
body{margin:0;font:17px/1.6 Inter,"Noto Sans Georgian",system-ui,sans-serif;color:var(--ink);background:#fff;overflow-x:clip}
h1,h2,h3,.logo,.pr{font-family:Manrope,"Noto Sans Georgian",Inter,sans-serif}
a{color:var(--a)}
.w{max-width:1240px;margin:0 auto;padding-left:24px;padding-right:24px}
/* header */
.hd{position:sticky;top:0;z-index:40;background:rgba(255,255,255,.86);backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
nav{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:76px}
.logo{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none;font-weight:800;font-size:22px;letter-spacing:-.02em}
.logo .rb{width:42px;height:42px}
.links{display:flex;align-items:center;gap:22px;font-size:14px;font-weight:600;text-transform:uppercase;letter-spacing:.02em}
.links a{color:var(--ink);text-decoration:none}.links a:hover{color:var(--a)}
.langs{display:flex;gap:2px}.langs a{padding:4px 7px;border-radius:8px}.langs a[aria-current]{color:var(--a);text-decoration:underline;text-underline-offset:4px}
.acts{display:flex;gap:10px}
.btn,.btn2{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:52px;padding:0 30px;border-radius:999px;font-weight:700;font-size:15px;text-transform:uppercase;letter-spacing:.03em;text-decoration:none;cursor:pointer;border:0;font-family:inherit;transition:transform .2s,box-shadow .2s,background-position .4s}
.btn{color:#fff;background:var(--grad);background-size:160% 100%;box-shadow:0 12px 28px -12px rgba(61,90,254,.7)}
.btn:hover{transform:translateY(-2px);background-position:100% 0;box-shadow:0 18px 34px -12px rgba(61,90,254,.8)}
.btn2{color:var(--ink);background:#fff;border:1.5px solid #c9d2ff}
.btn2:hover{border-color:var(--a);color:var(--a);transform:translateY(-2px)}
.hd .btn,.hd .btn2{min-height:46px;padding:0 24px;font-size:14px}
/* hero */
.hero{position:relative;display:grid;grid-template-columns:1.1fr .9fr;align-items:center;gap:32px;padding-top:56px;padding-bottom:64px}
.hero::before{content:"";position:absolute;right:-10%;top:5%;width:640px;height:640px;border-radius:50%;background:radial-gradient(circle,rgba(34,195,243,.18),rgba(61,90,254,.08) 45%,transparent 70%);z-index:-1}
.chip{display:inline-flex;align-items:center;gap:10px;align-self:flex-start;background:var(--pale);border:1px solid var(--line);border-radius:999px;padding:12px 24px;font-size:17px;font-weight:500}
.chip svg{color:var(--a)}
.hero .t{display:flex;flex-direction:column;gap:26px}
h1{margin:0;font-size:clamp(36px,4.3vw,58px);line-height:1.08;font-weight:600;letter-spacing:-.025em;text-wrap:balance}
:lang(ka) h1{font-size:clamp(30px,3.4vw,44px)}
h1 em,h2 em{font-style:normal;background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.lede{margin:0;font-size:19px;color:#2b3247;max-width:600px;font-weight:500}
.btns{display:flex;flex-wrap:wrap;gap:14px}
.feats{display:flex;flex-wrap:wrap;align-items:center;gap:10px 18px;margin-top:18px;font-size:18px;color:#2b3247}
.feats span+span::before{content:"✦";color:var(--a2);margin-right:18px;font-size:14px}
.stage{position:relative;display:flex;flex-direction:column;align-items:center;gap:18px}
.handw{mix-blend-mode:multiply;position:relative;width:min(640px,100%);container-type:inline-size;margin-right:-50px;animation:float 6s ease-in-out infinite}
.hand{display:block;width:100%;height:auto;mix-blend-mode:multiply}
.stage .scr{position:absolute;left:36.6%;top:14.6%;width:27%;height:63%;min-height:0;padding:3cqw 1.6cqw 2cqw;border-radius:3.4cqw;background:linear-gradient(180deg,#fbfcff,#eef2ff);display:flex;flex-direction:column;justify-content:flex-end;gap:.8cqw;overflow:hidden;font-size:1.9cqw}
.stage .scr .u,.stage .scr .bo{font-size:1.9cqw;padding:1.2cqw 1.5cqw;border-radius:2cqw;line-height:1.3}
.stage .scr .who{font-size:1.45cqw;margin:0}
.stage .scr .lead{font-size:1.75cqw;padding:1.3cqw 1.5cqw;border-radius:2cqw;margin-top:.6cqw}
.stage .scr .typing{padding:1.1cqw 1.4cqw}
.stage .scr::before{display:none}
.chans{position:relative;z-index:4;display:flex;gap:8px;justify-content:center;align-self:flex-end;margin-right:-60px}

.stage .robot{position:absolute;width:270px;left:-70px;bottom:40px;z-index:3;animation:float 4.5s ease-in-out infinite;filter:drop-shadow(0 30px 30px rgba(27,58,107,.25))}
.robot .wave{transform-box:fill-box;transform-origin:0% 100%;animation:wave 2.4s ease-in-out infinite}
.robot .eyes{transform-box:fill-box;transform-origin:50% 50%;animation:blink 5s infinite}
.phone{position:relative;z-index:2;width:290px;margin-left:190px;background:#11131c;border-radius:46px;padding:12px;box-shadow:0 40px 80px -30px rgba(18,22,42,.55);transform:rotate(4deg)}
.scr{background:linear-gradient(180deg,#fbfcff,#eef3ff);border-radius:36px;min-height:520px;padding:44px 16px 20px;position:relative;display:flex;flex-direction:column;gap:6px;overflow:hidden}
.scr::before{content:"";position:absolute;top:10px;left:50%;translate:-50% 0;width:110px;height:26px;border-radius:20px;background:#11131c}
.who{font-size:12px;color:var(--mute);margin-top:6px}
.u,.bo{border-radius:18px;padding:10px 13px;font-size:14px;line-height:1.4;border:1px solid var(--line)}
.u{background:#fff}
.bo{background:#eef0ff;border-color:#dcdfff}
.lead{margin-top:10px;border-radius:18px;padding:12px 14px;background:var(--grad);color:#fff;font-size:14px}
.lead b{display:block}
.scr>div,.scr>p{opacity:0;animation:pop .45s cubic-bezier(.2,.9,.3,1.3) forwards;animation-delay:var(--d)}
.typing{align-self:flex-start;background:#eef0ff;border-radius:16px;padding:10px 14px;display:flex;gap:4px}
.typing i{width:6px;height:6px;border-radius:50%;background:var(--a);animation:dot 1s infinite}
.typing i:nth-child(2){animation-delay:.15s}.typing i:nth-child(3){animation-delay:.3s}
.scr .typing{animation:pop .3s forwards,gone .2s forwards;animation-delay:var(--d),var(--e)}

.chans span{background:rgba(255,255,255,.75);backdrop-filter:blur(10px);border:1px solid #d6dcff;border-radius:999px;padding:10px 16px;font-size:15px;font-weight:600;color:var(--a);box-shadow:0 10px 24px -14px rgba(61,90,254,.6)}
/* sections */
section.s{padding-top:96px;padding-bottom:24px}
.pale{background:var(--pale)}
.pale .w{padding-top:96px;padding-bottom:96px}
h2{margin:0 0 14px;font-size:clamp(32px,4vw,56px);line-height:1.08;font-weight:600;letter-spacing:-.025em}
.ctr{text-align:center}
.sub{margin:0 0 40px;color:var(--mute);max-width:680px;font-size:18px}
.ctr .sub{margin-left:auto;margin-right:auto}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px}
.card{background:#fafbff;border:1px solid var(--line);border-radius:var(--r);padding:30px;transition:transform .25s,box-shadow .25s,border-color .25s}
.card:hover{transform:translateY(-5px);border-color:#c9d2ff;box-shadow:0 24px 50px -28px rgba(61,90,254,.45)}
.ic{width:64px;height:64px;border-radius:50%;background:#fff;border:1px solid var(--line);color:var(--a);display:grid;place-items:center;margin-bottom:22px;transition:background .25s,color .25s}
.card:hover .ic{background:var(--grad);color:#fff;border-color:transparent}
.card{display:flex;flex-direction:column;text-decoration:none;color:var(--ink)}.card h3{margin:0 0 8px;font-size:21px;font-weight:700}.try{margin-top:auto;padding-top:14px;font-size:14px;font-weight:700;color:var(--a);text-transform:uppercase;letter-spacing:.03em}
.card p{margin:0;color:var(--mute);font-size:16px}
.work{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:20px}
.wk{position:relative;overflow:hidden;border-radius:var(--r);padding:36px;min-height:250px;display:flex;flex-direction:column;gap:12px;text-decoration:none;color:var(--ink);background:#fafbff;border:1px solid var(--line);transition:transform .25s,box-shadow .25s}
.wk:hover{transform:translateY(-5px);box-shadow:0 28px 60px -30px rgba(61,90,254,.5)}
.wk.dark{background:var(--grad);color:#fff;border:0}
.wk h3{margin:0;font-size:28px;font-weight:700}
.wk p{margin:0;max-width:440px;color:var(--mute)}.wk.dark p{color:#eaf2ff}
.wk .go{margin-top:auto;font-weight:700;text-transform:uppercase;font-size:14px;letter-spacing:.04em;color:var(--a)}
.wk .go::after{content:" →";display:inline-block;transition:transform .2s}.wk:hover .go::after{transform:translateX(5px)}
.wk.dark .go{color:#fff}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:20px}
.st{background:#fafbff;border:1px solid var(--line);border-radius:var(--r);padding:30px;position:relative}
.st .top2{display:flex;justify-content:space-between;align-items:center;margin-bottom:34px}
.st .ic{margin:0}
.st .ar{color:var(--a);font-size:20px}
.st h3{margin:0 0 10px;font-size:26px;font-weight:600}
.st p{margin:0;color:var(--mute);font-size:16px}
.st:last-child .ic{position:relative}
.st:last-child .ic::after{content:"✓";position:absolute;top:-6px;right:-8px;width:26px;height:26px;border-radius:50%;background:var(--hot);color:#fff;font-size:14px;display:grid;place-items:center}
.pkw{display:grid;grid-template-columns:1fr 230px;gap:20px;align-items:end}
.bot{position:relative;aspect-ratio:1;filter:drop-shadow(0 26px 22px rgba(27,58,107,.18))}
.bot img,.bot>div,.rol>div{position:absolute;inset:0;width:100%;height:100%;display:block}
.bot img{object-fit:contain}
.bot i,.bot b{position:absolute;display:block;pointer-events:none}
.bw{margin-bottom:-30px;animation:bob 3.2s ease-in-out infinite}
.hd2{transform-origin:52% 51%;animation:tilt 5s ease-in-out infinite}
.arm{transform-origin:36% 55%;animation:wave2 2.6s ease-in-out infinite}
.lid{width:11.5%;height:13%;border-radius:50%;background:#0b1633;transform:scaleY(0);transform-origin:50% 0;animation:blink2 4.2s infinite}
.lid.l{left:34%;top:25.5%}.lid.r{left:52%;top:27.8%}
.glow{border-radius:50%;background:radial-gradient(circle,rgba(94,231,255,.95),rgba(94,231,255,0) 70%);mix-blend-mode:screen;animation:pulse2 2.4s ease-in-out infinite}
.g1{left:40%;top:54%;width:10%;height:10%}
.g2{left:66%;top:52%;width:16%;height:16%;animation-delay:.8s}
.rol{position:absolute;inset:0;animation:roll 5s ease-in-out infinite}
.hd4{transform-origin:31.7% 53%;animation:tilt 4s ease-in-out infinite}
.lid4{width:9.5%;height:6.5%;border-radius:50%;background:#0d1d3c;transform:scaleY(0);transform-origin:50% 0;animation:blink2 3.6s infinite}
.lid4.l{left:27%;top:39.5%}.lid4.r{left:38%;top:38.3%}
.g3{left:32.3%;top:53.6%;width:9%;height:9%}
.ph4{animation:phf 3.4s ease-in-out infinite;transform-origin:72% 45%}
.bub{width:7%;height:4.5%;border-radius:10px 10px 10px 3px;background:linear-gradient(95deg,#4a5cff,#22c3f3);opacity:0;animation:bub 4.5s ease-in infinite}
.b1{left:86%;top:30%}.b2{left:89%;top:44%;animation-delay:1.5s;background:#fff;border:1px solid #cfe0ff}.b3{left:84%;top:58%;animation-delay:3s}
@keyframes bob{50%{transform:translateY(-10px)}}
@keyframes tilt{0%,100%{transform:rotate(-4deg)}50%{transform:rotate(4deg)}}
@keyframes wave2{0%,100%{transform:rotate(0)}15%{transform:rotate(-16deg)}30%{transform:rotate(6deg)}45%{transform:rotate(-14deg)}60%{transform:rotate(4deg)}75%{transform:rotate(0)}}
@keyframes phf{0%,100%{transform:translateY(0) rotate(0)}50%{transform:translateY(-14px) rotate(2deg)}}
@keyframes sway{0%,100%{transform:rotate(-2deg) translateY(0)}50%{transform:rotate(2deg) translateY(-8px)}}
@keyframes roll{0%,100%{transform:translateX(-12px)}50%{transform:translateX(12px)}}
@keyframes blink2{0%,90%,100%{transform:scaleY(0)}94%{transform:scaleY(1)}}
@keyframes pulse2{0%,100%{opacity:.35;transform:scale(.8)}50%{opacity:1;transform:scale(1.25)}}
@keyframes orb{from{transform:rotate(-14deg) scale(1)}50%{transform:rotate(-8deg) scale(1.06)}to{transform:rotate(-14deg) scale(1)}}
@keyframes bub{0%{opacity:0;transform:translateY(10px) scale(.6)}15%{opacity:1;transform:none}70%{opacity:1}100%{opacity:0;transform:translateY(-40px)}}
.pk{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;align-items:stretch}
.p{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:34px;display:flex;flex-direction:column;gap:12px;transition:transform .25s,box-shadow .25s}
.p:hover{transform:translateY(-5px);box-shadow:0 28px 60px -30px rgba(61,90,254,.45)}
.p.hot{border:2px solid transparent;background:linear-gradient(#fff,#fff) padding-box,var(--grad) border-box}
.ph2{display:flex;justify-content:space-between;align-items:center;gap:8px;font-weight:600;font-size:22px}
.badge{background:var(--grad);color:#fff;border-radius:999px;padding:5px 14px;font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.04em}
.pr{font-size:44px;font-weight:600;line-height:1.1;white-space:nowrap}
.tm{font-size:15px;color:var(--mute)}
.p ul{list-style:none;margin:6px 0 18px;padding:0;display:flex;flex-direction:column;font-size:16px}
.p li{padding:10px 0 10px 28px;position:relative;border-bottom:1px dashed var(--line)}
.p li::before{content:"";position:absolute;left:3px;top:1.05em;width:11px;height:6px;border-left:2px solid var(--a);border-bottom:2px solid var(--a);transform:rotate(-45deg)}
.p .btn{margin-top:auto}
.note{margin-top:26px;display:flex;flex-wrap:wrap;gap:8px 32px;font-size:16px;color:#2b3247}
.faqw{display:grid;grid-template-columns:.8fr 1.2fr;gap:48px;align-items:start}
.faqimg{position:relative;width:100%;max-width:340px;border-radius:28px;margin-top:40px;overflow:hidden;animation:float 7s ease-in-out infinite}.faqimg img{display:block;width:100%;height:auto}.faqimg::after{content:"";position:absolute;inset:0;background:linear-gradient(110deg,transparent 35%,rgba(255,255,255,.55) 50%,transparent 65%);transform:translateX(-100%);animation:shine 5s ease-in-out infinite}@keyframes shine{60%,100%{transform:translateX(100%)}}
details{background:#fafbff;border:1px solid var(--line);border-radius:18px;padding:20px 24px;margin-bottom:14px;transition:border-color .2s}
details[open]{border-color:#c9d2ff}
summary{font-weight:600;font-size:19px;cursor:pointer;list-style:none;display:flex;gap:14px;align-items:baseline}
summary::-webkit-details-marker{display:none}
summary::before{content:"▶";font-size:13px;transition:transform .2s;color:var(--ink)}
details[open] summary{color:var(--a)}details[open] summary::before{transform:rotate(90deg);color:var(--a)}
details p{margin:12px 0 0 27px;color:#2b3247}
.cform{display:grid;grid-template-columns:1fr .8fr 1.1fr;gap:32px;align-items:center}

.cform .t p{font-size:18px;color:#2b3247;max-width:480px}
.bul{display:flex;flex-direction:column;align-items:flex-start;gap:14px;margin-top:28px}
.bul span{background:var(--pale);border:1px solid var(--line);border-radius:999px;padding:14px 22px;font-weight:500}
.bul span::before{content:"";display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--hot);margin-right:12px;vertical-align:middle}
form{border:2px solid transparent;background:linear-gradient(#fff,#fff) padding-box,var(--grad) border-box;border-radius:32px;padding:48px 56px;display:flex;flex-direction:column;gap:8px}
label{font-weight:500;font-size:16px;margin-top:10px}
input,textarea{font:inherit;font-size:16px;padding:16px 18px;border-radius:14px;border:1px solid var(--line);background:#f4f5f8;color:var(--ink);width:100%}
input:focus,textarea:focus{outline:2px solid var(--a);background:#fff}
textarea{min-height:110px;resize:vertical}
form .btn{margin-top:20px;width:100%}
.fnote{font-size:13px;color:var(--mute);text-align:center;margin:6px 0 0}
footer{border-top:1px solid var(--line);margin-top:96px}
footer .w{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px 24px;padding-top:28px;padding-bottom:40px;font-size:14px;color:var(--mute)}
.fab{position:fixed;right:22px;bottom:22px;z-index:50;display:flex;flex-direction:column;align-items:flex-end;gap:10px;text-decoration:none}
.fab small{background:#12162a;color:#fff;border-radius:999px;padding:8px 16px;font-size:13px;font-weight:600}
.fab span{display:flex;align-items:center;gap:12px;background:var(--grad);color:#fff;border-radius:999px;padding:12px 26px 12px 12px;font-weight:700;font-size:17px;box-shadow:0 16px 36px -12px rgba(61,90,254,.75);transition:transform .2s}
.fab i{width:44px;height:44px;border-radius:50%;background:rgba(255,255,255,.22);display:grid;place-items:center}
.fab:hover span{transform:translateY(-3px)}
:focus-visible{outline:3px solid var(--hot);outline-offset:2px}
.js .rv{opacity:0;transform:translateY(26px);transition:opacity .7s,transform .7s}
.js .rv.in{opacity:1;transform:none}
@keyframes float{50%{transform:translateY(-12px)}}
@keyframes wave{0%,100%{transform:rotate(0)}20%{transform:rotate(-10deg)}40%{transform:rotate(4deg)}60%{transform:rotate(-8deg)}}
@keyframes blink{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.1)}}
@keyframes pop{from{opacity:0;transform:translateY(10px) scale(.96)}to{opacity:1;transform:none}}
@keyframes gone{to{opacity:0;height:0;padding:0;margin:-3px 0}}
@keyframes dot{50%{transform:translateY(-3px);opacity:.4}}
/* ===== dark neon theme ===== */
.tg{width:46px;height:46px;border-radius:50%;border:1.5px solid #c9d2ff;background:transparent;color:var(--ink);cursor:pointer;display:grid;place-items:center;transition:transform .3s}
.tg:hover{transform:rotate(25deg)}
.tg .mo{display:none}html.dark .tg .mo{display:block}html.dark .tg .su{display:none}
html.dark .tg{border-color:rgba(127,147,255,.5)}
html.dark{color-scheme:dark;--ink:#eef1ff;--mute:#a9b1cc;--line:rgba(255,255,255,.12);--pale:rgba(255,255,255,.04);--a:#7f93ff;--glass:rgba(255,255,255,.055)}
html.dark body{background:radial-gradient(900px 700px at 85% -5%,rgba(61,90,254,.35),transparent 60%),radial-gradient(800px 700px at -10% 35%,rgba(34,195,243,.14),transparent 60%),radial-gradient(900px 800px at 100% 75%,rgba(124,77,255,.16),transparent 60%),#0d1120;background-attachment:fixed}
html.dark .hd{background:rgba(13,17,32,.72);border-bottom-color:var(--line)}
html.dark .logo,html.dark .links a{color:var(--ink)}
html.dark .btn{box-shadow:0 12px 34px -10px rgba(47,139,255,.75)}
html.dark .btn2{color:var(--ink);background:var(--glass);border-color:rgba(127,147,255,.5)}
html.dark .btn2:hover{border-color:#a9b8ff;color:#fff}
html.dark .chip{background:rgba(61,90,254,.14);border-color:rgba(127,147,255,.45)}
html.dark .chip svg{color:#7fd8ff}
html.dark h1 em,html.dark h2 em{background:linear-gradient(95deg,#8b9bff,#22c3f3);-webkit-background-clip:text;background-clip:text}
html.dark .lede,html.dark .feats,html.dark .note,html.dark details p,html.dark .cform .t p{color:#c4cae0}
html.dark .hero::before{background:radial-gradient(circle,rgba(34,195,243,.25),rgba(61,90,254,.18) 45%,transparent 70%)}
html.dark .handw,html.dark .hand{mix-blend-mode:normal}
html.dark .hand{filter:drop-shadow(0 0 40px rgba(61,90,254,.3));-webkit-mask-image:linear-gradient(180deg,#000 78%,transparent 99%),linear-gradient(90deg,#000 80%,transparent 99%);-webkit-mask-composite:source-in;mask-image:linear-gradient(180deg,#000 78%,transparent 99%),linear-gradient(90deg,#000 80%,transparent 99%);mask-composite:intersect}
html.dark .stage .scr{color:#12162a}
html.dark .stage .scr .who{color:#566079}
html.dark .chans span{background:var(--glass);border-color:rgba(127,147,255,.35);color:#cdd6ff;box-shadow:none}
html.dark .pale{background:rgba(255,255,255,.025);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
html.dark .card,html.dark .st,html.dark .wk,html.dark details,html.dark .p{background:var(--glass);border-color:var(--line);backdrop-filter:blur(14px)}
html.dark .card:hover,html.dark .wk:hover,html.dark .p:hover{border-color:rgba(127,147,255,.6);box-shadow:0 24px 60px -28px rgba(47,139,255,.55)}
html.dark .ic{background:rgba(255,255,255,.06);border-color:var(--line);color:#8fd9ff}
html.dark .wk{color:var(--ink)}
html.dark .wk .go{color:#8fd9ff}
html.dark .p.hot{background:linear-gradient(#151a31,#151a31) padding-box,var(--grad) border-box;box-shadow:0 30px 70px -30px rgba(47,139,255,.6)}
html.dark .p li{border-bottom-color:var(--line)}
html.dark .p li::before{border-color:#22c3f3}
html.dark details[open]{border-color:rgba(127,147,255,.6)}
html.dark summary::before{color:var(--ink)}
html.dark details[open] summary,html.dark details[open] summary::before{color:#8fd9ff}
html.dark .bul span{background:var(--glass);border-color:var(--line)}
html.dark form{background:linear-gradient(#141932,#141932) padding-box,var(--grad) border-box;box-shadow:0 40px 90px -40px rgba(47,139,255,.55)}
html.dark input,html.dark textarea{background:rgba(10,13,26,.6);border-color:rgba(255,255,255,.16);color:#fff}
html.dark input::placeholder,html.dark textarea::placeholder{color:#7d86a6}
html.dark input:focus,html.dark textarea:focus{background:rgba(10,13,26,.8);outline-color:#7f93ff}
html.dark footer{border-top-color:var(--line)}
html.dark .fab small{background:rgba(255,255,255,.1);border:1px solid var(--line);backdrop-filter:blur(10px)}
html.dark .bot{filter:drop-shadow(0 30px 30px rgba(0,0,0,.5)) drop-shadow(0 0 30px rgba(61,90,254,.18))}
html.dark .faqimg{box-shadow:0 30px 70px -30px rgba(0,0,0,.7);border:1px solid var(--line)}
html.dark .langs a{color:var(--ink)}html.dark .langs a[aria-current]{color:#8fd9ff}

@media(max-width:1060px){.pkw{grid-template-columns:1fr}.pk{grid-template-columns:repeat(auto-fit,minmax(280px,1fr))}.bw{max-width:260px;justify-self:center}.cform .cimg{grid-column:1/-1;order:-1;width:min(300px,80%);justify-self:center;margin-bottom:-10px}.cform{grid-template-columns:1fr 1fr}.links>a{display:none}.hero{grid-template-columns:1fr}}
@media(max-width:760px){.acts .btn2{display:none}.hd .btn{padding:0 18px}.handw{margin-right:0}.chans{align-self:center;margin-right:0}.chans{margin-left:0;width:auto}
.faqw,.cform{grid-template-columns:1fr}.faqimg{max-width:260px;margin:20px auto 0}form{padding:30px 22px}section.s,.pale .w{padding-top:64px}.pale .w{padding-bottom:64px}.fab small{display:none}.fab span{padding:10px;font-size:0;gap:0}}
@media(prefers-reduced-motion:reduce){*,*::before{animation:none!important;transition:none!important}.scr>div,.scr>p{opacity:1}.scr .typing{display:none}.js .rv{opacity:1;transform:none}}
"""

def page(k):
    d, u = T[k], UI[k]
    depth = d["path"].count("/")
    up = "../" * depth
    href = {o: (up + T[o]["path"].replace("index.html", "")) or "./" for o in ORDER}
    absu = {o: SITE + T[o]["path"].replace("index.html", "") for o in ORDER}
    langs = "".join(f'<a href="{href[o]}" lang="{T[o]["lang"]}" hreflang="{T[o]["lang"]}"' + (' aria-current="page"' if o == k else '') + f'>{T[o]["name"]}</a>' for o in ORDER)
    alt = "".join(f'<link rel="alternate" hreflang="{T[o]["lang"]}" href="{absu[o]}">' for o in ORDER) + f'<link rel="alternate" hreflang="x-default" href="{absu["ka"]}"><link rel="canonical" href="{absu[k]}">'
    wal = f"https://wa.me/{WA}"
    c = d["chat"]
    msgs, t = "", 0.6
    for i, m in enumerate(c["m"]):
        if i % 2:
            msgs += f'<div class="typing" style="--d:{t:.1f}s;--e:{t+1.1:.1f}s" aria-hidden="true"><i></i><i></i><i></i></div>'
            t += 1.2
        msgs += f'<p class="who" style="--d:{t:.1f}s">{e(u["bot"] if i % 2 else u["who"])}</p><div class="{"bo" if i % 2 else "u"}" style="--d:{t:.1f}s">{e(m)}</div>'
        t += 0.9
    msgs += f'<div class="lead" style="--d:{t+0.3:.1f}s"><b>{e(c["c1"])}</b>{e(c["c2"])}</div>'
    wh, wl, _ = WORK[k]
    NK = ["salon", "dent", "tour", "apt", "estate", "food", "repair", "shop"]
    niches = "".join(f'<a class="card rv" href="{up}demo/?n={NK[i]}&l={k}"><div class="ic">{ICONS[i % len(ICONS)]}</div><h3>{e(a)}</h3><p>{e(b)}</p><span class="try">{e(WORK[k][1][0][2])} →</span></a>' for i, (a, b) in enumerate(d["niches"]))
    work = "".join(f'<a class="wk rv{" dark" if i == 0 else ""}" href="{up}{l}{'?l='+k if l=='demo/' else ''}"><h3>{e(a)}</h3><p>{e(b)}</p><span class="go">{e(g)}</span></a>' for i, (a, b, g, l) in enumerate(wl))
    steps = "".join(f'<div class="st rv"><div class="top2"><div class="ic">{STEP_ICONS[i]}</div>' + ('<span class="ar" aria-hidden="true">→</span>' if i < 3 else '') + f'</div><h3>{e(a)}</h3><p>{e(b)}</p></div>' for i, (a, b) in enumerate(d["steps"]))
    from urllib.parse import quote
    packs = ""
    for i, (n, pr, tm, items) in enumerate(d["packs"]):
        hot = i == 1
        packs += (f'<div class="p rv{" hot" if hot else ""}"><div class="ph2"><span>{e(n)}</span>'
                  + (f'<span class="badge">{e(d["badge"])}</span>' if hot else '')
                  + f'</div><div class="pr">{e(pr)}</div><div class="tm">{e(tm)}</div><ul>'
                  + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>"
                  + f'<a class="btn" href="brief/?plan={quote(n)}">{e(u["pick"])}</a></div>')
    faq = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in d["faq"])
    n = d["nav"]
    feats = "".join(f"<span>{e(x)}</span>" for x in u["feats"])
    chans = "".join(f"<span>{e(x)}</span>" for x in u["channels"])
    bul = "".join(f"<span>{e(x)}</span>" for x in u["bullets"])
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "ProfessionalService", "@id": SITE + "#org", "name": "Botumi", "url": absu[k], "description": d["desc"],
         "logo": SITE + "icon-512.png", "image": SITE + "og.jpg", "telephone": "+" + WA, "priceRange": "450–1800 GEL",
         "areaServed": ["Batumi", "Adjara", "Georgia"], "availableLanguage": ["ka", "ru", "en"],
         "address": {"@type": "PostalAddress", "addressLocality": "Batumi", "addressRegion": "Adjara", "addressCountry": "GE"},
         "sameAs": ["https://t.me/" + TG, "https://wa.me/" + WA]},
        {"@type": "WebSite", "name": "Botumi", "url": SITE, "inLanguage": d["lang"]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]}]},
        ensure_ascii=False)
    h1 = e(d['h1']).replace('24/7', '<em>24/7</em>')
    js_form = ("document.getElementById('cf').addEventListener('submit',function(ev){ev.preventDefault();var f=ev.target,L=" + json.dumps(list(u["f_l"]), ensure_ascii=False)
               + ",t=" + json.dumps(u["f_intro"], ensure_ascii=False)
               + "+'\\n'+L[0]+': '+f.n.value+'\\n'+L[1]+': '+f.b.value+(f.m.value?'\\n'+L[2]+': '+f.m.value:'');window.open((/Android|iPhone|iPad|iPod/i.test(navigator.userAgent)?'" + wal + "?text=':'https://web.whatsapp.com/send?phone=" + WA + "&text=')+encodeURIComponent(t),'_blank')});")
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
<meta name="theme-color" content="#ffffff">
{alt}
<link rel="icon" href="{up}favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="192x192" href="{up}icon-192.png"><link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<meta property="og:url" content="{absu[k]}"><meta property="og:site_name" content="Botumi"><meta property="og:locale" content="{OGL[k]}"><meta property="og:image" content="{SITE}og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&family=Inter:wght@400;500;600;700&family=Noto+Sans+Georgian:wght@400;500;600;700&display=swap" rel="stylesheet">
<script>(function(){{var d=document.documentElement,t;d.classList.add("js");try{{t=localStorage.getItem("theme")}}catch(e){{}}if(t!=="dark"&&t!=="light"){{t=Math.random()<.5?"dark":"light";try{{localStorage.setItem("theme",t)}}catch(e){{}}}}if(t==="dark")d.classList.add("dark");var m=document.querySelector('meta[name=theme-color]');if(m)m.content=t==="dark"?"#0d1120":"#ffffff"}})()</script>
<script type="application/ld+json">{ld}</script>
<style>{CSS}</style>
</head>
<body>
<div class="hd"><div class="w"><nav>
<a class="logo" href="#top"><svg class="rb" viewBox="160 70 400 400" aria-hidden="true">{ROBOT}</svg>Botumi</a>
<div class="links"><a href="#niches">{e(n[0])}</a><a href="#how">{e(n[1])}</a><a href="#prices">{e(n[2])}</a><a href="#faq">{e(n[3])}</a><div class="langs">{langs}</div></div>
<div class="acts"><button class="tg" type="button" aria-label="Theme" onclick="var d=document.documentElement,k=d.classList.toggle('dark');try{{localStorage.setItem('theme',k?'dark':'light')}}catch(e){{}}"><svg class="su" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg><svg class="mo" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg></button><a class="btn2" href="{up}demo/?l={k}">{e(u['demo_btn'])}</a><a class="btn" href="brief/">{e(u['start'])}</a></div>
</nav></div></div>
<main>
<header id="top" class="w hero">
<div class="t">
<span class="chip">{ROCKET}{e(u['chip'])}</span>
<h1>{h1}</h1>
<p class="lede">{e(d['lede'])}</p>
<div class="btns"><a class="btn" href="{up}demo/?l={k}">{e(d['demo'])}</a><a class="btn2" href="#prices">{e(u['price_btn'])}</a></div>
<div class="feats">{feats}</div>
</div>
<div class="stage">
<div class="handw"><img class="hand" src="{up}{IMG_R1}" alt="" width="720" height="720" fetchpriority="high"><div class="scr">{msgs}</div></div>
<div class="chans">{chans}</div>
</div>
</header>
<section id="niches" class="w s"><h2>{e(d['niches_h'])}</h2><p class="sub">{e(d['niches_p'])}</p><div class="grid">{niches}</div></section>
<section id="work" class="w s"><h2 style="margin-bottom:36px">{e(wh)}</h2><div class="work">{work}</div></section>
<section id="how" class="w s"><h2 class="ctr" style="margin-bottom:44px">{e(u['how_h'][0])} <em>{e(u['how_h'][1])}</em></h2><div class="steps">{steps}</div></section>
<section id="prices" class="pale" style="margin-top:96px"><div class="w"><h2 class="ctr">{e(u['prices_h'][0])} <em>{e(u['prices_h'][1])}</em></h2><p class="sub ctr">{e(d['prices_p'])}</p><div class="pkw"><div class="pk">{packs}</div><div class="bot bw"><img src="{up}img/wave-body.webp" alt="" width="560" height="560" loading="lazy"><div class="hd2"><img src="{up}img/wave-head.webp" alt="" loading="lazy"><i class="lid l"></i><i class="lid r"></i></div><img class="arm" src="{up}img/wave-arm.webp" alt="" loading="lazy"><i class="glow g1"></i><i class="glow g2"></i></div></div>
<div class="note"><div><b>{e(d['support'][0])}</b> {e(d['support'][1])}</div><div>{e(d['ainote'])}</div></div></div></section>
<section id="faq" class="w s"><div class="faqw"><div><h2>{e(u['faq_h'][0])} <br>{e(u['faq_h'][1])}</h2><div class="faqimg"><img src="{up}{IMG_R3}" alt="" width="520" height="520" loading="lazy"></div></div><div>{faq}</div></div></section>
<section id="contact" class="w s"><div class="cform">
<div class="t"><h2><em>{e(u['form_h'][0])}</em> <br>{e(u['form_h'][1])}</h2><p>{e(u['form_p'])}</p><div class="bul">{bul}</div></div>
<div class="bot b4 cimg"><div class="rol"><img src="{up}img/wheels-body.webp" alt="" width="600" height="600" loading="lazy"><div class="hd4"><img src="{up}img/wheels-head.webp" alt="" loading="lazy"><i class="lid4 l"></i><i class="lid4 r"></i></div><i class="glow g3"></i></div><div class="ph4"><img src="{up}img/wheels-phone.webp" alt="" loading="lazy"><b class="bub b1"></b><b class="bub b2"></b><b class="bub b3"></b></div></div>
<form id="cf"><label for="fn">{e(u['f_name'])} *</label><input id="fn" name="n" required placeholder="{e(u['f_name_ph'])}" autocomplete="name">
<label for="fb">{e(u['f_biz'])} *</label><input id="fb" name="b" required placeholder="{e(u['f_biz_ph'])}">
<label for="fm">{e(u['f_msg'])}</label><textarea id="fm" name="m" placeholder="{e(u['f_msg_ph'])}"></textarea>
<button class="btn" type="submit">{e(u['f_send'])}</button><p class="fnote">{e(u['f_note'])} Telegram: <a href="https://t.me/{TG}" target="_blank" rel="noopener">@{e(TG)}</a></p></form>
</div></section>
</main>
<footer><div class="w"><div>{e(d['foot'][0])}</div><div>{e(d['foot'][1])}</div></div></footer>
<a class="fab" href="brief/" aria-label="{e(u['fab'])}"><small>{e(u['fab_tag'])}</small><span><i><svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm4.5 12.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.6-.3z"/></svg></i>{e(u['fab'])}</span></a>
<script>{js_form}
var io=new IntersectionObserver(function(es){{es.forEach(function(x){{if(x.isIntersecting){{x.target.classList.add("in");io.unobserve(x.target)}}}})}},{{threshold:.12}});document.querySelectorAll(".rv").forEach(function(el){{io.observe(el)}});</script>
</body>
</html>
"""

for k in ORDER:
    p = os.path.join(OUT, T[k]["path"])
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(page(k))
    print("wrote", p)
    bp = os.path.join(os.path.dirname(p), "brief", "index.html")
    os.makedirs(os.path.dirname(bp), exist_ok=True)
    with open(bp, "w", encoding="utf-8") as f:
        f.write(brief_page(k, T, ROBOT, WA, TG, "../", e))
    print("wrote", bp)
with open(os.path.join(OUT, "demo", "index.html"), "w", encoding="utf-8") as f:
    f.write(make_demo(ROBOT, WA))
print("wrote demo")
