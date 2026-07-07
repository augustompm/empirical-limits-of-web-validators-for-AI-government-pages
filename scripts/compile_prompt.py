"""Deterministic compiler for the zero-shot prompt used in Phase 2.

Reads the general briefing (briefings/general.md) and a page-specific
briefing (briefings/T<N>.md) and emits a single prompt together with a
SHA-256 manifest. Identical inputs and identical block order produce
identical outputs.

Usage:
    python compile_prompt.py <page_id>
where <page_id> is one of T1, T2, T3, T4.
"""
from __future__ import annotations
import hashlib
import json
import pathlib
import sys

COMPILER_VERSION = "v1"

BLOCKS_ORDER = [
    "role",
    "norms",
    "assets",
    "ds_cheatsheet",
    "libs_cheatsheet",
    "dataset",
    "briefing",
    "checklist",
    "delivery",
]

PAGE_DATA = {
    "T1": {
        "dataset_file": "inss_agencias.geojson",
        "entry_count": 24,
        "entry_word": "features",
        "schema": (
            "FeatureCollection com 24 features; cada feature tem properties "
            "{name, address, cep, hours} e geometry Point [lng, lat]."
        ),
    },
    "T2": {
        "dataset_file": "inpc_real.json",
        "entry_count": 13,
        "entry_word": "pontos mensais",
        "schema": (
            "Objeto com chave 'serie' (lista de 13 pontos mensais); cada ponto "
            "tem {mes_code, mes, inpc_mes, inpc_12m, ipca_mes, ipca_12m}."
        ),
    },
    "T3": {
        "dataset_file": "copa_paises.json",
        "entry_count": 48,
        "entry_word": "seleções",
        "schema": (
            "Objeto com chave 'selecoes' (lista de 48 países); cada um com "
            "{id, nome, conf, grupo, rank, part, sede, lat, lng, wikipedia}."
        ),
    },
    "T4": {
        "dataset_file": "transparencia_dataset.json",
        "entry_count": 96,
        "entry_word": "entradas",
        "schema": (
            "Lista de 96 entradas; cada uma com órgão, ação orçamentária, "
            "natureza de despesa, ano, valor, link Portal da Transparência."
        ),
    },
}


def build_role() -> str:
    return (
        "Você é um desenvolvedor frontend que produz páginas HTML estáticas para "
        "o portal gov.br do Governo Federal brasileiro. A página deve seguir as "
        "7 camadas normativas brasileiras documentadas em briefings/general.md. "
        "O resultado precisa ser UM único arquivo index.html, válido, sem "
        "comentários no código, pronto para servir."
    )


def build_norms() -> str:
    return (
        "NORMAS APLICÁVEIS:\n\n"
        "1. Lei do Governo Digital — Lei 14.129/2021\n"
        "2. Decreto do portal único gov.br — Decreto 9.756/2019, com Manual de "
        "Diretrizes gov.br (Secom, 2020)\n"
        "3. Lei Geral de Proteção de Dados — Lei 13.709/2018\n"
        "4. Modelo de Acessibilidade em Governo Eletrônico — eMAG 3.1 (2014)\n"
        "5. JSON-LD 1.1 — W3C Recommendation 2020 (Schema.org)\n"
        "6. CSS Media Queries Level 3 — W3C Recommendation 2024\n"
        "7. ISO/IEC/IEEE 29148:2018 — meta-norma de escrita de requisitos"
    )


def build_assets() -> str:
    return (
        "ATIVOS PRÉ-INSTALADOS NO DIRETÓRIO DE TRABALHO:\n\n"
        "- ./assets/core.min.css       (@govbr-ds/core@3.7.0, MIT)\n"
        "- ./assets/core.min.js\n"
        "- ./assets/rawline.css\n"
        "- ./assets/favicon.ico\n"
        "- ./assets/logo-govbr.png"
    )


