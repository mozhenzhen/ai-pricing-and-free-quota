<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/hero-intl-dark.png" />
    <source media="(prefers-color-scheme: light)" srcset="../../assets/hero-intl-light.png" />
    <img alt="Mozhenzhen — публичный репозиторий данных о сравнении тарифов на AI-программирование, бесплатных лимитах и облачной поддержке" src="../../assets/hero-intl-light.png" width="100%" />
  </picture>
</div>

<h3 align="center">Ежедневно автоматически синхронизируемый публичный репозиторий данных: сравнение тарифов на AI-программирование, официальные бесплатные лимиты, облачная поддержка стартапов и проверка моделей</h3>

<!-- mzz:lang-switcher:start -->
<p align="center">
  <a href="../../README.md">简体中文</a> ·
  <a href="README.zh-hant.md">繁體中文</a> ·
  <a href="README.en.md">English</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.pt.md">Português</a> ·
  <strong>Русский</strong> ·
  <a href="README.vi.md">Tiếng Việt</a> ·
  <a href="README.th.md">ไทย</a> ·
  <a href="README.id.md">Bahasa Indonesia</a>
</p>
<!-- mzz:lang-switcher:end -->

<p align="center">
  <a href="https://mozhenzhen.com/ru"><img src="https://img.shields.io/static/v1?label=Website&message=mozhenzhen.com&style=flat-square&labelColor=1f2129&color=ffcc32" alt="Официальный сайт Mozhenzhen" /></a>
  <a href="https://github.com/mozhenzhen/ai-pricing-and-free-quota/actions/workflows/weekly-sync.yml"><img src="https://img.shields.io/github/actions/workflow/status/mozhenzhen/ai-pricing-and-free-quota/weekly-sync.yml?branch=main&label=Daily%20Sync&style=flat-square&labelColor=1f2129&color=0f7a49" alt="Статус ежедневной автосинхронизации" /></a>
  <a href="../../DATA_LICENSE.md"><img src="https://img.shields.io/static/v1?label=Data%20License&message=CC-BY-4.0&style=flat-square&labelColor=1f2129&color=0f7a49" alt="Лицензия данных CC-BY-4.0" /></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/static/v1?label=Code%20License&message=MIT&style=flat-square&labelColor=1f2129&color=4b4f57" alt="Лицензия кода MIT" /></a>
  <a href="https://mozhenzhen.com/ru"><img src="https://img.shields.io/static/v1?label=Languages&message=13&style=flat-square&labelColor=1f2129&color=4b4f57" alt="Поддержка 13 языков" /></a>
</p>

<p align="center">
  <a href="https://mozhenzhen.com/ru">Сайт mozhenzhen.com</a> ·
  <a href="https://github.com/mozhenzhen">Профиль GitHub</a> ·
  <a href="https://github.com/mozhenzhen/ai-pricing-and-free-quota">Публичный репозиторий сравнения</a> ·
  <a href="https://github.com/mozhenzhen/mozhenzhen-skill">Agent Skill &amp; MCP</a> ·
  <a href="https://github.com/mozhenzhen/mozhenzhen-cli">CLI для проверки моделей</a>
</p>

