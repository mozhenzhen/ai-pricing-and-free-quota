<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/hero-intl-dark.png" />
    <source media="(prefers-color-scheme: light)" srcset="../../assets/hero-intl-light.png" />
    <img alt="Mozhenzhen — Repositório público de dados de comparação de planos de programação com IA, cotas gratuitas e incentivos de nuvem" src="../../assets/hero-intl-light.png" width="100%" />
  </picture>
</div>

<h3 align="center">Repositório de dados públicos com comparação de planos de programação com IA, cotas gratuitas oficiais, apoio de nuvem para startups e verificação de modelos, sincronizado automaticamente todos os dias</h3>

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
  <strong>Português</strong> ·
  <a href="README.ru.md">Русский</a> ·
  <a href="README.vi.md">Tiếng Việt</a> ·
  <a href="README.th.md">ไทย</a> ·
  <a href="README.id.md">Bahasa Indonesia</a>
</p>
<!-- mzz:lang-switcher:end -->

<p align="center">
  <a href="https://mozhenzhen.com/pt"><img src="https://img.shields.io/static/v1?label=Website&message=mozhenzhen.com&style=flat-square&labelColor=1f2129&color=ffcc32" alt="Site oficial do Mozhenzhen" /></a>
  <a href="https://github.com/mozhenzhen/ai-pricing-and-free-quota/actions/workflows/weekly-sync.yml"><img src="https://img.shields.io/github/actions/workflow/status/mozhenzhen/ai-pricing-and-free-quota/weekly-sync.yml?branch=main&label=Daily%20Sync&style=flat-square&labelColor=1f2129&color=0f7a49" alt="Status da sincronização automática diária" /></a>
  <a href="../../DATA_LICENSE.md"><img src="https://img.shields.io/static/v1?label=Data%20License&message=CC-BY-4.0&style=flat-square&labelColor=1f2129&color=0f7a49" alt="Licença de dados CC-BY-4.0" /></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/static/v1?label=Code%20License&message=MIT&style=flat-square&labelColor=1f2129&color=4b4f57" alt="Licença de código MIT" /></a>
  <a href="https://mozhenzhen.com/pt"><img src="https://img.shields.io/static/v1?label=Languages&message=13&style=flat-square&labelColor=1f2129&color=4b4f57" alt="Suporte a 13 idiomas" /></a>
</p>

<p align="center">
  <a href="https://mozhenzhen.com/pt">Site oficial mozhenzhen.com</a> ·
  <a href="https://github.com/mozhenzhen">Perfil no GitHub</a> ·
  <a href="https://github.com/mozhenzhen/ai-pricing-and-free-quota">Repositório público de comparação de preços</a> ·
  <a href="https://github.com/mozhenzhen/mozhenzhen-skill">Agent Skill &amp; MCP</a> ·
  <a href="https://github.com/mozhenzhen/mozhenzhen-cli">CLI de verificação por linha de comando</a>
</p>