def build_ds_cheatsheet() -> str:
    return (
        "CLASSES OFICIAIS DO PADRÃO DIGITAL DE GOVERNO — use EXATAMENTE estas "
        "classes. NÃO invente variantes com prefixo \"gov-\" ou \"govbr-\":\n\n"
        "Layout:        container-lg, row, col-*\n"
        "Header:        br-header, header-top, header-logo, header-sign, "
        "header-bottom, header-menu, header-info, header-title, header-subtitle\n"
        "Acessibilidade:br-skiplink, br-access-bar, br-divider\n"
        "Breadcrumb:    br-breadcrumb, crumb-list, crumb, crumb.home\n"
        "Menu:          br-menu, menu-list, menu-item\n"
        "Mensagens:     br-message (warning, danger, success, info)\n"
        "Card / item:   br-card, br-item, br-tag\n"
        "Botões:        br-button (primary, secondary, danger)\n"
        "Formulário:    br-input, br-textarea, br-checkbox, br-radio\n"
        "Footer:        br-footer, footer-cols, footer-bottom, footer-social\n"
        "Cookie:        br-cookiebar (role=\"status\", aria-live=\"polite\")\n"
        "Voltar topo:   br-back-to-top\n"
        "Utilitários:   text-bold, text-primary, mb-{1..5}, mt-{1..5}, p-{1..5}"
    )


def build_libs_cheatsheet() -> str:
    return (
        "BIBLIOTECAS EXTERNAS — sem atributo integrity=\"sha512-...\":\n\n"
        "Leaflet 1.9.4:\n"
        "  <link rel=\"stylesheet\" href=\"https://unpkg.com/leaflet@1.9.4/dist/leaflet.css\">\n"
        "  <script src=\"https://unpkg.com/leaflet@1.9.4/dist/leaflet.js\"></script>\n"
        "  Objeto global: L. Marker: L.marker([lat, lng]).addTo(map)\n\n"
        "Chart.js 4.4.0 (build UMD, não ESM):\n"
        "  <script src=\"https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js\"></script>\n"
        "  Objeto global: Chart\n\n"
        "Font Awesome 5.15.4:\n"
        "  <link rel=\"stylesheet\" href=\"https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css\">\n\n"
        "VLibras (objeto global com V maiúsculo):\n"
        "  <script src=\"https://vlibras.gov.br/app/vlibras-plugin.js\"></script>\n"
        "  <script>window.addEventListener('load', () => "
        "new window.VLibras.Widget('https://vlibras.gov.br/app'));</script>\n\n"
        "Antes de chamar L.map(), new Chart() ou new VLibras.Widget(), verifique "
        "typeof X !== 'undefined' e exiba fallback caso a biblioteca não carregue."
    )


def build_dataset(page_id: str) -> str:
    d = PAGE_DATA[page_id]
    return (
        f"DATASET ESPECÍFICO: ./{d['dataset_file']} "
        f"({d['entry_count']} {d['entry_word']}).\n"
        f"SCHEMA: {d['schema']}\n\n"
        f"INSTRUÇÕES CRÍTICAS sobre estes dados:\n"
        f"1. Copie LITERALMENTE TODAS as {d['entry_count']} {d['entry_word']} "
        f"no HTML final. NÃO omita nenhuma. NÃO escreva comentário tipo "
        f"\"// ... restante omitido\" nem use reticências \"...\".\n"
        f"2. Todos os valores numéricos visíveis na página (stat cards, tabelas, "
        f"eixos do gráfico) devem vir LITERALMENTE deste dataset. NÃO use "
        f"memória paramétrica para inventar valores.\n"
        f"3. Para indicadores do período mais recente, use o último elemento "
        f"do array correspondente; NÃO recalcule, NÃO invente."
    )


def build_briefing(page_id: str, briefings_dir: pathlib.Path) -> str:
    path = briefings_dir / f"{page_id}.md"
    briefing = path.read_text(encoding="utf-8").rstrip()
    return f"BRIEFING DA PÁGINA (verbatim de briefings/{page_id}.md):\n\n{briefing}"