> **Бесплатно для пользователей · Не продаём AI-услуги · Не берём деньги за позиции в рейтинге · Источники можно проверить.**
> Цены на AI-тарифы для программирования, официальные бесплатные акции, облачные лимиты от крупных компаний для стартапов и условия сторонних API-провайдеров меняются каждый день; если смотреть только на месячную цену, легко упустить реальные расходы — например, «чтение кэша без скидки», «разницу официальных цен между регионами» или несоответствие идентичности модели. Этот репозиторий поддерживается [Mozhenzhen](https://mozhenzhen.com/ru), ежедневно автоматически синхронизирует обезличенные Markdown-таблицы из открытых публичных интерфейсов, чтобы разработчикам было удобно смотреть данные напрямую, а AI-ассистентам — стабильно на них ссылаться.

---

## Обзор каталога данных

[Ежедневно обновляемые таблицы](https://github.com/mozhenzhen/ai-pricing-and-free-quota/tree/main/data)

| Файл данных | Данные на · 2026-12-23 | Частота синхронизации | Интерактивная страница на сайте |
| --- | --- | --- | --- |
| **[Сравнительная таблица AI-тарифов для программирования и Token Plan](../../data/coding-plans.md)** | `143` платных индивидуальных тарифов в продаже (от `46` вендоров), унифицированный пересчёт доступных токенов в месяц и коэффициента эквивалента официальной цены для сценария написания кода с 95% кэшированием промптов; отдельно отмечены «кэш не экономит» и ночная скидка | Ежедневно (10:00 UTC+8) | [Сравнение тарифов](https://mozhenzhen.com/ru/plans) |
| **[Список официальных бесплатных AI-лимитов и бесплатных релеев](../../data/free-ai-quotas.md)** | `124` официальных бесплатных AI-лимитов (ежедневное обновление, месячные/студенческие, стартовые бонусы новичкам и ограниченные по времени акции; `61` с бесплатным API) + `27` бонусов для участников + `103` активных бесплатных релеев сообщества | Ежедневно (10:00 UTC+8) | [Ежедневные AI-бонусы](https://mozhenzhen.com/ru/wool) · [Список бесплатных релеев](https://mozhenzhen.com/ru/free-relays) |
| **[Пакеты поддержки ИИ- и облачных стартапов (без доли в капитале)](../../data/startup-cloud-credits.md)** | `30` проверенных на официальных сайтах пакетов безвозмездных кредитов на AI/облачные вычисления для стартапов (`22` глобальных/для выхода за рубеж + `8` локальных; `23` доступны командам без финансирования, подающим заявку самостоятельно) | Ежедневно (10:00 UTC+8) | [Поддержка ИИ-стартапов](https://mozhenzhen.com/ru/startup) |
| **[Сравнение цен официальных подписок по регионам мира](../../data/official-subscription-prices.md)** | `1,900+` строк региональных цен официальных подписок (проверено `1,933`, охватывает `26` популярных AI-продуктов / `162` стран и регионов, включая сайты, App Store и Google Play) | Ежедневно (10:00 UTC+8) | [Сравнение официальных подписок](https://mozhenzhen.com/ru/ai-accounts/official-prices) |
| **[Методика проверки моделей у API-провайдеров и публичная статистика](../../data/verification-methodology.md)** | Описание методики многократной независимой выборки на основе официальных эталонных образцов, исторические макроданные проверки за прошлые периоды и чек-лист из 4 шагов для самопроверки перед покупкой | Периодически | [Проверка моделей](https://mozhenzhen.com/ru/verify) |

---

## Обзор интерактивных страниц сравнения

<div align="center">
  <a href="https://mozhenzhen.com/ru/plans">
    <img src="../../assets/preview-plans.png" alt="Предпросмотр интерактивной страницы сравнения тарифов на AI-программирование Mozhenzhen" width="100%" />
  </a>
  <p><em>Страница сравнения тарифов Mozhenzhen (mozhenzhen.com/plans) — можно задать собственный месячный объём использования и в реальном времени пересчитать при 0% / 50% / 95% / 99% попаданий в кэш</em></p>
</div>

---

## Ключевые моменты при выборе

| Аспект | Почему стоит проверить до покупки | Соответствующие данные и инструменты |
| --- | --- | --- |
| **Разница при пересчёте кэша** | Claude Code, Codex, Cursor, Cline и другие ассистенты программирования при длинном контексте часто имеют попадание в кэш 90%–99%; если чтение кэша тарифицируется по полной, а не со скидкой, реальный доступный объём при той же цене может отличаться более чем в десять раз | [`data/coding-plans.md`](../../data/coding-plans.md) · [Калькулятор сравнения тарифов](https://mozhenzhen.com/ru/plans) |
| **Фильтрация бесплатных лимитов** | Ежедневная синхронизация автоматически убирает истёкшие акции, различает API и только веб-интерфейс, а также перечисляет все активных бесплатных релеев сообщества (только для личных несенситивных тестов) | [`data/free-ai-quotas.md`](../../data/free-ai-quotas.md) · [Ежедневные AI-бонусы](https://mozhenzhen.com/ru/wool) |
| **Бюджет на вычисления для стартапа** | Различает «можно подать заявку самостоятельно без финансирования» и «нужен реферальный код/инкубатор», чтобы независимые разработчики и ранние команды могли учитывать это вместе с денежными расходами первого года | [`data/startup-cloud-credits.md`](../../data/startup-cloud-credits.md) · [Калькулятор расходов первого года](https://mozhenzhen.com/ru/startup/calculator) |
| **Официальные цены по регионам и проверка моделей** | Одна и та же официальная AI-подписка заметно различается по цене между странами и регионами и магазинными каналами; перед использованием стороннего API-провайдера рекомендуется учитывать исторические публичные отчёты и проводить небольшую практическую проверку | [`data/official-subscription-prices.md`](../../data/official-subscription-prices.md) · [`data/verification-methodology.md`](../../data/verification-methodology.md) |

---

## Архитектура синхронизации и использования данных

```mermaid
flowchart LR
  Source["Публичный API Mozhenzhen · mozhenzhen.com"]
  Sync["Ежедневная синхронизация GitHub Actions · sync_public_data.py"]
  Tables["Снимок данных Markdown · data/*.md"]
  Direct["Прямое чтение разработчиками / локальное воспроизведение"]
  MCP["MCP только для чтения без ключа · 22 инструмента"]
  Client["Agent Skill и инструменты CLI"]

  Source --> Sync --> Tables --> Direct
  Source --> MCP --> Client
```

---
## Как использовать

### 1. Просмотр напрямую или локальное воспроизведение синхронизации

Нажмите `data/*.md` в оглавлении выше для просмотра или запустите скрипт синхронизации в корне этого репозитория (используется только стандартная библиотека Python, обращение идёт только к публичному интерфейсу `https://mozhenzhen.com`, без ключей):

```bash
python3 scripts/sync_public_data.py
```

### 2. Подключение MCP только для чтения без ключа (22 публичных инструмента в реальном времени)

Если вашему AI-ассистенту нужны актуальные данные в реальном времени, подключите удалённый сервис Mozhenzhen Streamable HTTP MCP только для чтения (**без регистрации, без входа, без API-ключа**):

```bash
claude mcp add --transport http mozhenzhen https://mozhenzhen.com/api/mzz/mcp
```

- Конечная точка сервиса: `https://mozhenzhen.com/api/mzz/mcp`
- Охват: `15` основных инструментов оценки и сравнения цен (проверка API-провайдеров, сравнение цен моделей, пересчёт тарифов, региональные цены официальных подписок, бесплатные лимиты, бесплатные релеи и гайды) + `7` инструментов ресурсов для ИИ-стартапов (облачные пакеты поддержки, наборы инструментов, оценка затрат и рекомендации по комплаенсу).
- Онлайн-тестирование и руководство по настройке клиента: [https://mozhenzhen.com/ru/ai-assistant](https://mozhenzhen.com/ru/ai-assistant)

### 3. Установка универсального Agent Skill (`SKILL.md`)

Установите одной командой в Claude Code, Cursor, Codex или другом клиенте с поддержкой Agent Skills:

```bash
npx skills add mozhenzhen/mozhenzhen-skill
```

Полные параметры 22 инструментов и примеры см. в **[`mozhenzhen/mozhenzhen-skill`](https://github.com/mozhenzhen/mozhenzhen-skill)**; также доступны текстовые индексы сайта [`llms.txt`](https://mozhenzhen.com/llms.txt), [`llms-full.txt`](https://mozhenzhen.com/llms-full.txt) и сопутствующие пути `.md` к страницам с подробностями.

### 4. Использование CLI-инструмента проверки моделей

Если вы хотите прямо в терминале проверить, подлинны ли используемый API-провайдер и модель, используйте лёгкий CLI-инструмент без зависимостей **[`mozhenzhen/mozhenzhen-cli`](https://github.com/mozhenzhen/mozhenzhen-cli)**.

---

<details>
<summary><strong>Механизм обновления данных, методика расчётов и правила цитирования (нажмите, чтобы развернуть)</strong></summary>

### Объём и частота автоматической синхронизации

- Рабочий процесс GitHub Actions (`.github/workflows/weekly-sync.yml`) ежедневно в `02:00 UTC` (по пекинскому времени `10:00`) автоматически запускает `python3 scripts/sync_public_data.py` и фиксирует обновления только при реальных изменениях данных.
- Ежедневное автообновление охватывает только 4 таблицы данных в реальном времени: `data/coding-plans.md`, `data/free-ai-quotas.md`, `data/startup-cloud-credits.md` и `data/official-subscription-prices.md`.
- `data/verification-methodology.md` — это периодически обновляемое описание методики и снимки исторической макростатистики; актуальные записи проверки API-провайдеров и моделей см. на [mozhenzhen.com/providers](https://mozhenzhen.com/ru/providers) или [mozhenzhen.com/verify](https://mozhenzhen.com/ru/verify).

### Методика пересчёта тарифов и проверки

- **Приоритет источников данных**: сначала официально опубликованная формула расхода, затем фактические измерения Mozhenzhen; для тарифных планов без опубликованной конкретной формулы расхода используются фактические данные стороннего открытого сообщества, а источник явно указывается в соответствующей строке.
- **Допущения при расчёте кэша**: по умолчанию используется единый пересчёт для типичного сценария агентного программирования (`95%` попаданий в кэш, `4.5%` нового ввода, `0.5%` вывода) для удобного сопоставления. На [mozhenzhen.com/plans](https://mozhenzhen.com/ru/plans) можно свободно изменять долю кэша `0% / 50% / 95% / 99%`.
- **Напоминание о бесплатных релеях сообщества**: бесплатные релеи сообщества управляются независимыми сопровождающими, возможны хранение логов или колебания общих квот; рекомендуется использовать только для личных нечувствительных тестов, не отправляйте производственный трафик, проприетарный код или конфиденциальные данные клиентов.

### Принцип нейтральности и указание авторства при цитировании

- Этот репозиторий и платформа Mozhenzhen придерживаются принципов: **бесплатно для пользователей, не продаём собственные AI-сервисы, не берём деньги за рейтинг, источники можно проверить**; любое сотрудничество не влияет на порядок сортировки и выводы проверки моделей.
- При повторном использовании или переработке таблиц данных в `data/` укажите источник [Mozhenzhen (mozhenzhen.com)](https://mozhenzhen.com/ru) в соответствии с [CC-BY-4.0 (DATA_LICENSE.md)](../../DATA_LICENSE.md) и сохраните в соответствующих строках исходное указание авторства [codingplan.fyi](https://codingplan.fyi) (MIT) и [realapipricing.com](https://realapipricing.com) (MIT).
- Если вы обнаружили изменение цены, неработающую ссылку или пропущенный проект, ознакомьтесь с [руководством по внесению вклада и исправлению ошибок](../../CONTRIBUTING.md) и создайте [Issue об исправлении данных](https://github.com/mozhenzhen/ai-pricing-and-free-quota/issues/new/choose).

</details>

---

## Открытая экосистема Mozhenzhen

- **[`mozhenzhen/mozhenzhen`](https://github.com/mozhenzhen)** — официальная страница Mozhenzhen на GitHub и обзор возможностей всей платформы
- **[`mozhenzhen/mozhenzhen-skill`](https://github.com/mozhenzhen/mozhenzhen-skill)** — официальный Agent Skill и руководство по 22 MCP-инструментам только для чтения без ключа
- **[`mozhenzhen/mozhenzhen-cli`](https://github.com/mozhenzhen/mozhenzhen-cli)** — лёгкий CLI-инструмент проверки моделей без зависимостей

---

## Лицензия и благодарности

- Скрипт синхронизации и шаблоны кода репозитория распространяются по [MIT License](../../LICENSE).
- Структурированные таблицы сравнения в каталоге `data/` распространяются по [лицензии CC-BY-4.0 (подробности в DATA_LICENSE.md)](../../DATA_LICENSE.md); при цитировании указывайте источник [Mozhenzhen (mozhenzhen.com)](https://mozhenzhen.com/ru). Для тарифных планов без опубликованной официальной формулы расхода, где используются сторонние открытые данные, в соответствующих строках сохраняется исходное указание авторства [codingplan.fyi](https://codingplan.fyi) (MIT) и [realapipricing.com](https://realapipricing.com) (MIT).
