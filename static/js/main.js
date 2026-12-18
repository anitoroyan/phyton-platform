(function () {
    const DICTIONARY = {
        // Navigation & Header
        "Home": { hy: "Գլխավոր", ru: "Главная" },
        "Services": { hy: "Ծառայություններ", ru: "Услуги" },
        "Packages": { hy: "Փաթեթներ", ru: "Пакеты" },
        "About Us": { hy: "Մեր մասին", ru: "О нас" },
        "Contact Us": { hy: "Կապ մեզ հետ", ru: "Контакты" },
        "Dashboard": { hy: "Կառավարման վահանակ", ru: "Панель управления" },
        "Log out": { hy: "Դուրս գալ", ru: "Выйти" },
        "Log in": { hy: "Մուտք", ru: "Войти" },
        "Get Started": { hy: "Սկսել", ru: "Начать" },
        "Get Started →": { hy: "Սկսել →", ru: "Начать →" },

        // Sidebar & Dashboard
        "WORKSPACE": { hy: "ԱՇԽԱՏԱՏԱՐԱԾՔ", ru: "РАБОЧЕЕ ПРОСТРАНСТВО" },
        "Overview": { hy: "Ընդհանուր տեսք", ru: "Обзор" },
        "OVERVIEW": { hy: "ԸՆԴՀԱՆՈՒՐ ՏԵՍՔ", ru: "ОБЗОР" },
        "Social Accounts": { hy: "Սոցիալական էջեր", ru: "Соцсети" },
        "Clients": { hy: "Հաճախորդներ", ru: "Клиенты" },
        "Campaigns": { hy: "Արշավներ", ru: "Кампании" },
        "Promote Posts": { hy: "Գովազդել հրապարակումները", ru: "Продвигать посты" },
        "Analytics": { hy: "Վերլուծություն", ru: "Аналитика" },
        "Billing & Invoices": { hy: "Վճարումներ և հաշիվներ", ru: "Оплата и счета" },
        "Settings": { hy: "Կարգավորումներ", ru: "Настройки" },
        "Welcome back!": { hy: "Բարի վերադարձ։", ru: "С возвращением!" },
        "Manage your social accounts, clients, and ad campaigns in one place.": {
            hy: "Կառավարեք ձեր սոցիալական էջերը, հաճախորդներին և գովազդային արշավները մեկ տեղում։",
            ru: "Управляйте соцсетями, клиентами и рекламными кампаниями в одном месте."
        },
        "+ Promote Post": { hy: "+ Գովազդել հրապարակում", ru: "+ Продвигать пост" },
        "+ New Campaign": { hy: "+ Նոր արշավ", ru: "+ Новая кампания" },
        "NO ACTIVE PLAN": { hy: "ԱԿՏԻՎ ՓԱԹԵԹ ՉԿԱ", ru: "НЕТ АКТИВНОГО ТАРИФА" },
        "Activate a Subscription": { hy: "Ակտիվացնել բաժանորդագրություն", ru: "Активировать подписку" },
        "Choose a package (START, PRO, or AGENCY) to unlock full campaign automation.": {
            hy: "Ընտրեք փաթեթ (START, PRO կամ AGENCY)՝ արշավների ամբողջական ավտոմատացումը բացելու համար։",
            ru: "Выберите пакет (START, PRO или AGENCY), чтобы открыть полную автоматизацию кампаний."
        },
        "View Packages →": { hy: "Դիտել փաթեթները →", ru: "Посмотреть пакеты →" },
        "Invoices": { hy: "Հաշիվ-ապրանքագրեր", ru: "Счета" },
        "Active Campaigns": { hy: "Ակտիվ արշավներ", ru: "Активные кампании" },
        "Total Spend": { hy: "Ընդհանուր ծախս", ru: "Общий расход" },
        "Total Reach": { hy: "Ընդհանուր հասանելիություն", ru: "Общий охват" },
        "Total Clicks": { hy: "Ընդհանուր սեղմումներ", ru: "Всего кликов" },
        "Recent Campaigns": { hy: "Վերջին արշավները", ru: "Недавние кампании" },
        "View All →": { hy: "Դիտել բոլորը →", ru: "Смотреть все →" },
        "Campaign": { hy: "Արշավ", ru: "Кампания" },
        "Name": { hy: "Անվանում", ru: "Название" },
        "Client": { hy: "Հաճախորդ", ru: "Клиент" },
        "Status": { hy: "Կարգավիճակ", ru: "Статус" },
        "Budget": { hy: "Բյուջե", ru: "Бюджет" },
        "Reach": { hy: "Հասանելիություն", ru: "Охват" },
        "Clicks": { hy: "Սեղմումներ", ru: "Клики" },
        "Details": { hy: "Մանրամասներ", ru: "Детали" },
        "Actions": { hy: "Գործողություններ", ru: "Действия" },
        "Active": { hy: "Ակտիվ", ru: "Активна" },
        "Open": { hy: "Բացել", ru: "Открыть" },
        "Edit": { hy: "Խմբագրել", ru: "Изменить" },
        "Delete": { hy: "Ջնջել", ru: "Удалить" },

        // Analytics & Performance
        "PERFORMANCE": { hy: "ԱՐԴՅՈՒՆԱՎԵՏՈՒԹՅՈՒՆ", ru: "ЭФФЕКТИВНОСТЬ" },
        "Basic totals from manually recorded campaign data.": {
            hy: "Արշավների տվյալների հիմնական ընդհանուր ցուցանիշները։",
            ru: "Основные общие показатели по данным кампаний."
        },
        "Impressions": { hy: "Ցուցադրումներ", ru: "Показы" },
        "Spend": { hy: "Ծախս", ru: "Расход" },
        "Engagement": { hy: "Ներգրավվածություն", ru: "Вовлечённость" },

        // Social Accounts & Integrations
        "INTEGRATIONS": { hy: "ԻՆՏԵԳՐԱՑԻԱՆԵՐ", ru: "ИНТЕГРАЦИИ" },
        "Connect your official Facebook Pages and Instagram Business/Creator accounts via Meta API.": {
            hy: "Միացրեք ձեր պաշտոնական Facebook էջերը և Instagram Business/Creator հաշիվները Meta API-ի միջոցով։",
            ru: "Подключите ваши официальные страницы Facebook и бизнес-аккаунты Instagram через Meta API."
        },
        "Official Meta Integration (Facebook & Instagram)": {
            hy: "Պաշտոնական Meta ինտեգրացիա (Facebook և Instagram)",
            ru: "Официальная интеграция Meta (Facebook и Instagram)"
        },
        "Authorize PHYTON to securely access your Facebook Pages and connected Instagram accounts for publishing and analytics.": {
            hy: "Թույլատրեք PHYTON-ին անվտանգ հասանելիություն ստանալ ձեր Facebook էջերին և Instagram հաշիվներին՝ հրապարակումների և վերլուծության համար։",
            ru: "Разрешите PHYTON безопасный доступ к вашим страницам Facebook и аккаунтам Instagram для публикаций и аналитики."
        },
        "Connect Facebook & Instagram →": { hy: "Միացնել Facebook և Instagram →", ru: "Подключить Facebook и Instagram →" },
        "Connect Instagram →": { hy: "Միացնել Instagram →", ru: "Подключить Instagram →" },
        "Add account manually": { hy: "Ավելացնել հաշիվ ձեռքով", ru: "Добавить аккаунт вручную" },
        "Platform": { hy: "Հարթակ", ru: "Платформа" },
        "Select platform": { hy: "Ընտրեք հարթակը", ru: "Выберите платформу" },
        "Account name": { hy: "Հաշվի անվանումը", ru: "Название аккаунта" },
        "Client (optional)": { hy: "Հաճախորդ (ոչ պարտադիր)", ru: "Клиент (необязательно)" },
        "No client selected": { hy: "Հաճախորդ ընտրված չէ", ru: "Клиент не выбран" },

        // Campaigns & Billing
        "MARKETING": { hy: "ՄԱՐՔԵԹԻՆԳ", ru: "МАРКЕТИНГ" },
        "Organize and monitor your campaigns.": {
            hy: "Կազմակերպեք և վերահսկեք ձեր գովազդային արշավները։",
            ru: "Организуйте и отслеживайте ваши рекламные кампании."
        },
        "ACCOUNT": { hy: "ՀԱՇԻՎ", ru: "АККАУНТ" },
        "Review your payment records and invoices.": {
            hy: "Դիտեք ձեր վճարումների պատմությունը և հաշիվ-ապրանքագրերը։",
            ru: "Просматривайте историю платежей и счета."
        },
        "You don't have any invoices yet.": {
            hy: "Դուք դեռ չունեք հաշիվ-ապրանքագրեր։",
            ru: "У вас пока нет счетов."
        },

        // Landing Page
        "THE SMARTER WAY TO MANAGE SOCIAL MEDIA": {
            hy: "ՍՈՑԻԱԼԱԿԱՆ ՄԵԴԻԱՅԻ ԿԱՌԱՎԱՐՄԱՆ ԱՎԵԼԻ ԽԵԼԱՑԻ ԵՂԱՆԱԿ",
            ru: "БОЛЕЕ УМНЫЙ СПОСОБ УПРАВЛЕНИЯ СОЦСЕТЯМИ"
        },
        "Grow your business.": { hy: "Զարգացրեք ձեր բիզնեսը։", ru: "Развивайте свой бизнес." },
        "All in one platform.": { hy: "Ամեն ինչ մեկ հարթակում։", ru: "Всё на одной платформе." },
        "One powerful platform to manage clients, organize campaigns, track performance and grow your social media business.": {
            hy: "Մեկ հզոր հարթակ՝ հաճախորդներին կառավարելու, արշավները կազմակերպելու, արդյունքներին հետևելու և ձեր SMM բիզնեսը զարգացնելու համար։",
            ru: "Одна мощная платформа для управления клиентами, организации кампаний, отслеживания результатов и роста вашего SMM-бизнеса."
        },
        "Explore Services": { hy: "Դիտել ծառայությունները", ru: "Изучить услуги" },
        "Built for modern SMM specialists and agencies": {
            hy: "Ստեղծված ժամանակակից SMM մասնագետների և գործակալությունների համար",
            ru: "Создано для современных SMM-специалистов и агентств"
        },
        "OUR SERVICES": { hy: "ՄԵՐ ԾԱՌԱՅՈՒԹՅՈՒՆՆԵՐԸ", ru: "НАШИ УСЛУГИ" },
        "Everything you need.": { hy: "Ամեն ինչ, ինչ ձեզ պետք է։", ru: "Всё, что вам нужно." },
        "One powerful platform.": { hy: "Մեկ հզոր հարթակ։", ru: "Одна мощная платформа." },
        "Smart Dashboard": { hy: "Խելացի վահանակ", ru: "Умная панель" },
        "Client Management": { hy: "Հաճախորդների կառավարում", ru: "Управление клиентами" },
        "Campaign Management": { hy: "Արշավների կառավարում", ru: "Управление кампаниями" },
        "Analytics & Reports": { hy: "Վերլուծություն և հաշվետվություններ", ru: "Аналитика и отчёты" },
        "Team Collaboration": { hy: "Թիմային աշխատանք", ru: "Командная работа" },
        "HOW IT WORKS": { hy: "ԻՆՉՊԵՍ Է ԱՇԽԱՏՈՒՄ", ru: "КАК ЭТО РАБОТАЕТ" },
        "Simple workflow.": { hy: "Պարզ աշխատանքային հոսք։", ru: "Простой рабочий процесс." },
        "Better organization.": { hy: "Ավելի լավ կազմակերպվածություն։", ru: "Лучшая организация." },
        "Start managing your SMM business in three simple steps.": {
            hy: "Սկսեք կառավարել ձեր SMM բիզնեսը երեք պարզ քայլով։",
            ru: "Начните управлять своим SMM-бизнесом за три простых шага."
        },
        "Create your account": { hy: "Ստեղծեք ձեր հաշիվը", ru: "Создайте аккаунт" },
        "Organize your work": { hy: "Կազմակերպեք ձեր աշխատանքը", ru: "Организуйте работу" },
        "Track your progress": { hy: "Հետևեք առաջընթացին", ru: "Отслеживайте прогресс" },
        "OUR PACKAGES": { hy: "ՄԵՐ ՓԱԹԵԹՆԵՐԸ", ru: "НАШИ ПАКЕТЫ" },
        "Choose your plan.": { hy: "Ընտրեք ձեր փաթեթը։", ru: "Выберите свой тариф." },
        "Grow at your pace.": { hy: "Աճեք ձեր տեմպով։", ru: "Растите в своём темпе." },
        "For individuals": { hy: "Անհատների համար", ru: "Для частных лиц" },
        "For professionals": { hy: "Մասնագետների համար", ru: "Для профессионалов" },
        "For growing agencies": { hy: "Աճող գործակալությունների համար", ru: "Для растущих агентств" },
        "MOST POPULAR": { hy: "ԱՄԵՆԱՊԱՀԱՆՋՎԱԾ", ru: "ПОПУЛЯРНЫЙ" },
        "Choose START": { hy: "Ընտրել START", ru: "Выбрать START" },
        "Choose PRO": { hy: "Ընտրել PRO", ru: "Выбрать PRO" },
        "Choose AGENCY": { hy: "Ընտրել AGENCY", ru: "Выбрать AGENCY" },
        "ABOUT PHYTON": { hy: "PHYTON-Ի ՄԱՍԻՆ", ru: "О PHYTON" },
        "Learn More About Us →": { hy: "Իմանալ ավելին մեր մասին →", ru: "Узнать больше о нас →" },
        "Create Your Account →": { hy: "Ստեղծել հաշիվ →", ru: "Создать аккаунт →" },

        // Footer
        "One platform. Every social connection.": {
            hy: "Մեկ հարթակ։ Բոլոր սոցիալական կապերը։",
            ru: "Одна платформа. Все социальные сети."
        },
        "Privacy Policy": { hy: "Գաղտնիության քաղաքականություն", ru: "Политика конфиденциальности" },
        "Terms of Service": { hy: "Օգտագործման պայմաններ", ru: "Условия использования" },
        "Data Deletion": { hy: "Տվյալների ջնջում", ru: "Удаление данных" }
    };

    
    Object.assign(DICTIONARY, {
        "Your workspace": {
            hy: "Ձեր աշխատատարածքը",
            ru: "Ваше рабочее пространство"
        },
        "Total Clients": {
            hy: "Ընդհանուր հաճախորդներ",
            ru: "Всего клиентов"
        },
        "Active projects": {
            hy: "Ակտիվ նախագծեր",
            ru: "Активные проекты"
        },
        "Performance Overview": {
            hy: "Արդյունքների ընդհանուր տեսք",
            ru: "Обзор эффективности"
        },
        "Last 7 days": {
            hy: "Վերջին 7 օրը",
            ru: "Последние 7 дней"
        },
        "Campaign Growth": {
            hy: "Արշավների աճ",
            ru: "Рост кампаний"
        },
        "All in one place": {
            hy: "Ամեն ինչ մեկ տեղում",
            ru: "Всё в одном месте"
        },
        "Your work, organized": {
            hy: "Ձեր աշխատանքը՝ կազմակերպված",
            ru: "Ваша работа под контролем"
        },
        "Spend less time managing tools and more time growing your clients' social media presence.": {
            hy: "Ավելի քիչ ժամանակ ծախսեք գործիքների կառավարման վրա և ավելի շատ՝ ձեր հաճախորդների սոցիալական էջերի զարգացման վրա։",
            ru: "Тратьте меньше времени на управление инструментами и больше на развитие социальных сетей ваших клиентов."
        },
        "Manage your daily activities, monitor projects and access everything from one workspace.": {
            hy: "Կառավարեք ամենօրյա աշխատանքը և վերահսկեք նախագծերը մեկ աշխատատարածքից։",
            ru: "Управляйте ежедневными задачами и контролируйте проекты из одного рабочего пространства."
        },
        "Keep client information, projects and important details organized in one place.": {
            hy: "Պահեք հաճախորդների տվյալները, նախագծերն ու կարևոր մանրամասները մեկ տեղում։",
            ru: "Храните информацию о клиентах, проектах и важных деталях в одном месте."
        },
        "Organize campaigns, track their progress and manage your marketing activities.": {
            hy: "Կազմակերպեք արշավները, հետևեք առաջընթացին և կառավարեք մարքեթինգային աշխատանքները։",
            ru: "Организуйте кампании, отслеживайте прогресс и управляйте маркетингом."
        },
        "Keep your social media account information organized in a centralized workspace.": {
            hy: "Կազմակերպեք սոցիալական էջերի տվյալները մեկ միասնական աշխատատարածքում։",
            ru: "Храните информацию о социальных аккаунтах в едином рабочем пространстве."
        },
        "Review performance data and create a clearer picture of your marketing results.": {
            hy: "Ուսումնասիրեք արդյունավետության տվյալները և գնահատեք մարքեթինգային արդյունքները։",
            ru: "Анализируйте показатели эффективности и результаты маркетинга."
        },
        "Organize your agency team and manage work across different projects.": {
            hy: "Կազմակերպեք ձեր թիմը և կառավարեք տարբեր նախագծերի աշխատանքները։",
            ru: "Организуйте работу команды и управляйте различными проектами."
        },
        "Register and set up your personal workspace.": {
            hy: "Գրանցվեք և ստեղծեք ձեր անձնական աշխատատարածքը։",
            ru: "Зарегистрируйтесь и настройте личное рабочее пространство."
        },
        "Add clients, campaigns and social account details.": {
            hy: "Ավելացրեք հաճախորդներ, արշավներ և սոցիալական էջերի տվյալներ։",
            ru: "Добавляйте клиентов, кампании и данные социальных аккаунтов."
        },
        "Manage projects and review your business performance.": {
            hy: "Կառավարեք նախագծերը և գնահատեք ձեր բիզնեսի արդյունավետությունը։",
            ru: "Управляйте проектами и оценивайте эффективность бизнеса."
        },
        "GET STARTED": {
            hy: "ՍԿՍԵԼ",
            ru: "НАЧАТЬ"
        },
        "Username": {
            hy: "Օգտանուն",
            ru: "Имя пользователя"
        },
        "First name": {
            hy: "Անուն",
            ru: "Имя"
        },
        "Last name": {
            hy: "Ազգանուն",
            ru: "Фамилия"
        },
        "First Name": {
            hy: "Անուն",
            ru: "Имя"
        },
        "Last Name": {
            hy: "Ազգանուն",
            ru: "Фамилия"
        },
        "Email": {
            hy: "Էլեկտրոնային հասցե",
            ru: "Электронная почта"
        },
        "Password": {
            hy: "Գաղտնաբառ",
            ru: "Пароль"
        },
        "Password confirmation": {
            hy: "Հաստատեք գաղտնաբառը",
            ru: "Подтверждение пароля"
        },
        "Create Account →": {
            hy: "Ստեղծել հաշիվ →",
            ru: "Создать аккаунт →"
        },
        "Forgot password?": {
            hy: "Մոռացե՞լ եք գաղտնաբառը",
            ru: "Забыли пароль?"
        },
        "ACCOUNT RECOVERY": {
            hy: "ՀԱՇՎԻ ՎԵՐԱԿԱՆԳՆՈՒՄ",
            ru: "ВОССТАНОВЛЕНИЕ АККАУНТА"
        },
        "Send Reset Link →": {
            hy: "Ուղարկել վերականգնման հղումը →",
            ru: "Отправить ссылку →"
        },
        "← Back to Login": {
            hy: "← Վերադառնալ մուտքի էջ",
            ru: "← Вернуться ко входу"
        },
        "ALREADY HAVE AN ACCOUNT?": {
            hy: "ԱՐԴԵՆ ՈՒՆԵ՞Ք ՀԱՇԻՎ",
            ru: "УЖЕ ЕСТЬ АККАУНТ?"
        },
        "Log in instead": {
            hy: "Մուտք գործել",
            ru: "Войти"
        },
        "REMEMBER YOUR PASSWORD?": {
            hy: "ՀԻՇԵ՞Լ ԵՔ ԳԱՂՏՆԱԲԱՌԸ",
            ru: "ВСПОМНИЛИ ПАРОЛЬ?"
        },
        "Message": {
            hy: "Հաղորդագրություն",
            ru: "Сообщение"
        },
        "Send Message": {
            hy: "Ուղարկել հաղորդագրություն",
            ru: "Отправить сообщение"
        },
        "Flexible packages designed for specialists and growing agencies.": {
            hy: "Ճկուն փաթեթներ մասնագետների և զարգացող գործակալությունների համար։",
            ru: "Гибкие тарифы для специалистов и растущих агентств."
        },
        "READY TO GET ORGANIZED?": {
            hy: "ՊԱՏՐԱ՞ՍՏ ԵՔ ՍԿՍԵԼ",
            ru: "ГОТОВЫ НАЧАТЬ?"
        },
        "Your social media business.": {
            hy: "Ձեր SMM բիզնեսը։",
            ru: "Ваш SMM-бизнес."
        },
        "One smarter workspace.": {
            hy: "Մեկ խելացի աշխատատարածք։",
            ru: "Одно умное рабочее пространство."
        }
    });

    const originalTexts = new WeakMap();

    const allowedLanguages = ["en", "hy", "ru"];

    function normalizeText(text) {
        return text.replace(/\s+/g, " ").trim();
    }

    function getSavedLanguage() {
        try {
            const language = localStorage.getItem("phyton_site_lang");

            return allowedLanguages.includes(language)
                ? language
                : "en";

        } catch (error) {
            return "en";
        }
    }

    function saveLanguage(language) {
        try {
            localStorage.setItem("phyton_site_lang", language);
        } catch (error) {
            // Language switching remains available without storage.
        }
    }

    function injectStyles() {

        if (document.getElementById("phyton-lang-styles")) {
            return;
        }

        const style = document.createElement("style");

        style.id = "phyton-lang-styles";

        style.textContent = `
            .main-nav a,
            .header-actions .btn,
            .header-actions button {
                white-space: nowrap !important;
            }

            html[data-phyton-lang="hy"] .main-nav,
            html[data-phyton-lang="ru"] .main-nav {
                gap: 16px !important;
            }

            html[data-phyton-lang="hy"] .main-nav a,
            html[data-phyton-lang="ru"] .main-nav a {
                font-size: 13.5px !important;
            }

            html[data-phyton-lang="hy"] .header-actions .btn,
            html[data-phyton-lang="ru"] .header-actions .btn {
                font-size: 13px !important;
                padding: 8px 14px !important;
            }

            .phyton-lang-box {
                display: inline-flex;
                align-items: center;
                gap: 3px;
                background: rgba(255,255,255,0.06);
                border: 1px solid rgba(255,255,255,0.14);
                padding: 3px;
                border-radius: 10px;
                margin-right: 6px;
                flex-shrink: 0;
            }

            .phyton-lang-btn {
                background: transparent;
                border: none;
                color: #a1a1aa;
                font-size: 11.5px;
                font-weight: 700;
                padding: 5px 8px;
                border-radius: 7px;
                cursor: pointer;
                transition: 0.2s;
            }

            .phyton-lang-btn:hover {
                color: #ffffff;
            }

            .phyton-lang-btn.active {
                background: #7c3aed;
                color: #ffffff;
            }

            .phyton-app-layout {
                display: flex;
                align-items: stretch;
                min-height: calc(100vh - 80px);
                width: 100%;
                margin: 0;
                padding: 0;
            }

            .phyton-persistent-sidebar {
                width: 240px !important;
                min-width: 240px !important;
                max-width: 240px !important;
                box-sizing: border-box;
                flex-shrink: 0;
                background: #0d0a16;
                border-right: 1px solid rgba(255,255,255,0.06);
                padding: 20px 12px;
                display: flex;
                flex-direction: column;
                gap: 6px;
            }

            .phyton-persistent-sidebar a {
                display: flex;
                align-items: center;
                gap: 10px;
                padding: 10px 14px;
                border-radius: 9px;
                color: #9ca3af;
                text-decoration: none;
                font-size: 13.5px;
                font-weight: 500;
                line-height: 1.35;
                transition: all 0.15s ease;
            }

            .phyton-persistent-sidebar a:hover {
                color: #ffffff;
                background: rgba(255,255,255,0.04);
            }

            .phyton-persistent-sidebar a.active {
                background: rgba(124,58,237,0.22);
                color: #c4b5fd;
                font-weight: 600;
            }

            .phyton-app-main {
                flex: 1;
                min-width: 0;
                padding: 28px 36px 60px;
            }

            .mobile-nav.phyton-menu-open {
                display: flex !important;
                flex-direction: column;
            }

            .mobile-nav .phyton-lang-box {
                align-self: flex-start;
                margin: 8px 0;
            }

            @media (max-width: 900px) {

                .phyton-app-layout {
                    flex-direction: column;
                }

                .phyton-persistent-sidebar {
                    width: 100% !important;
                    min-width: 100% !important;
                    max-width: 100% !important;
                    border-right: none;
                    border-bottom: 1px solid rgba(255,255,255,0.06);
                    flex-direction: row;
                    overflow-x: auto;
                    padding: 10px;
                }

                .phyton-persistent-sidebar a {
                    white-space: nowrap;
                }

                .phyton-app-main {
                    padding: 20px 16px;
                }
            }
        `;

        document.head.appendChild(style);
    }

    function injectPersistentSidebar() {

        const path = window.location.pathname;

        const isAuthenticated = Boolean(
            document.querySelector(
                ".header-actions .logout-form"
            )
        );

        if (!isAuthenticated) {
            return;
        }

        const privatePaths = [
            "/dashboard/",
            "/social-accounts/",
            "/clients/",
            "/campaigns/",
            "/promote-posts/",
            "/analytics/",
            "/packages/",
            "/billing/",
            "/invoices/",
            "/settings/",
            "/calendar/",
            "/team/",
            "/reports/",
            "/notifications/"
        ];

        const isWorkspacePage = privatePaths.some(
            prefix => path.startsWith(prefix)
        );

        if (!isWorkspacePage) {
            return;
        }

        const mainContent = document.querySelector(".main-content");

        if (
            !mainContent ||
            document.querySelector(".phyton-persistent-sidebar")
        ) {
            return;
        }

        const counts = {};

        const existingSidebar = mainContent.querySelector(
            ".dashboard-sidebar, .sidebar"
        );

        if (existingSidebar) {

            existingSidebar.querySelectorAll("a").forEach(link => {

                const match = link.textContent.match(
                    /(Social Accounts|Clients|Campaigns)\s*\((\d+)\)/
                );

                if (match) {
                    counts[match[1]] = match[2];
                }
            });

            const oldParent = existingSidebar.parentElement;

            if (oldParent && oldParent !== mainContent) {
                oldParent.style.display = "block";
                oldParent.style.gridTemplateColumns = "1fr";
                oldParent.style.padding = "0";
                oldParent.style.margin = "0";
                oldParent.style.maxWidth = "100%";
            }

            existingSidebar.remove();
        }

        const navItems = [
            {
                href: "/dashboard/",
                icon: "▦",
                label: "Overview"
            },
            {
                href: "/social-accounts/",
                icon: "◎",
                label: "Social Accounts"
            },
            {
                href: "/clients/",
                icon: "♙",
                label: "Clients"
            },
            {
                href: "/campaigns/",
                icon: "✦",
                label: "Campaigns"
            },
            {
                href: "/promote-posts/",
                icon: "↗",
                label: "Promote Posts"
            },
            {
                href: "/analytics/",
                icon: "▤",
                label: "Analytics"
            },
            {
                href: "/packages/",
                icon: "◈",
                label: "Packages"
            },
            {
                href: "/billing/",
                icon: "◇",
                label: "Billing & Invoices"
            },
            {
                href: "/settings/",
                icon: "⚙",
                label: "Settings"
            }
        ];

        const wrapper = document.createElement("div");

        wrapper.className = "phyton-app-layout";

        const aside = document.createElement("aside");

        aside.className = "phyton-persistent-sidebar";

        aside.setAttribute(
            "aria-label",
            "Workspace navigation"
        );

        navItems.forEach(item => {

            const link = document.createElement("a");

            link.href = item.href;

            if (path.startsWith(item.href)) {
                link.classList.add("active");
                link.setAttribute("aria-current", "page");
            }

            const count = counts[item.label] !== undefined
                ? ` (${counts[item.label]})`
                : "";

            link.textContent =
                `${item.icon} ${item.label}${count}`;

            aside.appendChild(link);
        });

        const contentArea = document.createElement("div");

        contentArea.className = "phyton-app-main";

        while (mainContent.firstChild) {
            contentArea.appendChild(mainContent.firstChild);
        }

        wrapper.appendChild(aside);
        wrapper.appendChild(contentArea);

        mainContent.appendChild(wrapper);
    }

    function createLanguageSwitcher() {

        const box = document.createElement("div");

        box.className = "phyton-lang-box";

        const languageNames = {
            en: "English",
            hy: "Հայերեն",
            ru: "Русский"
        };

        allowedLanguages.forEach(code => {

            const button = document.createElement("button");

            button.type = "button";
            button.className = "phyton-lang-btn";
            button.dataset.lang = code;
            button.textContent = code.toUpperCase();

            button.setAttribute(
                "aria-label",
                languageNames[code]
            );

            button.addEventListener("click", () => {
                applyLanguage(code);
            });

            box.appendChild(button);
        });

        return box;
    }

    function injectSwitcher() {

        const actions = document.querySelector(".header-actions");

        const mobileNav = document.querySelector(".mobile-nav");

        if (
            actions &&
            !actions.querySelector(".phyton-lang-box")
        ) {
            actions.prepend(createLanguageSwitcher());
        }

        if (
            mobileNav &&
            !mobileNav.querySelector(".phyton-lang-box")
        ) {
            mobileNav.prepend(createLanguageSwitcher());
        }
    }

    function initMobileMenu() {

        const toggle = document.getElementById("mobileMenuToggle");

        const nav = document.getElementById("mobileNav");

        if (!toggle || !nav) {
            return;
        }

        function setMenu(open) {

            nav.classList.toggle("phyton-menu-open", open);

            toggle.setAttribute(
                "aria-expanded",
                String(open)
            );
        }

        setMenu(false);

        toggle.addEventListener("click", () => {
            setMenu(
                !nav.classList.contains("phyton-menu-open")
            );
        });

        nav.querySelectorAll("a").forEach(link => {
            link.addEventListener("click", () => {
                setMenu(false);
            });
        });

        document.addEventListener("keydown", event => {
            if (event.key === "Escape") {
                setMenu(false);
            }
        });

        window.addEventListener("resize", () => {
            if (toggle.getClientRects().length === 0) {
                setMenu(false);
            }
        });
    }

    function translateTextNode(node, lang) {

        const raw = node.nodeValue;

        if (!raw || !raw.trim()) {
            return;
        }

        if (!originalTexts.has(node)) {
            originalTexts.set(node, raw);
        }

        const original = originalTexts.get(node);

        const normalized = normalizeText(original);

        if (lang === "en") {
            node.nodeValue = original;
            return;
        }

        const translation = Object.prototype.hasOwnProperty.call(
            DICTIONARY,
            normalized
        ) ? DICTIONARY[normalized][lang] : null;

        if (translation) {

            const leading = original.match(/^\s*/)[0];

            const trailing = original.match(/\s*$/)[0];

            node.nodeValue =
                leading + translation + trailing;

            return;
        }

        if (normalized.startsWith("Welcome back,")) {

            const name = normalized
                .replace("Welcome back,", "")
                .trim();

            const prefix = lang === "hy"
                ? "Բարի վերադարձ,"
                : "С возвращением,";

            node.nodeValue = `${prefix} ${name}`;

            return;
        }

        const iconMatch = normalized.match(
            /^([✓✕+▦◎♙✦↗▤◈◇⚙])\s*(.+?)(\s*\(\d+\))?$/u
        );

        if (iconMatch) {

            const icon = iconMatch[1];
            const phrase = iconMatch[2].trim();
            const count = iconMatch[3] || "";

            if (
                Object.prototype.hasOwnProperty.call(
                    DICTIONARY,
                    phrase
                ) &&
                DICTIONARY[phrase][lang]
            ) {
                node.nodeValue =
                    `${icon} ${DICTIONARY[phrase][lang]}${count}`;

                return;
            }
        }

        node.nodeValue = original;
    }

    function applyLanguage(lang) {

        if (!allowedLanguages.includes(lang)) {
            lang = "en";
        }

        saveLanguage(lang);

        document.documentElement.lang = lang;

        document.documentElement.setAttribute(
            "data-phyton-lang",
            lang
        );

        document.querySelectorAll(
            ".phyton-lang-btn"
        ).forEach(button => {

            const active = button.dataset.lang === lang;

            button.classList.toggle("active", active);

            button.setAttribute(
                "aria-pressed",
                String(active)
            );
        });

        const walker = document.createTreeWalker(
            document.body,
            NodeFilter.SHOW_TEXT,
            {
                acceptNode(node) {

                    const parent = node.parentElement;

                    if (
                        !parent ||
                        !node.nodeValue.trim() ||
                        parent.closest(
                            "script, style, textarea, pre, code, [contenteditable='true'], [data-no-translate]"
                        )
                    ) {
                        return NodeFilter.FILTER_REJECT;
                    }

                    return NodeFilter.FILTER_ACCEPT;
                }
            }
        );

        let node;

        while ((node = walker.nextNode())) {
            translateTextNode(node, lang);
        }
    }

    function initialize() {

        injectStyles();

        injectPersistentSidebar();

        injectSwitcher();

        initMobileMenu();

        applyLanguage(getSavedLanguage());
    }

    if (document.readyState === "loading") {

        document.addEventListener(
            "DOMContentLoaded",
            initialize,
            { once: true }
        );

    } else {
        initialize();
    }

})();
