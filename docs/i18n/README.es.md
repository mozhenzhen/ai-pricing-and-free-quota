<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/hero-intl-dark.png" />
    <source media="(prefers-color-scheme: light)" srcset="../../assets/hero-intl-light.png" />
    <img alt="Mozhenzhen — Repositorio de datos públicos sobre comparación de planes de programación con IA, cuotas gratuitas y apoyo en la nube" src="../../assets/hero-intl-light.png" width="100%" />
  </picture>
</div>

<h3 align="center">Repositorio público de datos de comparación de planes de programación con IA, cuotas gratuitas oficiales, apoyo en la nube para startups y verificación de modelos, sincronizado automáticamente cada día</h3>

<!-- mzz:lang-switcher:start -->
<p align="center">
  <a href="../../README.md">简体中文</a> ·
  <a href="README.zh-hant.md">繁體中文</a> ·
  <a href="README.en.md">English</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <strong>Español</strong> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.pt.md">Português</a> ·
  <a href="README.ru.md">Русский</a> ·
  <a href="README.vi.md">Tiếng Việt</a> ·
  <a href="README.th.md">ไทย</a> ·
  <a href="README.id.md">Bahasa Indonesia</a>
</p>
<!-- mzz:lang-switcher:end -->

<p align="center">
  <a href="https://mozhenzhen.com/es"><img src="https://img.shields.io/static/v1?label=Website&message=mozhenzhen.com&style=flat-square&labelColor=1f2129&color=ffcc32" alt="Sitio web oficial de Mozhenzhen" /></a>
  <a href="https://github.com/mozhenzhen/ai-pricing-and-free-quota/actions/workflows/weekly-sync.yml"><img src="https://img.shields.io/github/actions/workflow/status/mozhenzhen/ai-pricing-and-free-quota/weekly-sync.yml?branch=main&label=Daily%20Sync&style=flat-square&labelColor=1f2129&color=0f7a49" alt="Estado de sincronización automática diaria" /></a>
  <a href="../../DATA_LICENSE.md"><img src="https://img.shields.io/static/v1?label=Data%20License&message=CC-BY-4.0&style=flat-square&labelColor=1f2129&color=0f7a49" alt="Licencia de datos CC-BY-4.0" /></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/static/v1?label=Code%20License&message=MIT&style=flat-square&labelColor=1f2129&color=4b4f57" alt="Licencia de código MIT" /></a>
  <a href="https://mozhenzhen.com/es"><img src="https://img.shields.io/static/v1?label=Languages&message=13&style=flat-square&labelColor=1f2129&color=4b4f57" alt="Compatible con 13 idiomas" /></a>
</p>

<p align="center">
  <a href="https://mozhenzhen.com/es">Sitio oficial mozhenzhen.com</a> ·
  <a href="https://github.com/mozhenzhen">Perfil de GitHub</a> ·
  <a href="https://github.com/mozhenzhen/ai-pricing-and-free-quota">Repositorio público de datos de comparación</a> ·
  <a href="https://github.com/mozhenzhen/mozhenzhen-skill">Agent Skill y MCP</a> ·
  <a href="https://github.com/mozhenzhen/mozhenzhen-cli">CLI de verificación por línea de comandos</a>
</p>