> **Gratuito para os usuários · Não vendemos serviços de IA · Rankings sem pagamento · Fontes verificáveis.**
> Os preços dos planos de programação com IA, as campanhas gratuitas oficiais, as cotas de nuvem para startups das grandes empresas e a situação dos provedores de API de terceiros mudam todos os dias. Olhar apenas o valor mensal anunciado faz com que seja fácil ignorar custos reais como "leitura de cache sem desconto", "diferenças de preço oficial entre regiões" ou identidade de modelo divergente. Este repositório é mantido pelo [Mozhenzhen](https://mozhenzhen.com/pt) e sincroniza diariamente, a partir de interfaces públicas da internet, tabelas de dados em Markdown com dados anonimizados, para consulta direta por desenvolvedores e citação estável por assistentes de IA.

---

## Visão geral do diretório de dados

[Tabelas atualizadas diariamente](https://github.com/mozhenzhen/ai-pricing-and-free-quota/tree/main/data)

| Arquivo de dados | Dados de · 2026-12-23 | Frequência de sincronização | Página interativa no site |
| --- | --- | --- | --- |
| **[Tabela comparativa de planos de programação com IA e Token Plan](../../data/coding-plans.md)** | `143` planos individuais à venda (de `46` fornecedores), com conversão padronizada de tokens mensais disponíveis e múltiplo do preço oficial equivalente para um cenário de programação com 95% de Prompt cache, indicando explicitamente "cache não economiza" e descontos noturnos | Sincronização diária (10:00 UTC+8) | [Comparação de planos](https://mozhenzhen.com/pt/plans) |
| **[Lista de cotas gratuitas oficiais de IA e relays gratuitos](../../data/free-ai-quotas.md)** | `124` itens de cotas gratuitas oficiais de IA (incluindo renovações diárias, mensais/para estudantes, créditos de boas-vindas e campanhas por tempo limitado, dos quais `61` incluem API gratuita) + `27` itens de bônus para assinantes + `103` relays gratuitos comunitários ativos | Sincronização diária (10:00 UTC+8) | [Gratuidades Diárias de IA](https://mozhenzhen.com/pt/wool) · [Lista de relays gratuitos](https://mozhenzhen.com/pt/free-relays) |
| **[Pacotes de apoio a startups de IA e computação em nuvem (sem equity)](../../data/startup-cloud-credits.md)** | `30` itens de cotas para startups de IA/nuvem sem equity, verificados no site oficial (`22` globais/internacionais + `8` domésticos; `23` aceitam candidatura direta de equipes autofinanciadas sem investimento) | Sincronização diária (10:00 UTC+8) | [Apoio a Startups de IA](https://mozhenzhen.com/pt/startup) |
| **[Comparativo horizontal de preços de assinaturas oficiais por região](../../data/official-subscription-prices.md)** | `1,900+` registros de preços regionais de assinaturas oficiais (`1,933` verificados, cobrindo `26` produtos de IA populares / `162` países e regiões, incluindo canais do site oficial, App Store e Google Play) | Sincronização diária (10:00 UTC+8) | [Comparação de assinaturas oficiais](https://mozhenzhen.com/pt/ai-accounts/official-prices) |
| **[Método de verificação de modelos de provedores de API e estatísticas públicas](../../data/verification-methodology.md)** | Explica o critério de amostragem independente em múltiplas rodadas com base em amostras de referência oficiais, os dados macro de verificação de ciclos históricos e a lista de autoverificação em 4 passos antes da compra | Atualização periódica | [Verificação de modelos](https://mozhenzhen.com/pt/verify) |

---

## Visão geral das páginas interativas de comparação de preços

<div align="center">
  <a href="https://mozhenzhen.com/pt/plans">
    <img src="../../assets/preview-plans.png" alt="Prévia da página interativa de comparação de planos de programação com IA do Mozhenzhen" width="100%" />
  </a>
  <p><em>Página de comparação de planos do Mozhenzhen (mozhenzhen.com/plans) — permite personalizar o consumo mensal e converter em tempo real com taxas de acerto de cache de 0% / 50% / 95% / 99%</em></p>
</div>

---

## Pontos principais na escolha

| Dimensão | Por que vale a pena consultar antes de comprar | Dados correspondentes e ferramentas interativas |
| --- | --- | --- |
| **Diferença na conversão de cache** | Assistentes de programação como Claude Code, Codex, Cursor e Cline costumam atingir taxa de acerto de cache de 90%–99% em contextos longos; a diferença de volume realmente disponível entre planos que cobram leitura de cache pelo valor integral e planos com desconto pode chegar a mais de dez vezes no mesmo patamar de preço | [`data/coding-plans.md`](../../data/coding-plans.md) · [Calculadora de comparação de planos](https://mozhenzhen.com/pt/plans) |
| **Redução de ruído nas cotas gratuitas** | A sincronização diária remove automaticamente campanhas expiradas, distingue API chamável de uso apenas via web e lista todos os relays gratuitos comunitários ativos (apenas para testes pessoais não sensíveis) | [`data/free-ai-quotas.md`](../../data/free-ai-quotas.md) · [Gratuidades Diárias de IA](https://mozhenzhen.com/pt/wool) |
| **Orçamento de computação para startups** | Distingue "candidatura direta para equipes autofinanciadas sem investimento" de condições que exigem código de indicação/incubadora, facilitando o cálculo do custo em dinheiro do primeiro ano por desenvolvedores independentes e equipes em estágio inicial | [`data/startup-cloud-credits.md`](../../data/startup-cloud-credits.md) · [Calculadora de custo do primeiro ano](https://mozhenzhen.com/pt/startup/calculator) |
| **Preço oficial entre regiões e verificação de modelos** | A mesma assinatura oficial de IA apresenta diferenças claras de preço entre países, regiões e canais de loja; antes de usar um provedor de API de terceiros, recomenda-se combinar relatórios públicos históricos com testes reais de pequeno valor para verificação de modelos | [`data/official-subscription-prices.md`](../../data/official-subscription-prices.md) · [`data/verification-methodology.md`](../../data/verification-methodology.md) |

---

## Sincronização de dados e arquitetura de uso

```mermaid
flowchart LR
  Source["API pública do Mozhenzhen · mozhenzhen.com"]
  Sync["Sincronização diária via GitHub Actions · sync_public_data.py"]
  Tables["Snapshots de dados em Markdown · data/*.md"]
  Direct["Leitura direta por desenvolvedores / reprodução local"]
  MCP["MCP somente leitura sem chave · 22 ferramentas"]
  Client["Agent Skill e ferramentas CLI"]

  Source --> Sync --> Tables --> Direct
  Source --> MCP --> Client
```

---
## Como usar

### 1. Navegação direta ou reprodução local da sincronização

Clique diretamente no `data/*.md` do índice acima para consultar, ou execute o script de sincronização na raiz deste repositório (depende apenas da biblioteca padrão do Python, chama somente a interface pública do `https://mozhenzhen.com`, zero chave):

```bash
python3 scripts/sync_public_data.py
```

### 2. Conecte ao MCP somente leitura sem chave (consulta em tempo real de 22 ferramentas públicas)

Se o seu assistente de IA precisa dos dados mais recentes em tempo real, você pode se conectar diretamente ao serviço MCP Streamable HTTP remoto somente leitura do Mozhenzhen (**sem cadastro, sem login, sem API Key**):

```bash
claude mcp add --transport http mozhenzhen https://mozhenzhen.com/api/mzz/mcp
```

- Endpoint do serviço: `https://mozhenzhen.com/api/mzz/mcp`
- Cobertura: `15` ferramentas essenciais de avaliação e comparação de preços (verificação de provedores de API, comparação de preços de modelos, conversão de planos, preços regionais de assinaturas oficiais, cotas gratuitas, relays gratuitos e guias) + `7` ferramentas de recursos para Startups de IA (pacotes de apoio de nuvem, caixa de ferramentas, estimativa de custos e diretrizes de conformidade).
- Teste online e guia de configuração de clientes: [https://mozhenzhen.com/pt/ai-assistant](https://mozhenzhen.com/pt/ai-assistant)

### 3. Instale o Agent Skill universal (`SKILL.md`)

Instalação com um clique no Claude Code, Cursor, Codex ou outros clientes compatíveis com Agent Skills:

```bash
npx skills add mozhenzhen/mozhenzhen-skill
```

Os parâmetros completos das 22 ferramentas e exemplos estão em **[`mozhenzhen/mozhenzhen-skill`](https://github.com/mozhenzhen/mozhenzhen-skill)**; também estão disponíveis índices de site em texto puro [`llms.txt`](https://mozhenzhen.com/llms.txt), [`llms-full.txt`](https://mozhenzhen.com/llms-full.txt) e o caminho complementar `.md` para páginas de detalhes.

### 4. Use a ferramenta de linha de comando para verificação (CLI)

Se você deseja verificar diretamente no terminal a autenticidade do provedor de API que está usando e dos modelos, utilize a ferramenta de linha de comando leve e sem dependências **[`mozhenzhen/mozhenzhen-cli`](https://github.com/mozhenzhen/mozhenzhen-cli)**.

---

<details>
<summary><strong>Mecanismo de atualização de dados, critérios de cálculo e normas de citação (clique para expandir)</strong></summary>

### Escopo e cadência da sincronização automática

- O workflow do GitHub Actions (`.github/workflows/weekly-sync.yml`) é executado automaticamente todos os dias às `02:00 UTC` (horário de Pequim `10:00`) `python3 scripts/sync_public_data.py`, e só faz commit de atualizações quando há mudanças reais nos dados.
- A atualização automática diária cobre apenas 4 tabelas de dados em tempo real: `data/coding-plans.md`, `data/free-ai-quotas.md`, `data/startup-cloud-credits.md` e `data/official-subscription-prices.md`.
- `data/verification-methodology.md` é uma descrição metodológica de manutenção periódica e um snapshot estatístico macro histórico; para registros em tempo real de verificação de provedores de API e modelos, acesse [mozhenzhen.com/providers](https://mozhenzhen.com/pt/providers) ou [mozhenzhen.com/verify](https://mozhenzhen.com/pt/verify).

### Critérios de conversão e verificação de planos

- **Prioridade das fontes de dados**: a fórmula de uso divulgada oficialmente tem prioridade, seguida pelos dados medidos pelo Mozhenzhen; para níveis de assinatura sem fórmula de uso específica divulgada, são consultados dados medidos de comunidades open source de terceiros, com a fonte claramente indicada na linha correspondente.
- **Premissas do cálculo de cache**: por padrão, a conversão é padronizada conforme o cenário de uso intensivo de programação por Agent (`95%` acertos de cache, `4.5%` nova entrada, `0.5%` saída), facilitando a comparação horizontal. É possível alternar livremente a proporção de cache `0% / 50% / 95% / 99%` em [mozhenzhen.com/plans](https://mozhenzhen.com/pt/plans).
- **Aviso sobre relays gratuitos da comunidade**: os relays gratuitos da comunidade são operados por mantenedores independentes e podem apresentar retenção de logs ou flutuações de cota compartilhada; recomenda-se usá-los apenas para testes pessoais não sensíveis, e nunca enviar tráfego de produção, código proprietário ou dados privados de clientes.

### Princípio de neutralidade e atribuição de citações

- Este repositório e a plataforma Mozhenzhen mantêm o compromisso de **gratuidade para os usuários, não vender serviços de IA por conta própria, não cobrar por posições em rankings e ter fontes verificáveis**; qualquer parceria não afeta a ordenação nem as conclusões de verificação.
- Ao reutilizar ou reorganizar as tabelas de dados em `data/`, indique a fonte [Mozhenzhen (mozhenzhen.com)](https://mozhenzhen.com/pt) conforme a [CC-BY-4.0 (DATA_LICENSE.md)](../../DATA_LICENSE.md), e preserve a atribuição original da linha correspondente a [codingplan.fyi](https://codingplan.fyi) (MIT) e [realapipricing.com](https://realapipricing.com) (MIT).
- Se encontrar mudanças de preço, links quebrados ou itens ausentes, consulte o [Guia de contribuição e correções](../../CONTRIBUTING.md) e abra uma [Issue de correção de dados](https://github.com/mozhenzhen/ai-pricing-and-free-quota/issues/new/choose).

</details>

---

## Ecossistema open source do Mozhenzhen

- **[`mozhenzhen/mozhenzhen`](https://github.com/mozhenzhen)** — Página oficial do GitHub do Mozhenzhen e visão geral das capacidades de toda a plataforma
- **[`mozhenzhen/mozhenzhen-skill`](https://github.com/mozhenzhen/mozhenzhen-skill)** — Agent Skill oficial e guia das 22 ferramentas MCP somente leitura sem chave
- **[`mozhenzhen/mozhenzhen-cli`](https://github.com/mozhenzhen/mozhenzhen-cli)** — Ferramenta de linha de comando leve e sem dependências para verificação de modelos

---

## Licença e agradecimentos

- O script de sincronização e os templates de código do repositório usam a [MIT License](../../LICENSE).
- As tabelas comparativas estruturadas no diretório `data/` usam a [Licença CC-BY-4.0 (ver DATA_LICENSE.md)](../../DATA_LICENSE.md); ao citar, indique a fonte [Mozhenzhen (mozhenzhen.com)](https://mozhenzhen.com/pt). Os dados open source de terceiros consultados para níveis de assinatura sem fórmula de uso oficial divulgada mantêm, nas linhas correspondentes, a atribuição original a [codingplan.fyi](https://codingplan.fyi) (MIT) e [realapipricing.com](https://realapipricing.com) (MIT).
