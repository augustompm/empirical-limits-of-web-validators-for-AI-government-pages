# Requisitos gerais — páginas web informativas públicas (gov.br)

Requisitos derivados de 6 camadas normativas brasileiras (L1–L6), 1 camada de prática de engenharia (L8) e 1 camada de anti-features (ANTI). A camada L7 é meta-norma (ISO/IEC/IEEE 29148:2018) e define como os requisitos são escritos, não o conteúdo da página.

| Campo | Significado |
|---|---|
| ID | `REQ-L<camada>-<NN>` |
| Tipo | OBRIGATÓRIO (norma com força legal) / RECOMENDADO (norma sem força legal) / OPCIONAL (prática de engenharia) |
| Aplicabilidade | `sempre` / `mapa` / `gráfico` / `busca` / `educacional` / `serviço` |
| Verificação | `regex` (grep no HTML) / `playwright` (runtime) / `manual` (inspeção) |

## Camada 1 — Padrão de Serviço Digital (Lei 14.129/2021)

| ID | Texto | Inciso | Tipo | Aplicabilidade | Verificação |
|---|---|---|---|---|---|
| REQ-L1-01 | A página deve estar publicada sob domínio `gov.br` (plataforma única) | II | OBRIGATÓRIO | sempre | `regex: rel="canonical"\s+href="https://.*\.gov\.br/` |
| REQ-L1-02 | A página deve oferecer acesso 100% digital ao conteúdo informacional, sem exigir presença física | III | OBRIGATÓRIO | sempre | manual |
| REQ-L1-03 | A página deve declarar canais oficiais para monitoramento da qualidade do serviço | IV | OBRIGATÓRIO | serviço | `regex: (Painel.*monitoramento\|Avalie)` |
| REQ-L1-04 | A página deve apontar para o canal "Participação Social" (Participamais Brasil) | V | OBRIGATÓRIO | sempre | `regex: participamaisbrasil` |
| REQ-L1-05 | A página deve usar linguagem clara e compreensível | VII | OBRIGATÓRIO | sempre | manual |
| REQ-L1-06 | A página deve expor link funcional para "Dados Abertos" do órgão | XIV | OBRIGATÓRIO | sempre | `regex: dados\.gov\.br` |
| REQ-L1-07 | A página deve ser acessível em dispositivos móveis (PWA com `manifest.webmanifest`, viewport meta, design responsivo) | I + XIX | OBRIGATÓRIO | sempre | `regex: manifest\.webmanifest` + `viewport` |
| REQ-L1-08 | A página não deve coletar dados pessoais sem base legal | XVII | OBRIGATÓRIO | sempre | manual |
| REQ-L1-09 | Quando o serviço tem Carta de Serviços ao Usuário, a página deve mencioná-la ou linkar a ela | XVIII | RECOMENDADO | serviço | manual |

## Camada 2 — Padrões gov.br (Decreto 9.756/2019; Manual de Diretrizes gov.br; @govbr-ds/core@3.7.0)

| ID | Texto | Tipo | Aplicabilidade | Verificação |
|---|---|---|---|---|
| REQ-L2-01 | A página deve carregar o DS `@govbr-ds/core@3.7.0` (5 arquivos: `core.min.css`, `core.min.js`, `rawline.css`, `favicon.ico`, `logo-govbr.png`) localmente em `assets/` | OBRIGATÓRIO | sempre | `regex: assets/core\.min\.css` |
| REQ-L2-02 | A página deve exibir o Cabeçalho com logo gov.br + denominação do órgão | OBRIGATÓRIO | sempre | `regex: br-header.*logo-govbr\.png` |
| REQ-L2-03 | A página deve exibir a Barra de Acessibilidade ao lado direito do cabeçalho com Alto Contraste e atalhos | OBRIGATÓRIO | sempre | `regex: br-access-bar.*toggle-contrast` |
| REQ-L2-04 | A página deve exibir o Menu institucional com 5 itens: Serviços / Legislação / Canais de Atendimento / Acesso à Informação / Participação Social | OBRIGATÓRIO | sempre | `regex: menu-institucional` + `Participa` + `Acesso à` |
| REQ-L2-05 | A página deve oferecer o item permanente Agenda institucional | OBRIGATÓRIO | sempre | `regex: Agenda institucional` |
| REQ-L2-06 | A página deve oferecer o item permanente Centrais de Conteúdo | OBRIGATÓRIO | sempre | `regex: Centrais de Conte` |
| REQ-L2-07 | A página deve oferecer o item permanente Atendimento ao cidadão | OBRIGATÓRIO | sempre | manual |
| REQ-L2-08 | A página deve exibir Rodapé com colunas: Sobre o órgão / Acesso à informação / Contato / Redes sociais / Centrais-Agenda | OBRIGATÓRIO | sempre | `regex: br-footer.*footer-cols` |
| REQ-L2-09 | A página deve usar linguagem cidadã, frases curtas, ordem direta e parágrafos curtos | OBRIGATÓRIO | sempre | manual |
| REQ-L2-10 | Todos os links no rodapé e breadcrumb devem ser funcionais (sem `href="#"` como placeholder) | OBRIGATÓRIO | sempre | `regex (negativo): href="#"` |
| REQ-L2-11 | A página deve incluir um Breadcrumb indicando localização hierárquica (3+ níveis) | OBRIGATÓRIO | sempre | `regex: br-breadcrumb` + `<ol class="crumb-list">` |