> **Gratis para los usuarios · No vendemos servicios de IA · El ranking no se paga · Fuentes verificables.**
> Los precios de los planes de programación con IA, las actividades gratuitas oficiales, los créditos de nube para startups de grandes proveedores y la situación de los Proveedores API terceros cambian cada día. Mirar solo el precio mensual hace que sea fácil pasar por alto costes reales como «la lectura de caché no tiene descuento», «diferencias de precio oficial entre regiones» o la identidad del modelo que no coincide. Este repositorio lo mantiene [Mozhenzhen](https://mozhenzhen.com/es) y sincroniza a diario tablas de datos Markdown desidentificadas desde interfaces públicas de Internet, para que los desarrolladores puedan consultarlas directamente y los asistentes de IA puedan citarlas de forma estable.

---

## Vista general del catálogo de datos

[Tablas actualizadas a diario](https://github.com/mozhenzhen/ai-pricing-and-free-quota/tree/main/data)

| Archivo de datos | Datos al · 2026-12-23 | Frecuencia de sincronización | Página interactiva del sitio oficial |
| --- | --- | --- | --- |
| **[Tabla comparativa de planes de programación con IA y Token Plan](../../data/coding-plans.md)** | `143` planes personales a la venta (cubriendo `46` fabricantes), convertidos de forma uniforme a Tokens disponibles al mes y múltiplos del precio oficial equivalente según un escenario de escritura de código con 95% de caché de Prompt, marcando claramente «la caché no ahorra dinero» y descuentos nocturnos | Sincronización diaria (10:00 UTC+8) | [Comparación de planes](https://mozhenzhen.com/es/plans) |
| **[Lista de cuotas gratuitas oficiales de IA y relays gratuitos](../../data/free-ai-quotas.md)** | `124` cuotas gratuitas oficiales de IA (incluye renovación diaria, mensual/estudiantes, créditos de bienvenida y actividades por tiempo limitado, de las cuales `61` incluyen API gratuita) + `27` bonificaciones para miembros + `103` relays gratuitos comunitarios activos | Sincronización diaria (10:00 UTC+8) | [Recompensas diarias de IA](https://mozhenzhen.com/es/wool) · [Lista de relays gratuitos](https://mozhenzhen.com/es/free-relays) |
| **[Paquetes de apoyo para startups de IA y computación en la nube (sin equity)](../../data/startup-cloud-credits.md)** | `30` créditos para startups de IA/computación en la nube sin equity, verificados en los sitios oficiales (`22` globales/expansión internacional + `8` nacionales; `23` admiten solicitud directa de equipos autofinanciados sin financiación) | Sincronización diaria (10:00 UTC+8) | [Apoyo para startups de IA](https://mozhenzhen.com/es/startup) |
| **[Comparación de precios oficiales de suscripciones por región en todo el mundo](../../data/official-subscription-prices.md)** | `1,900+` precios regionales de suscripciones oficiales (verificados `1,933`, cubriendo `26` productos de IA principales / `162` países y regiones, incluidos canales del sitio oficial, App Store y Google Play) | Sincronización diaria (10:00 UTC+8) | [Comparación de suscripciones oficiales](https://mozhenzhen.com/es/ai-accounts/official-prices) |
| **[Métodos de verificación de modelos de Proveedores API y estadísticas públicas](../../data/verification-methodology.md)** | Explica el criterio de muestreo independiente de múltiples rondas basado en muestras de referencia oficiales, los datos macro de verificación de periodos históricos y la lista de autocomprobación de 4 pasos antes de comprar | Actualización periódica | [Verificación de modelos](https://mozhenzhen.com/es/verify) |

---

## Vista general de páginas interactivas de comparación

<div align="center">
  <a href="https://mozhenzhen.com/es/plans">
    <img src="../../assets/preview-plans.png" alt="Vista previa de la página interactiva de comparación de planes de programación con IA de Mozhenzhen" width="100%" />
  </a>
  <p><em>Página de comparación de planes de Mozhenzhen (mozhenzhen.com/plans) — permite personalizar el uso mensual y la conversión en tiempo real con tasas de acierto de caché de 0% / 50% / 95% / 99%</em></p>
</div>

---

## Puntos clave para la selección

| Dimensión | Por qué conviene consultar antes de comprar | Datos y herramientas interactivas correspondientes |
| --- | --- | --- |
| **Diferencia de conversión de caché** | Los asistentes de programación como Claude Code, Codex, Cursor y Cline suelen alcanzar tasas de acierto de caché del 90%–99% en contextos largos; entre planes que cobran la lectura de caché a precio completo y los que la facturan con descuento, la diferencia de cantidad realmente disponible al mismo precio puede superar diez veces | [`data/coding-plans.md`](../../data/coding-plans.md) · [Calculadora de comparación de planes](https://mozhenzhen.com/es/plans) |
| **Depuración de cuotas gratuitas** | La sincronización diaria elimina automáticamente las actividades caducadas, distingue entre API invocable y solo interfaz web, y enumera los relays gratuitos comunitarios activos (solo para pruebas personales no sensibles) | [`data/free-ai-quotas.md`](../../data/free-ai-quotas.md) · [Recompensas diarias de IA](https://mozhenzhen.com/es/wool) |
| **Presupuesto de computación para startups** | Distingue entre «admite solicitud directa de equipos autofinanciados sin financiación» y «requiere código de referencia/incubadora», para que desarrolladores independientes y equipos en etapa temprana calculen junto con los gastos en efectivo del primer año | [`data/startup-cloud-credits.md`](../../data/startup-cloud-credits.md) · [Calculadora de costes del primer año](https://mozhenzhen.com/es/startup/calculator) |
| **Precio oficial por región y verificación** | La misma suscripción oficial de IA presenta diferencias de precio evidentes entre distintos países y regiones y canales de tiendas; antes de usar un Proveedor API tercero, se recomienda combinar los informes públicos históricos con una prueba real de bajo importe para verificar el modelo | [`data/official-subscription-prices.md`](../../data/official-subscription-prices.md) · [`data/verification-methodology.md`](../../data/verification-methodology.md) |

---

## Arquitectura de sincronización y uso de datos

```mermaid
flowchart LR
  Source["API pública de Mozhenzhen · mozhenzhen.com"]
  Sync["Sincronización diaria con GitHub Actions · sync_public_data.py"]
  Tables["Instantánea de datos Markdown · data/*.md"]
  Direct["Lectura directa para desarrolladores / reproducción local"]
  MCP["MCP de solo lectura sin clave · 22 herramientas"]
  Client["Skills de agente y herramientas CLI"]

  Source --> Sync --> Tables --> Direct
  Source --> MCP --> Client
```

---
## Cómo usar

### 1. Explorar directamente o reproducir la sincronización en local

Consulta directamente haciendo clic en `data/*.md` en el índice superior, o ejecuta el script de sincronización en la raíz de este repositorio (solo requiere la biblioteca estándar de Python, únicamente llama a la interfaz pública de `https://mozhenzhen.com`, sin claves):

```bash
python3 scripts/sync_public_data.py
```

### 2. Conectar el MCP de solo lectura sin clave (consulta en tiempo real de 22 herramientas públicas)

Si tu Asistente de IA necesita los datos más recientes en tiempo real, puedes conectarte directamente al servicio MCP remoto de solo lectura Streamable HTTP de Mozhenzhen (**sin registro, sin inicio de sesión, sin API Key**):

```bash
claude mcp add --transport http mozhenzhen https://mozhenzhen.com/api/mzz/mcp
```

- Endpoint del servicio: `https://mozhenzhen.com/api/mzz/mcp`
- Cobertura: `15` herramientas principales de evaluación y comparación de precios (verificación de Proveedores API, comparación de precios de modelos, conversión de planes, precios regionales de Suscripciones oficiales, cuotas gratuitas, Relays gratuitos y guías) + `7` herramientas de recursos para Startups IA (paquetes de apoyo en la nube, caja de herramientas, estimación de costes y orientación de cumplimiento).
- Guía de prueba en línea y configuración del cliente: [https://mozhenzhen.com/es/ai-assistant](https://mozhenzhen.com/es/ai-assistant)

### 3. Instalar el Agent Skill universal (`SKILL.md`)

Instalación con un clic en Claude Code, Cursor, Codex u otros clientes compatibles con Agent Skills:

```bash
npx skills add mozhenzhen/mozhenzhen-skill
```

Consulta los parámetros y ejemplos completos de las 22 herramientas en **[`mozhenzhen/mozhenzhen-skill`](https://github.com/mozhenzhen/mozhenzhen-skill)**; además se ofrecen índices del sitio en texto plano [`llms.txt`](https://mozhenzhen.com/llms.txt), [`llms-full.txt`](https://mozhenzhen.com/llms-full.txt) y rutas complementarias `.md` de las páginas de detalle.

### 4. Usar la herramienta de línea de comandos para la verificación de modelos (CLI)

Si deseas verificar directamente en la terminal la autenticidad de los Proveedores API y modelos que estás usando, utiliza la herramienta de línea de comandos ligera y sin dependencias **[`mozhenzhen/mozhenzhen-cli`](https://github.com/mozhenzhen/mozhenzhen-cli)**.

---

<details>
<summary><strong>Mecanismo de actualización de datos, criterios de cálculo y normas de citación (clic para expandir)</strong></summary>

### Alcance y frecuencia de la sincronización automática

- El flujo de trabajo de GitHub Actions (`.github/workflows/weekly-sync.yml`) se ejecuta automáticamente `python3 scripts/sync_public_data.py` cada día a las `02:00 UTC` (hora de Pekín: `10:00`) y solo confirma actualizaciones cuando se producen cambios reales en los datos.
- La actualización automática diaria solo cubre 4 tablas de datos en tiempo real: `data/coding-plans.md`, `data/free-ai-quotas.md`, `data/startup-cloud-credits.md` y `data/official-subscription-prices.md`.
- `data/verification-methodology.md` es una nota metodológica de mantenimiento periódico y una instantánea histórica de estadísticas macroeconómicas; para consultar los registros en tiempo real de Proveedores API y Verificación de modelos, visita [mozhenzhen.com/providers](https://mozhenzhen.com/es/providers) o [mozhenzhen.com/verify](https://mozhenzhen.com/es/verify).

### Criterios de conversión y verificación de planes

- **Prioridad de las fuentes de datos**: se da prioridad a las fórmulas de uso publicadas oficialmente y, en segundo lugar, a los datos de pruebas propias de Mozhenzhen; para los niveles de suscripción que no publican una fórmula de uso concreta, se toman como referencia los datos de pruebas reales de la comunidad de código abierto de terceros, indicando claramente la fuente en la fila correspondiente.
- **Premisa de cálculo de caché**: por defecto se realiza una conversión unificada según el escenario de alta frecuencia de programación con Agentes (`95%` de aciertos de caché, `4.5%` de entrada nueva, `0.5%` de salida) para facilitar la comparación horizontal. Puedes cambiar libremente el porcentaje de caché `0% / 50% / 95% / 99%` en [mozhenzhen.com/plans](https://mozhenzhen.com/es/plans).
- **Advertencia sobre los Relays gratuitos comunitarios**: los Relays gratuitos comunitarios están gestionados por mantenedores independientes, pueden presentar retención de registros o fluctuaciones en la cuota compartida; se recomienda usarlos únicamente para pruebas personales no sensibles y nunca enviar tráfico de producción, código propietario ni datos privados de clientes.

### Principios de neutralidad y atribución de citas

- Este repositorio y la plataforma Mozhenzhen mantienen el principio de **gratuidad para los usuarios, no vender servicios de IA, no cobrar por posicionamiento y fuentes verificables**; cualquier colaboración no afecta al orden ni a las conclusiones de Verificación de modelos.
- Al reutilizar o reorganizar las tablas de datos bajo `data/`, indica la fuente [Mozhenzhen (mozhenzhen.com)](https://mozhenzhen.com/es) conforme a la [licencia CC-BY-4.0 (DATA_LICENSE.md)](../../DATA_LICENSE.md) y conserva la atribución original de [codingplan.fyi](https://codingplan.fyi) (MIT) y [realapipricing.com](https://realapipricing.com) (MIT) en las filas correspondientes.
- Si detectas cambios de precio, enlaces no disponibles o elementos omitidos, te invitamos a leer la [guía de contribución y corrección de errores](../../CONTRIBUTING.md) y a enviar un [Issue de corrección de datos](https://github.com/mozhenzhen/ai-pricing-and-free-quota/issues/new/choose).

</details>

---

## Ecosistema de código abierto de Mozhenzhen

- **[`mozhenzhen/mozhenzhen`](https://github.com/mozhenzhen)** — Página oficial de GitHub de Mozhenzhen y visión general de las capacidades de toda la plataforma
- **[`mozhenzhen/mozhenzhen-skill`](https://github.com/mozhenzhen/mozhenzhen-skill)** — Guía oficial del Agent Skill y de las 22 herramientas MCP de solo lectura sin clave
- **[`mozhenzhen/mozhenzhen-cli`](https://github.com/mozhenzhen/mozhenzhen-cli)** — Herramienta ligera de línea de comandos sin dependencias para la Verificación de modelos

---

## Licencia y agradecimientos

- El script de sincronización y la plantilla de código del repositorio utilizan la [MIT License](../../LICENSE).
- Las tablas comparativas estructuradas del directorio `data/` utilizan la [licencia CC-BY-4.0 (consulta DATA_LICENSE.md)](../../DATA_LICENSE.md); al citarlas, indica la fuente [Mozhenzhen (mozhenzhen.com)](https://mozhenzhen.com/es). Los datos de código abierto de terceros tomados como referencia para los niveles de suscripción que no publican una fórmula de uso oficial conservan la atribución original de [codingplan.fyi](https://codingplan.fyi) (MIT) y [realapipricing.com](https://realapipricing.com) (MIT) en las filas correspondientes.