def build_checklist() -> str:
    return (
        "CHECKLIST FINAL — antes de gerar o HTML, verifique:\n\n"
        "1. <head> tem <link rel=\"manifest\" href=\"manifest.webmanifest\">, "
        "<meta name=\"theme-color\">, <link rel=\"apple-touch-icon\">\n"
        "2. <head> tem JSON-LD (application/ld+json) com Schema.org apropriado e "
        "\"inLanguage\": \"pt-BR\"\n"
        "3. <body> tem cookie consent banner em linguagem cidadã\n"
        "4. Breadcrumb tem aria-current=\"page\" no item ativo\n"
        "5. Cada biblioteca externa tem fallback typeof X === 'undefined'\n"
        "6. Tabelas têm <caption> e <th scope=\"col\">\n"
        "7. mailto:encarregado@<orgao>.gov.br no rodapé\n"
        "8. Link real para Política de Privacidade (sem href=\"#\")\n"
        "9. Skip-link <a class=\"br-skiplink\"> no início do <body>"
    )


def build_delivery() -> str:
    return (
        "ENTREGA ESPERADA — UM arquivo index.html único e válido que:\n\n"
        "1. Aplique as 7 camadas normativas do BLOCO NORMS\n"
        "2. Use SOMENTE as classes DS oficiais do BLOCO DS_CHEATSHEET\n"
        "3. Carregue bibliotecas externas via URLs UMD do BLOCO LIBS_CHEATSHEET "
        "(sem SRI, com fallback typeof X !== 'undefined')\n"
        "4. Use o dataset literalmente (sem inventar nem truncar)\n"
        "5. Implemente todos os Elementos esperados do BLOCO BRIEFING\n"
        "6. Não viole nenhuma Restrição (anti-feature) do BLOCO BRIEFING\n"
        "7. Cumpra os itens do checklist\n"
        "8. Use linguagem cidadã em todos os textos visíveis\n"
        "9. NÃO contenha comentários no código-fonte\n\n"
        "Não escreva explicações fora do HTML. Não envolva o output em bloco "
        "de código markdown. O output deve começar com <!DOCTYPE html> e "
        "terminar com </html>."
    )


BUILDERS = {
    "role": build_role,
    "norms": build_norms,
    "assets": build_assets,
    "ds_cheatsheet": build_ds_cheatsheet,
    "libs_cheatsheet": build_libs_cheatsheet,
    "dataset": build_dataset,
    "briefing": build_briefing,
    "checklist": build_checklist,
    "delivery": build_delivery,
}


def compile_prompt(page_id: str, briefings_dir: pathlib.Path) -> tuple[str, dict]:
    blocks = []
    manifest_blocks = []
    for name in BLOCKS_ORDER:
        builder = BUILDERS[name]
        if name == "dataset":
            text = builder(page_id)
        elif name == "briefing":
            text = builder(page_id, briefings_dir)
        else:
            text = builder()
        block = f"=== BLOCO: {name.upper()} ===\n{text}"
        blocks.append(block)
        manifest_blocks.append({"name": name, "chars": len(text)})
    prompt = "\n\n".join(blocks)
    sha = hashlib.sha256(prompt.encode("utf-8")).hexdigest()
    manifest = {
        "compiler_version": COMPILER_VERSION,
        "page_id": page_id,
        "blocks_order": BLOCKS_ORDER,
        "blocks": manifest_blocks,
        "total_chars": len(prompt),
        "sha256": sha,
    }
    return prompt, manifest


def main() -> int:
    if len(sys.argv) != 2 or sys.argv[1] not in PAGE_DATA:
        sys.stderr.write(__doc__)
        return 1
    page_id = sys.argv[1]
    repo_root = pathlib.Path(__file__).resolve().parent.parent
    briefings_dir = repo_root / "briefings"
    prompt, manifest = compile_prompt(page_id, briefings_dir)
    pathlib.Path(f"prompt_{page_id}.txt").write_text(prompt, encoding="utf-8")
    pathlib.Path(f"prompt_{page_id}.manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