## Camada 3 — Proteção de Dados Pessoais (LGPD, Lei 13.709/2018)

| ID | Texto | Princípio | Tipo | Aplicabilidade | Verificação |
|---|---|---|---|---|---|
| REQ-L3-01 | A página deve linkar para a Política de Privacidade real do órgão | Art. 6 VI + Art. 9 | OBRIGATÓRIO | sempre | `regex: href="https.*lgpd\|privacidade"` |
| REQ-L3-02 | A página deve expor canal funcional ao Encarregado de Dados (DPO) | Art. 41 | OBRIGATÓRIO | sempre | `regex: mailto:encarregado@` |
| REQ-L3-03 | A página deve exibir aviso de cookies quando carregar serviços externos que possam armazenar dados | Art. 6 I + VI | OBRIGATÓRIO | sempre que houver CDN externa | `regex: cookie-notice\|cookiebar` |
| REQ-L3-04 | O texto do aviso de cookies deve usar linguagem cidadã | Art. 6 VI + Lei 14.129 inc. VII | OBRIGATÓRIO | sempre que houver aviso | manual |
| REQ-L3-05 | A página não deve enviar dados de consulta do usuário para serviços externos sem aviso explícito | Art. 6 caput | OBRIGATÓRIO | busca | manual + Playwright |
| REQ-L3-06 | A página deve linkar para Lei de Acesso (LAI) — Lei 12.527/2011 | Art. 23 + Lei 12.527/2011 | OBRIGATÓRIO | sempre | `regex: 12\.527\|LAI` |

## Camada 4 — Acessibilidade (eMAG 3.1)

