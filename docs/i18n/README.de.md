<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/hero-intl-dark.png" />
    <source media="(prefers-color-scheme: light)" srcset="../../assets/hero-intl-light.png" />
    <img alt="Mozhenzhen — öffentliches Daten-Repository für KI-Programmier-Tarifvergleiche, kostenlose Kontingente und Cloud-Förderung" src="../../assets/hero-intl-light.png" width="100%" />
  </picture>
</div>

<h3 align="center">Täglich automatisch synchronisiertes öffentliches Daten-Repository für Tarifvergleiche von KI-Coding-Abos, offizielle Gratis-Kontingente, Startup-Cloud-Förderung und Modellprüfung</h3>

<!-- mzz:lang-switcher:start -->
<p align="center">
  <a href="../../README.md">简体中文</a> ·
  <a href="README.zh-hant.md">繁體中文</a> ·
  <a href="README.en.md">English</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.fr.md">Français</a> ·
  <strong>Deutsch</strong> ·
  <a href="README.pt.md">Português</a> ·
  <a href="README.ru.md">Русский</a> ·
  <a href="README.vi.md">Tiếng Việt</a> ·
  <a href="README.th.md">ไทย</a> ·
  <a href="README.id.md">Bahasa Indonesia</a>
</p>
<!-- mzz:lang-switcher:end -->

<p align="center">
  <a href="https://mozhenzhen.com/de"><img src="https://img.shields.io/static/v1?label=Website&message=mozhenzhen.com&style=flat-square&labelColor=1f2129&color=ffcc32" alt="Mozhenzhen-Website" /></a>
  <a href="https://github.com/mozhenzhen/ai-pricing-and-free-quota/actions/workflows/weekly-sync.yml"><img src="https://img.shields.io/github/actions/workflow/status/mozhenzhen/ai-pricing-and-free-quota/weekly-sync.yml?branch=main&label=Daily%20Sync&style=flat-square&labelColor=1f2129&color=0f7a49" alt="Status der täglichen Auto-Synchronisierung" /></a>
  <a href="../../DATA_LICENSE.md"><img src="https://img.shields.io/static/v1?label=Data%20License&message=CC-BY-4.0&style=flat-square&labelColor=1f2129&color=0f7a49" alt="Datenlizenz CC-BY-4.0" /></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/static/v1?label=Code%20License&message=MIT&style=flat-square&labelColor=1f2129&color=4b4f57" alt="Codelizenz MIT" /></a>
  <a href="https://mozhenzhen.com/de"><img src="https://img.shields.io/static/v1?label=Languages&message=13&style=flat-square&labelColor=1f2129&color=4b4f57" alt="Unterstützt 13 Sprachen" /></a>
</p>

<p align="center">
  <a href="https://mozhenzhen.com/de">Offizielle Website mozhenzhen.com</a> ·
  <a href="https://github.com/mozhenzhen">GitHub-Profil</a> ·
  <a href="https://github.com/mozhenzhen/ai-pricing-and-free-quota">Öffentliches Daten-Repository zum Tarifvergleich</a> ·
  <a href="https://github.com/mozhenzhen/mozhenzhen-skill">Agent Skill &amp; MCP</a> ·
  <a href="https://github.com/mozhenzhen/mozhenzhen-cli">CLI zur Modellprüfung</a>
</p>

