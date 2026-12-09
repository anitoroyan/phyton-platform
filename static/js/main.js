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

    const originalTexts = new WeakMap();

    function injectStyles() {
        if (document.getElementById("phyton-lang-styles")) return;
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
                background: rgba(255, 255, 255, 0.06);
                border: 1px solid rgba(255, 255, 255, 0.14);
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
            .phyton-lang-btn:hover { color: #ffffff; }
            .phyton-lang-btn.active { background: #7c3aed; color: #ffffff; }

            /* Unified 240px Sidebar (Screenshot 1 style) across ALL app pages including Dashboard */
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
                flex-shrink: 0;
                background: #0d0a16;
                border-right: 1px solid rgba(255, 255, 255, 0.06);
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
                background: rgba(255, 255, 255, 0.04);
            }
            .phyton-persistent-sidebar a.active {
                background: rgba(124, 58, 237, 0.22);
                color: #c4b5fd;
                font-weight: 600;
            }
            .phyton-app-main {
                flex: 1;
                min-width: 0;
                padding: 28px 36px 60px;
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
                    border-bottom: 1px solid rgba(255, 255, 255, 0.06);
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
        const publicPaths = ["/", "/about/", "/contact/", "/login/", "/register/", "/privacy-policy/", "/terms-of-service/", "/data-deletion/"];
        const path = window.location.pathname;
        if (publicPaths.includes(path)) return;

        const mainContent = document.querySelector(".main-content");
        if (!mainContent || document.querySelector(".phyton-persistent-sidebar")) return;

        // Եթե Dashboard-ի վրա ենք, վերցնում ենք թվերը և հեռացնում հին նեղ մենյուն, որ դնենք 240px լայն մենյուն
        const existingSidebar = mainContent.querySelector("aside, .sidebar, .dashboard-sidebar");
        if (existingSidebar) {
            const counts = {};
            existingSidebar.querySelectorAll("a").forEach(a => {
                const match = a.textContent.match(/(Social Accounts|Clients|Campaigns)\s*\((\d+)\)/);
                if (match) counts[match[1]] = match[2];
            });
            if (Object.keys(counts).length > 0) {
                localStorage.setItem("phyton_nav_counts", JSON.stringify(counts));
            }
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

        let savedCounts = {};
        try {
            savedCounts = JSON.parse(localStorage.getItem("phyton_nav_counts") || "{}");
        } catch (e) {}

        const navItems = [
            { href: "/dashboard/", icon: "▦", label: "Overview" },
            { href: "/social-accounts/", icon: "◎", label: "Social Accounts", countKey: "Social Accounts" },
            { href: "/clients/", icon: "♙", label: "Clients", countKey: "Clients" },
            { href: "/campaigns/", icon: "✦", label: "Campaigns", countKey: "Campaigns" },
            { href: "/promote-posts/", icon: "↗", label: "Promote Posts" },
            { href: "/analytics/", icon: "▤", label: "Analytics" },
            { href: "/packages/", icon: "◈", label: "Packages" },
            { href: "/billing/", icon: "◇", label: "Billing & Invoices" },
            { href: "/settings/", icon: "⚙", label: "Settings" }
        ];

        const wrapper = document.createElement("div");
        wrapper.className = "phyton-app-layout";

        const aside = document.createElement("aside");
        aside.className = "phyton-persistent-sidebar";

        navItems.forEach(item => {
            const a = document.createElement("a");
            a.href = item.href;
            if (path.startsWith(item.href)) {
                a.className = "active";
            }
            const countSuffix = item.countKey && savedCounts[item.countKey] !== undefined ? ` (${savedCounts[item.countKey]})` : "";
            a.textContent = `${item.icon} ${item.label}${countSuffix}`;
            aside.appendChild(a);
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

    function injectSwitcher() {
        const actions = document.querySelector(".header-actions");
        if (!actions || document.querySelector(".phyton-lang-box")) return;

        const box = document.createElement("div");
        box.className = "phyton-lang-box";
        ["en", "hy", "ru"].forEach(code => {
            const btn = document.createElement("button");
            btn.type = "button";
            btn.className = "phyton-lang-btn";
            btn.dataset.lang = code;
            btn.textContent = code.toUpperCase();
            btn.onclick = () => applyLanguage(code);
            box.appendChild(btn);
        });
        actions.prepend(box);
    }

    function translateTextNode(node, lang) {
        const raw = node.nodeValue;
        if (!raw || !raw.trim()) return;

        if (!originalTexts.has(node)) {
            originalTexts.set(node, raw);
        }
        const orig = originalTexts.get(node);
        const trimmed = orig.trim();

        if (lang === "en") {
            node.nodeValue = orig;
            return;
        }

        if (DICTIONARY[trimmed] && DICTIONARY[trimmed][lang]) {
            node.nodeValue = orig.replace(trimmed, DICTIONARY[trimmed][lang]);
            return;
        }

        if (trimmed.startsWith("Welcome back,")) {
            const namePart = trimmed.replace("Welcome back,", "").trim();
            const prefix = lang === "hy" ? "Բարի վերադարձ," : "С возвращением,";
            node.nodeValue = orig.replace(trimmed, `${prefix} ${namePart}`);
            return;
        }

        const iconMatch = trimmed.match(/^([^\w\s]+)\s*(.+?)(\s*\(\d+\))?$/u);
        if (iconMatch) {
            const icon = iconMatch[1];
            const phrase = iconMatch[2].trim();
            const count = iconMatch[3] || "";
            if (DICTIONARY[phrase] && DICTIONARY[phrase][lang]) {
                node.nodeValue = orig.replace(trimmed, `${icon} ${DICTIONARY[phrase][lang]}${count}`);
                return;
            }
        }
    }

    function applyLanguage(lang) {
        localStorage.setItem("phyton_site_lang", lang);
        document.documentElement.setAttribute("data-phyton-lang", lang);

        document.querySelectorAll(".phyton-lang-btn").forEach(btn => {
            btn.classList.toggle("active", btn.dataset.lang === lang);
        });

        const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null);
        let node;
        while ((node = walker.nextNode())) {
            const parentTag = node.parentElement ? node.parentElement.tagName : "";
            if (parentTag === "SCRIPT" || parentTag === "STYLE") continue;
            translateTextNode(node, lang);
        }
    }

    document.addEventListener("DOMContentLoaded", () => {
        injectStyles();
        injectPersistentSidebar();
        injectSwitcher();
        const saved = localStorage.getItem("phyton_site_lang") || "en";
        applyLanguage(saved);
    });
})();