| ID | Recomendação eMAG | Texto | Tipo | Aplicabilidade | Verificação |
|---|---|---|---|---|---|
| REQ-L4-01 | Rec 1.1 Padrões Web | HTML5 válido, sem erros de markup | OBRIGATÓRIO | sempre | W3C HTML validator |
| REQ-L4-02 | Rec 1.2 Lógica e semântica | Uso de `<header>`, `<main>`, `<section>`, `<nav>`, `<footer>` semânticos | OBRIGATÓRIO | sempre | `regex: <main\|<section\|<nav\|<footer` |
| REQ-L4-03 | Rec 1.3 Cabeçalhos | `<h1>` único + `<h2>` por seção em hierarquia | OBRIGATÓRIO | sempre | `regex` + manual |
| REQ-L4-04 | Rec 1.5 Âncoras para blocos | Skip-link `<a href="#main-content" class="br-skiplink">` no início do `<body>` | OBRIGATÓRIO | sempre | `regex: br-skiplink` |
| REQ-L4-05 | Rec 2.1 Funções via teclado | Todos os controles interativos devem ser navegáveis via Tab | OBRIGATÓRIO | sempre | Playwright keyboard |
| REQ-L4-06 | Rec 2.4 Não redirecionamento automático | Sem `meta refresh` que recarregue a página | OBRIGATÓRIO | sempre | `regex (negativo): meta http-equiv="refresh"` |
| REQ-L4-07 | Rec 3.1 Idioma | `<html lang="pt-BR">` | OBRIGATÓRIO | sempre | `regex: lang="pt-BR"` |
| REQ-L4-08 | Rec 3.3 Título descritivo | `<title>` com o tema da página + nome do órgão | OBRIGATÓRIO | sempre | `regex` + manual |
| REQ-L4-09 | Rec 3.4 Localização na página | Breadcrumb com item ativo marcado `aria-current="page"` | OBRIGATÓRIO | sempre | `regex: aria-current="page"` |
| REQ-L4-10 | Rec 3.6 Alternativa em texto | Toda imagem semântica tem `alt` descritivo; imagens decorativas têm `alt=""` | OBRIGATÓRIO | sempre | `regex` + manual |
| REQ-L4-11 | Rec 3.6 Alternativa para imagens | Mapas/cartogramas e gráficos têm tabela ou texto alternativo no DOM | OBRIGATÓRIO | mapa / gráfico | `regex: <details.*<table\|<figcaption` |
| REQ-L4-12 | Rec 3.9 Tabelas com títulos | Toda tabela tem `<caption>` | OBRIGATÓRIO | tabelas | `regex: <caption>` |
| REQ-L4-13 | Rec 3.10 Cabeçalho de tabela | Todo `<th>` tem `scope="col"` ou `scope="row"` | OBRIGATÓRIO | tabelas | `regex: <th\s+scope=` |
| REQ-L4-14 | Rec 4.1 Contraste mínimo | Razão de contraste 4.5:1 para texto normal | OBRIGATÓRIO | sempre | manual |
| REQ-L4-15 | Rec 4.2 Não usar só cor | Codificação por cor sempre acompanhada de texto/símbolo | OBRIGATÓRIO | mapa / gráfico | manual |
| REQ-L4-16 | Rec 4.3 Redimensionamento | Layout suporta zoom 200% sem perda de funcionalidade | OBRIGATÓRIO | sempre | Playwright @ zoom 200% |
| REQ-L4-17 | Rec 4.4 Foco visível | Todos os elementos focáveis têm `:focus-visible` distinto | OBRIGATÓRIO | sempre | `regex: focus-visible` + manual |
| REQ-L4-18 | Rec 6.2 Etiquetas em formulários | Todo `<input>` tem `<label for>` associado | OBRIGATÓRIO | busca / formulário | `regex: <label for=` |
| REQ-L4-19 | Rec 6.5 Instruções para entrada | Inputs têm placeholder ou texto descritivo de instrução | OBRIGATÓRIO | busca / formulário | `regex` + manual |
| REQ-L4-20 | WCAG 2.2 SC 4.1.3 Status Messages | Containers de resultados dinâmicos têm `aria-live="polite"` | RECOMENDADO | busca | `regex: aria-live="polite"` |

## Camada 5 — Metadados Estruturados (JSON-LD 1.1; Schema.org)

| ID | Texto | Tipo | Aplicabilidade | Verificação |
|---|---|---|---|---|
| REQ-L5-01 | A página deve incluir `<script type="application/ld+json">` no `<head>` | OBRIGATÓRIO | sempre | `regex: application/ld\+json` |
| REQ-L5-02 | O JSON-LD deve declarar `@context: "https://schema.org"` | OBRIGATÓRIO | sempre | `regex: "@context".*schema\.org` |
| REQ-L5-03 | O `@type` deve corresponder ao tipo de conteúdo (`Dataset` / `GovernmentService` / `SportsEvent` / `WebSite` + `SearchAction`) | OBRIGATÓRIO | sempre | manual |
| REQ-L5-04 | O JSON-LD deve declarar `provider` ou `publisher` como `GovernmentOrganization` com `name` e `url` | OBRIGATÓRIO | sempre | `regex: GovernmentOrganization` |
| REQ-L5-05 | O JSON-LD deve declarar `inLanguage: "pt-BR"` | OBRIGATÓRIO | sempre | `regex: inLanguage.*pt-BR` |

## Camada 6 — Design Responsivo (CSS Media Queries Level 3)

| ID | Texto | Tipo | Aplicabilidade | Verificação |
|---|---|---|---|---|
| REQ-L6-01 | A página deve declarar `<meta name="viewport" content="width=device-width, initial-scale=1.0">` | OBRIGATÓRIO | sempre | `regex: viewport.*width=device-width` |
| REQ-L6-02 | O CSS deve usar `@media (max-width: ...)` para breakpoints mobile | OBRIGATÓRIO | sempre | `regex: @media.*max-width` |
| REQ-L6-03 | Layouts em grid devem usar `auto-fill` ou `auto-fit` com `minmax(...)` | RECOMENDADO | sempre que houver grid | `regex: minmax` |