> **Für Nutzer kostenlos · verkauft selbst keine KI-Dienste · Rankings sind nicht käuflich · Quellen sind nachprüfbar.**
> Preise für KI-Coding-Abos, offizielle Gratis-Aktionen, Cloud-Guthaben großer Anbieter für Startups und die Lage Dritter API-Provider ändern sich täglich. Wer nur den Monatspreis betrachtet, übersieht leicht echte Kostenfaktoren wie „Cache-Lesen ohne Rabatt“, „offizielle Preisunterschiede zwischen Regionen“ oder abweichende Modellidentitäten. Dieses Repository wird von [Mozhenzhen](https://mozhenzhen.com/de) gepflegt und synchronisiert täglich automatisch anonymisierte Markdown-Datentabellen aus öffentlich zugänglichen Schnittstellen. Das erleichtert Entwicklern die direkte Einsicht und ermöglicht KI-Assistenten eine stabile Referenzierung.

---

## Überblick über das Datenverzeichnis

[Täglich aktualisierte Tabellen](https://github.com/mozhenzhen/ai-pricing-and-free-quota/tree/main/data)

| Datendatei | Stand · 2026-12-23 | Synchronisierungsfrequenz | Interaktive Seite auf der offiziellen Website |
| --- | --- | --- | --- |
| **[Vergleichstabelle für KI-Coding-Abos und Token-Pläne](../../data/coding-plans.md)** | `143` im Verkauf befindliche persönliche Tarife (von `46` Anbietern), einheitlich umgerechnet auf monatlich verfügbare Tokens und Vielfaches des entsprechenden offiziellen Preises für ein Coding-Szenario mit 95 % Prompt-Cache, mit expliziter Kennzeichnung von „Cache spart nicht“ und Nachtrabatten | Tägliche Synchronisierung (10:00 UTC+8) | [Tarifvergleich](https://mozhenzhen.com/de/plans) |
| **[Liste offizieller KI-Gratis-Kontingente und Gratis-Relays](../../data/free-ai-quotas.md)** | `124` offizielle KI-Gratis-Kontingente (einschließlich täglicher Aktualisierungen, monatlicher/Studenten-Kontingente, Neukunden-Testguthaben und zeitlich begrenzter Aktionen, davon `61` mit kostenloser API) + `27` Mitgliedschafts-Boni + `103` aktive Community-Gratis-Relays | Tägliche Synchronisierung (10:00 UTC+8) | [Tägliche KI-Gratisangebote](https://mozhenzhen.com/de/wool) · [Liste der Gratis-Relays](https://mozhenzhen.com/de/free-relays) |
| **[Förderpakete für KI- und Cloud-Computing-Startups (ohne Eigenkapital)](../../data/startup-cloud-credits.md)** | `30` auf offiziellen Websites verifizierte Förderkontingente für KI/Cloud-Computing ohne Eigenkapitalbeteiligung (`22` global/international + `8` Inland; `23` unterstützen die direkte Bewerbung durch eigenfinanzierte Teams ohne Finanzierung) | Tägliche Synchronisierung (10:00 UTC+8) | [KI-Startup-Förderung](https://mozhenzhen.com/de/startup) |
| **[Preisvergleich offizieller Abos nach Regionen weltweit](../../data/official-subscription-prices.md)** | `1,900+` regionale Preise offizieller Abos (davon `1,933` verifiziert, Abdeckung von `26` wichtigen KI-Produkten / `162` Ländern und Regionen, einschließlich offizieller Websites, App Store und Google Play) | Tägliche Synchronisierung (10:00 UTC+8) | [Vergleich offizieller Abos](https://mozhenzhen.com/de/ai-accounts/official-prices) |
| **[Methoden zur Modellprüfung bei API-Providern und öffentliche Statistiken](../../data/verification-methodology.md)** | Erläuterung der Methodik mehrerer unabhängiger Stichproben auf Basis offizieller Referenz-Baselines, makroskopische Prüfdaten vergangener Zeiträume sowie eine 4-Schritte-Selbstprüfliste vor dem Kauf | Regelmäßige Aktualisierung | [Modellprüfung](https://mozhenzhen.com/de/verify) |

---

## Überblick über interaktive Vergleichsseiten

<div align="center">
  <a href="https://mozhenzhen.com/de/plans">
    <img src="../../assets/preview-plans.png" alt="Vorschau: interaktive Mozhenzhen-Seite für KI-Programmier-Tarifvergleiche" width="100%" />
  </a>
  <p><em>Tarifvergleichsseite von Mozhenzhen (mozhenzhen.com/plans) — unterstützt individuelle monatliche Nutzungsmengen und Echtzeit-Umrechnung bei Cache-Trefferraten von 0 % / 50 % / 95 % / 99 %</em></p>
</div>

---

## Zentrale Aspekte bei der Auswahl

| Dimension | Warum sich ein Blick vor dem Kauf lohnt | Zugehörige Daten und interaktive Tools |
| --- | --- | --- |
| **Unterschiede bei der Cache-Umrechnung** | Coding-Assistenten wie Claude Code, Codex, Cursor und Cline erreichen bei langem Kontext häufig Cache-Trefferraten von 90 %–99 %; zwischen Tarifen, die Cache-Lesen vollständig und solchen, die es rabattiert abrechnen, kann die tatsächlich nutzbare Menge zum gleichen Preis um mehr als das Zehnfache differieren | [`data/coding-plans.md`](../../data/coding-plans.md) · [Tarifvergleichsrechner](https://mozhenzhen.com/de/plans) |
| **Bereinigung der Gratis-Kontingente** | Die tägliche Synchronisierung entfernt automatisch abgelaufene Aktionen, unterscheidet zwischen nutzbarer API und reiner Weboberfläche und listet alle aktiven Community-Gratis-Relays auf (nur für persönliche, nicht sensible Tests) | [`data/free-ai-quotas.md`](../../data/free-ai-quotas.md) · [Tägliche KI-Gratisangebote](https://mozhenzhen.com/de/wool) |
| **Budget für Startup-Computing** | Unterscheidet zwischen „direkte Bewerbung durch eigenfinanzierte Teams ohne Finanzierung“ und Bedingungen wie „Empfehlungscode/Inkubator“, damit unabhängige Entwickler und frühe Teams die Cash-Kosten des ersten Jahres gemeinsam kalkulieren können | [`data/startup-cloud-credits.md`](../../data/startup-cloud-credits.md) · [Rechner für Erstjahreskosten](https://mozhenzhen.com/de/startup/calculator) |
| **Offizielle Preise zwischen Regionen und Modellprüfung** | Dasselbe offizielle KI-Abo weist zwischen verschiedenen Ländern und Regionen sowie Store-Kanälen deutliche Preisunterschiede auf; vor der Nutzung eines Dritten API-Providers empfiehlt es sich, historische öffentliche Berichte heranzuziehen und mit kleinen Tests die Modellprüfung durchzuführen | [`data/official-subscription-prices.md`](../../data/official-subscription-prices.md) · [`data/verification-methodology.md`](../../data/verification-methodology.md) |

---

## Architektur von Datensynchronisierung und Nutzung

```mermaid
flowchart LR
  Source["Mozhenzhen öffentliche API · mozhenzhen.com"]
  Sync["GitHub Actions tägliche Synchronisierung · sync_public_data.py"]
  Tables["Markdown-Datensnapshots · data/*.md"]
  Direct["Direkter Entwicklerzugriff / lokale Reproduktion"]
  MCP["Schlüsselfreies MCP mit Lesezugriff · 22 Tools"]
  Client["Agent-Skill und CLI-Tools"]

  Source --> Sync --> Tables --> Direct
  Source --> MCP --> Client
```

---
## Verwendung

### 1. Direkt durchsuchen oder lokal synchronisieren

Klicke direkt auf `data/*.md` im obigen Verzeichnis, oder führe das Synchronisierungsskript im Stammverzeichnis dieses Repositorys aus (nur Python-Standardbibliothek erforderlich, ruft ausschließlich die öffentliche Schnittstelle von `https://mozhenzhen.com` auf, ohne Schlüssel):

```bash
python3 scripts/sync_public_data.py
```

### 2. Schlüsselfreies schreibgeschütztes MCP einbinden (22 öffentliche Tools in Echtzeit abfragen)

Wenn dein KI-Assistent aktuelle Echtzeitdaten benötigt, kannst du direkt den schreibgeschützten Remote-Streamable-HTTP-MCP-Dienst von Mozhenzhen einbinden (**ohne Registrierung, ohne Login, ohne API-Key**):

```bash
claude mcp add --transport http mozhenzhen https://mozhenzhen.com/api/mzz/mcp
```

- Dienstendpunkt: `https://mozhenzhen.com/api/mzz/mcp`
- Abdeckung: `15` zentrale Bewertungs- und Preisvergleichstools (API-Provider-Prüfung, Modellpreisvergleich, Tarifumrechnung, regionale Preise offizieller Abos, Gratis-Kontingente, Gratis-Relays und Leitfäden) + `7` KI-Startup-Ressourcentools (Cloud-Förderpakete, Toolbox, Kostenkalkulation und Compliance-Leitfäden).
- Online-Testlauf und Client-Konfigurationsanleitung: [https://mozhenzhen.com/de/ai-assistant](https://mozhenzhen.com/de/ai-assistant)

### 3. Universellen Agent Skill installieren (`SKILL.md`)

Ein-Klick-Installation in Claude Code, Cursor, Codex oder anderen Clients, die Agent Skills unterstützen:

```bash
npx skills add mozhenzhen/mozhenzhen-skill
```

Vollständige Parameter und Beispiele aller 22 Tools findest du unter **[`mozhenzhen/mozhenzhen-skill`](https://github.com/mozhenzhen/mozhenzhen-skill)**; zusätzlich gibt es einen Klartext-Site-Index [`llms.txt`](https://mozhenzhen.com/llms.txt), [`llms-full.txt`](https://mozhenzhen.com/llms-full.txt) sowie begleitende Detailseiten-Pfade unter `.md`.

### 4. Kommandozeilen-Prüftool verwenden (CLI)

Wenn du direkt im Terminal überprüfen möchtest, ob dein aktuell genutzter API-Provider und das Modell echt sind, verwende das leichte, abhängigkeitsfreie Kommandozeilentool **[`mozhenzhen/mozhenzhen-cli`](https://github.com/mozhenzhen/mozhenzhen-cli)**.

---

<details>
<summary><strong>Datenaktualisierungsmechanismus, Berechnungsgrundlagen und Zitierregeln (zum Aufklappen klicken)</strong></summary>

### Umfang und Rhythmus der automatischen Synchronisierung

- Der GitHub-Actions-Workflow (`.github/workflows/weekly-sync.yml`) läuft täglich um `02:00 UTC` (Peking-Zeit `10:00`) automatisch für `python3 scripts/sync_public_data.py` und committet Aktualisierungen nur bei tatsächlichen Datenänderungen.
- Die tägliche automatische Aktualisierung umfasst ausschließlich 4 Echtzeit-Datentabellen: `data/coding-plans.md`, `data/free-ai-quotas.md`, `data/startup-cloud-credits.md` und `data/official-subscription-prices.md`.
- `data/verification-methodology.md` enthält regelmäßig gepflegte Methodenbeschreibungen und historische makroökonomische Statistik-Snapshots; Echtzeit-Aufzeichnungen zur API-Provider- und Modellprüfung findest du unter [mozhenzhen.com/providers](https://mozhenzhen.com/de/providers) oder [mozhenzhen.com/verify](https://mozhenzhen.com/de/verify).

### Tarifumrechnung und Verifizierungsgrundlagen

- **Priorität der Datenquellen**: Offiziell veröffentlichte Verbrauchsformeln haben Vorrang, gefolgt von den Messdaten von Mozhenzhen; bei Abonnementstufen ohne veröffentlichte konkrete Verbrauchsformel werden Messdaten aus Open-Source-Communities Dritter herangezogen, und die Quelle wird in der jeweiligen Zeile klar ausgewiesen.
- **Annahmen zur Cache-Berechnung**: Standardmäßig wird einheitlich nach dem High-Frequency-Szenario des Agent-Codings (`95%` Cache-Treffer, `4.5%` neuer Input, `0.5%` Output) umgerechnet, um einen horizontalen Vergleich zu erleichtern. Unter [mozhenzhen.com/plans](https://mozhenzhen.com/de/plans) kannst du das Cache-Verhältnis von `0% / 50% / 95% / 99%` frei anpassen.
- **Hinweis zu Community-Gratis-Relays**: Community-Gratis-Relays werden von unabhängigen Betreibern unterhalten; es kann zu Protokollspeicherung oder schwankenden gemeinsam genutzten Kontingenten kommen. Sie sind nur für persönliche, nicht sensible Tests empfohlen – sende niemals Produktionsverkehr, proprietären Code oder Kunden-Privatsphäre-Daten.

### Neutralitätsprinzip und Zitiernennung

- Dieses Repository und die Mozhenzhen-Plattform halten an folgenden Grundsätzen fest: **kostenlos für Nutzer, kein eigener Verkauf von KI-Diensten, keine bezahlten Rankings, überprüfbare Quellen**; jegliche Kooperation beeinflusst weder die Sortierung noch die Prüfergebnisse.
- Bei Wiederverwendung oder Neuzusammenstellung der Datentabellen unter `data/` gib bitte gemäß [CC-BY-4.0 (DATA_LICENSE.md)](../../DATA_LICENSE.md) die Quelle [Mozhenzhen (mozhenzhen.com)](https://mozhenzhen.com/de) an und behalte die ursprüngliche Nennung der jeweiligen Zeilen für [codingplan.fyi](https://codingplan.fyi) (MIT) und [realapipricing.com](https://realapipricing.com) (MIT) bei.
- Wenn du Preisänderungen, ungültige Links oder fehlende Einträge entdeckst, lies bitte den [Beitrags- und Korrekturleitfaden](../../CONTRIBUTING.md) und reiche ein [Datenkorrektur-Issue](https://github.com/mozhenzhen/ai-pricing-and-free-quota/issues/new/choose) ein.

</details>

---

## Mozhenzhen-Open-Source-Ökosystem

- **[`mozhenzhen/mozhenzhen`](https://github.com/mozhenzhen)** — Offizielle GitHub-Seite von Mozhenzhen und Übersicht der plattformweiten Funktionen
- **[`mozhenzhen/mozhenzhen-skill`](https://github.com/mozhenzhen/mozhenzhen-skill)** — Leitfaden zum offiziellen Agent Skill und den 22 schlüsselfreien schreibgeschützten MCP-Tools
- **[`mozhenzhen/mozhenzhen-cli`](https://github.com/mozhenzhen/mozhenzhen-cli)** — Leichtes, abhängigkeitsfreies Kommandozeilentool zur Modellprüfung

---

## Lizenz und Danksagung

- Das Synchronisierungsskript und die Code-Vorlagen des Repositorys stehen unter der [MIT License](../../LICENSE).
- Die strukturierten Vergleichstabellen im Verzeichnis `data/` stehen unter der [CC-BY-4.0-Lizenz (siehe DATA_LICENSE.md)](../../DATA_LICENSE.md); bei Zitierung bitte die Quelle [Mozhenzhen (mozhenzhen.com)](https://mozhenzhen.com/de) angeben. Für Abonnementstufen ohne veröffentlichte offizielle Verbrauchsformel werden in den jeweiligen Zeilen die ursprünglichen Nennungen der herangezogenen Open-Source-Daten Dritter für [codingplan.fyi](https://codingplan.fyi) (MIT) und [realapipricing.com](https://realapipricing.com) (MIT) beibehalten.