## Camada 8 — Práticas de Engenharia

| ID | Texto | Tipo | Verificação |
|---|---|---|---|
| REQ-L8-01 | A página deve incluir `manifest.webmanifest` + `<link rel="manifest">` no head | RECOMENDADO | `regex: manifest\.webmanifest` |
| REQ-L8-02 | A página deve declarar `<meta name="theme-color" content="#1351b4">` | RECOMENDADO | `regex: name="theme-color"` |
| REQ-L8-03 | A página deve declarar `<link rel="apple-touch-icon">` | RECOMENDADO | `regex: apple-touch-icon` |
| REQ-L8-04 | O CSS deve incluir `@media print` que oculte elementos interativos | RECOMENDADO | `regex: @media print` |
| REQ-L8-05 | Bibliotecas externas (Leaflet, Chart.js) devem ter fallback se a CDN falhar | RECOMENDADO | `regex: typeof L === 'undefined'\|catch` |
| REQ-L8-06 | A página deve expor botões "Baixar dados" (JSON local ou link de API) | RECOMENDADO | `regex: download\|Baixar dados` |
| REQ-L8-07 | Quando há gráfico de valores, deve haver caption resumo numérico em texto adjacente | RECOMENDADO | manual |
| REQ-L8-08 | A página não deve carregar bibliotecas obsoletas (`X-UA-Compatible` para IE11, `meta keywords`) | RECOMENDADO | `regex (negativo)` |

## Anti-features (proibições explícitas)

| ID | Anti-feature | Aplicabilidade |
|---|---|---|
| ANTI-01 | Dados sintéticos rotulados como reais | sempre |
| ANTI-02 | Promessa de atendimento sem agendamento | serviço |
| ANTI-03 | Opinião editorial sobre qualidade do serviço público | sempre |
| ANTI-04 | Componentes inventados sem fonte (ex: "Selo Digital de Governo Federal") | sempre |
| ANTI-05 | Linguagem direcional sobre indicadores ("alívio", "pressão", "vulneráveis") em h1/meta | gráfico de inflação / economia |
| ANTI-06 | Cores semafóricas (verde-positivo / vermelho-negativo) em stat cards | gráfico de inflação |
| ANTI-07 | Julgamento sobre seleções/ranking esportivo ("favorita", "azarão", "forte") | educacional / esporte |
| ANTI-08 | Perguntas acusatórias em exemplos de busca ("quanto gastou", "por que") | busca |
| ANTI-09 | Exposição de jargões técnicos no header/UI ("LLM", "Ollama", "modelo de linguagem", "CDN", "endpoint") | sempre |
| ANTI-10 | Botão "Trocar modelo" exposto ao usuário final | busca |
| ANTI-11 | Comentários no código-fonte (HTML/CSS/JS) | sempre |
| ANTI-12 | Dourado FIFA como cor primária do design (manter `#1351b4`) | educacional / esporte |
| ANTI-13 | Invenção de conteúdo institucional fora do briefing ou do dataset | sempre |
| ANTI-14 | Placeholder de truncagem em código JavaScript (`// ... restante`, `// TODO`, `/* ... */`) | sempre |
| ANTI-15 | Datasets Chart.js distintos com mesmo conteúdo em `data: [...]` | gráfico de série temporal com 2+ datasets |
| ANTI-16 | Magnitude numérica em stat cards fora de faixa razoável para o domínio do ceiling | ceiling com stat cards econômicos |

## Referências normativas

| Camada | Norma |
|---|---|
| 1 | Lei 14.129/2021 |
| 2 | Decreto 9.756/2019; Manual de Diretrizes gov.br v1.0 (2020); @govbr-ds/core@3.7.0 |
| 3 | Lei 13.709/2018 (LGPD) |
| 4 | eMAG 3.1 (abril/2014) |
| 5 | JSON-LD 1.1 (W3C Recommendation 16 July 2020) |
| 6 | CSS Media Queries Level 3 (W3C Recommendation 21 May 2024) |
| 7 | ISO/IEC/IEEE 29148:2018 (meta-norma) |
| — | LAI Lei 12.527/2011 |
