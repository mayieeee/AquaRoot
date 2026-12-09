"""Shared design tokens, responsive cards and escaped numerical result tiles."""
import html
import re
import streamlit as st

CSS = """<style>
/* Aquatic glassmorphism. Page, text and widget colours come from the active Streamlit theme
   (.streamlit/config.toml: deep ocean or lagoon). Glass surfaces are white at an opacity derived
   from the inherited text lightness (relative colour syntax): about 10% over the dark theme and
   about 45% over the light theme, so one rule set serves both modes. */
:root {
 --glass:rgba(255,255,255,.08);
 --glass:oklch(from currentColor 1 0 0 / calc(.60 - .52 * l));
 --glass-soft:oklch(from currentColor 1 0 0 / calc(.42 - .37 * l));
 --field:oklch(from currentColor 1 0 0 / calc(.80 - .73 * l));
 --edge:rgba(255,255,255,.16);
 --edge:oklch(from currentColor 1 0 0 / calc(.95 - .80 * l));
 --hair:color-mix(in srgb,currentColor 12%,transparent);
 --muted:color-mix(in srgb,currentColor 66%,transparent);
 /* Accent text: sky blended toward the theme text, so it stays readable on both backgrounds. */
 --accent-text:color-mix(in srgb,#0EA5E9 62%,currentColor);
 --cyan:#22D3EE; --sky:#38BDF8; --blue:#2563EB; --teal:#14B8A6; --indigo:#6366F1; --coral:#FF7F6B; --green:#86EFAC;
 --g-action:linear-gradient(135deg,#0E7490 0%,#1D4ED8 100%);
 --g-lagoon:linear-gradient(135deg,rgba(8,145,178,.92) 0%,rgba(29,78,216,.92) 100%);
 --g-deep:linear-gradient(135deg,rgba(99,102,241,.94) 0%,rgba(55,48,163,.94) 100%);
 --g-reef:linear-gradient(135deg,rgba(13,148,136,.93) 0%,rgba(14,116,144,.93) 100%);
 --g-foam:linear-gradient(135deg,rgba(153,246,228,.95) 0%,rgba(207,250,254,.95) 100%);
 --g-warn:linear-gradient(135deg,rgba(217,119,6,.94) 0%,rgba(146,64,14,.94) 100%);
 --g-err:linear-gradient(135deg,rgba(225,29,72,.92) 0%,rgba(159,18,57,.92) 100%);
 --shadow:0 10px 32px rgba(2,32,56,.20);
 --blur:blur(20px) saturate(140%);
 --ui:'Inter','Segoe UI',system-ui,-apple-system,Roboto,sans-serif;
 --mono:ui-monospace,'JetBrains Mono','Cascadia Mono',Consolas,monospace;
}
html,body,.stApp { font-family:var(--ui); }
/* Ocean light: glowing gradient pools over the theme's background colour, fixed behind the glass. */
.stApp {
 background-image:
  radial-gradient(900px 600px at 96% -6%, rgba(34,211,238,.42), transparent 60%),
  radial-gradient(760px 560px at 28% 8%, rgba(56,189,248,.20), transparent 62%),
  radial-gradient(820px 620px at 100% 92%, rgba(20,184,166,.30), transparent 60%),
  radial-gradient(900px 700px at 0% 100%, rgba(99,102,241,.28), transparent 62%),
  radial-gradient(600px 500px at 55% 60%, rgba(37,99,235,.14), transparent 65%);
 background-attachment:fixed;
}
[data-testid="stHeader"] { background:transparent; }
/* Streamlit test hooks cover app width, navigation and native fields. */
[data-testid="stMainBlockContainer"] { max-width:1240px; padding-top:3.5rem; padding-bottom:2.5rem; }

/* Sidebar: frosted rail, brand mark, icon nav with a gradient pill for the active page. */
[data-testid="stSidebar"] { width:240px; min-width:240px; border-right:1px solid var(--hair);
 background-image:linear-gradient(180deg,rgba(34,211,238,.10),rgba(99,102,241,.08)); }
[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] { padding-top:1.25rem; }
.brand { display:flex; align-items:center; gap:10px; margin:0 0 4px 4px; }
.brand-mark { width:36px; height:36px; border-radius:50%; flex:none;
 background:radial-gradient(circle at 32% 28%,#F0FDFF 0%,#67E8F9 32%,#0891B2 62%,#3730A3 100%);
 box-shadow:0 0 0 2px var(--edge),0 6px 16px rgba(8,145,178,.35); }
.brand-name { font:700 18px/1.1 var(--ui); letter-spacing:.2px; }
.brand-tag { font-size:12px; color:var(--muted); margin-top:2px; }
.side-label { font-size:11px; letter-spacing:.1em; text-transform:uppercase; color:var(--muted); margin:24px 0 6px 10px; }
/* Sidebar radio hooks (Streamlit 1.68): stRadioOption labels carry data-selected. */
[data-testid="stSidebar"] [data-testid="stElementContainer"]:has([data-testid="stRadio"]),
[data-testid="stSidebar"] [data-testid="stRadio"] { width:100% !important; }
[data-testid="stSidebar"] [role="radiogroup"] { gap:4px; width:100%; }
[data-testid="stSidebar"] [role="radiogroup"] > div { width:100%; }
[data-testid="stSidebar"] [data-testid="stRadioOption"] { display:flex; width:100%; border-radius:14px;
 padding:10px 14px; margin:0; cursor:pointer; border:1px solid transparent; transition:background .15s ease; }
[data-testid="stSidebar"] [data-testid="stRadioOption"] > div > div:not([data-testid="stMarkdownContainer"]) { display:none; }
[data-testid="stSidebar"] [data-testid="stRadioOption"] p { display:flex; align-items:center; margin:0; font-size:14px; font-weight:500; }
[data-testid="stSidebar"] [data-testid="stRadioOption"] p span[role="img"] { margin-right:10px; font-size:20px; color:var(--muted); }
[data-testid="stSidebar"] [data-testid="stRadioOption"]:hover { background:var(--glass-soft); border-color:var(--hair); }
[data-testid="stSidebar"] [data-testid="stRadioOption"][data-selected="true"] { background:var(--g-action);
 border-color:rgba(255,255,255,.25); box-shadow:0 8px 20px rgba(29,78,216,.30); }
[data-testid="stSidebar"] [data-testid="stRadioOption"][data-selected="true"] p,
[data-testid="stSidebar"] [data-testid="stRadioOption"][data-selected="true"] p span[role="img"] { color:#FFFFFF; font-weight:600; }
.side-note { margin-top:28px; padding:14px; border-radius:16px; background:var(--glass-soft); border:1px solid var(--edge);
 font-size:12px; line-height:1.5; color:var(--muted); backdrop-filter:var(--blur); -webkit-backdrop-filter:var(--blur); }
.side-note b { color:var(--accent-text); font-weight:600; }

/* Typography */
h1 { font-size:30px !important; line-height:36px !important; font-weight:700 !important; padding:0 !important; }
h2,h3 { font-size:16px !important; font-weight:600 !important; }
p { font-size:14px; }
label p,[data-testid="stCaptionContainer"] p { color:var(--muted); font-size:12px; }
[data-testid="stTextInput"] input,[data-testid="stNumberInput"] input,code { font-family:var(--mono) !important; font-variant-numeric:tabular-nums; }

/* Page header: eyebrow, title, one-line instruction, one context pill. */
.st-key-page-header { margin-bottom:10px; }
.st-key-page-header h1 { max-width:820px; }
.st-key-page-header [data-testid="stCaptionContainer"] p { text-transform:uppercase; letter-spacing:.1em; font-size:11px; color:var(--accent-text); font-weight:700; }
.subtitle { margin:2px 0 0; font-size:15px !important; color:var(--muted); max-width:720px; }
.header-pills { display:flex; justify-content:flex-end; padding-top:22px; }
.pill { display:inline-flex; align-items:center; gap:8px; border-radius:999px; padding:8px 14px; white-space:nowrap;
 font:600 12px/1 var(--ui); background:var(--glass); border:1px solid var(--edge);
 backdrop-filter:var(--blur); -webkit-backdrop-filter:var(--blur); }
.pill-dot { width:8px; height:8px; border-radius:50%; background:var(--cyan); box-shadow:0 0 0 3px rgba(34,211,238,.25); }

/* Group labels and numbered steps */
.section-label { display:flex; align-items:center; gap:10px; margin:22px 0 10px; font:700 11px/1 var(--ui);
 letter-spacing:.12em; text-transform:uppercase; color:var(--muted); }
.section-label::after { content:''; flex:1; height:1px; background:linear-gradient(90deg,var(--hair),transparent); }
.step { display:flex; align-items:center; gap:10px; margin:16px 0 8px; font:600 13px/1 var(--ui); }
.step-num { width:22px; height:22px; border-radius:50%; flex:none; display:flex; align-items:center; justify-content:center;
 background:var(--g-action); color:#FFFFFF; font:700 11px/1 var(--ui); box-shadow:0 3px 10px rgba(29,78,216,.30); }
.hint { margin:-4px 0 14px; padding:12px 16px; border-radius:14px; font-size:13px; line-height:1.5; color:var(--muted);
 background:var(--glass-soft); border:1px dashed var(--edge); }
.hint::before { content:'→ '; color:var(--cyan); font-weight:700; }

/* Fields and buttons: translucent fields with a cyan focus ring. */
[data-testid="stTextInput"] [data-baseweb="input"],[data-testid="stNumberInput"] [data-baseweb="input"],
[data-baseweb="select"] > div { background:var(--field) !important; border:1px solid var(--edge) !important; border-radius:12px; }
[data-testid="stTextInput"] [data-baseweb="input"] > div,[data-testid="stNumberInput"] [data-baseweb="input"] > div,
[data-testid="stTextInput"] input,[data-testid="stNumberInput"] input { background:transparent !important; }
[data-testid="stTextInput"] [data-baseweb="input"]:focus-within,[data-testid="stNumberInput"] [data-baseweb="input"]:focus-within {
 border-color:var(--cyan) !important; box-shadow:0 0 0 3px rgba(34,211,238,.18); }
button { border-radius:999px !important; }
button[kind="primary"] { background:var(--g-action); color:#FFFFFF; border:0; font-weight:600; box-shadow:0 8px 20px rgba(29,78,216,.30); }
button[kind="primary"]:hover { filter:brightness(1.1); color:#FFFFFF; }
button[kind="primary"] p { color:#FFFFFF; font-weight:600; }
button[kind="secondary"] { background:var(--glass); border:1px solid var(--edge); backdrop-filter:var(--blur); }
[data-testid="stExpander"] details { background:var(--glass-soft); border:1px solid var(--edge); border-radius:14px; }
[data-testid="stCode"] pre,[data-testid="stCode"] { border-radius:12px; }

/* Frosted glass cards */
.st-key-inputs,.st-key-graph,.st-key-iterations,.st-key-conclusion,.st-key-home-intro,.st-key-method,.st-key-help,
.st-key-home-step-1,.st-key-home-step-2,.st-key-home-step-3 {
 background:var(--glass); border:1px solid var(--edge) !important; border-radius:22px; padding:22px;
 box-shadow:var(--shadow),inset 0 1px 0 rgba(255,255,255,.18);
 backdrop-filter:var(--blur); -webkit-backdrop-filter:var(--blur);
}

/* Home: gradient tool cards (same family as the result tiles) and the three-step flow. */
.st-key-home-cards [data-testid="stColumn"] > [data-testid="stVerticalBlock"],
.st-key-home-cards [data-testid="stColumn"] [data-testid="stLayoutWrapper"],
.st-key-home-flow [data-testid="stColumn"] > [data-testid="stVerticalBlock"],
.st-key-home-flow [data-testid="stColumn"] [data-testid="stLayoutWrapper"] { height:100%; }
.st-key-home-step-1,.st-key-home-step-2,.st-key-home-step-3 { height:100%; padding:18px 20px; }
.flow-num { width:30px; height:30px; border-radius:50%; display:flex; align-items:center; justify-content:center;
 background:var(--g-action); color:#FFFFFF; font:700 13px/1 var(--ui); margin-bottom:10px; box-shadow:0 4px 12px rgba(29,78,216,.3); }
.flow-title { font:700 15px/1.2 var(--ui); margin-bottom:4px; }
.flow-text { font-size:13px; line-height:1.5; color:var(--muted); }
.st-key-general-card,.st-key-tank-card,.st-key-wastewater-card,.st-key-river-card {
 border:1px solid rgba(255,255,255,.28) !important; border-radius:22px; padding:20px; height:100%; min-height:236px;
 box-shadow:var(--shadow),inset 0 1px 0 rgba(255,255,255,.35); backdrop-filter:var(--blur); -webkit-backdrop-filter:var(--blur);
}
/* Keep every card's button on the same baseline. */
.st-key-general-card > div:last-child,.st-key-tank-card > div:last-child,
.st-key-wastewater-card > div:last-child,.st-key-river-card > div:last-child { margin-top:auto; }
.st-key-general-card { background:var(--g-lagoon); }
.st-key-tank-card { background:var(--g-deep); }
.st-key-wastewater-card { background:var(--g-reef); }
.st-key-river-card { background:var(--g-foam); }
.st-key-general-card *,.st-key-tank-card *,.st-key-wastewater-card * { color:#FFFFFF; }
.st-key-general-card [data-testid="stCaptionContainer"] p,.st-key-tank-card [data-testid="stCaptionContainer"] p,
.st-key-wastewater-card [data-testid="stCaptionContainer"] p { color:rgba(255,255,255,.82); }
.st-key-river-card * { color:#053B44; }
.st-key-river-card [data-testid="stCaptionContainer"] p { color:rgba(5,59,68,.75); }
.st-key-general-card button,.st-key-tank-card button,.st-key-wastewater-card button,.st-key-river-card button {
 background:rgba(255,255,255,.2) !important; border:1px solid rgba(255,255,255,.45) !important; box-shadow:none; }
.st-key-river-card button { background:rgba(255,255,255,.6) !important; }
.card-icon { width:38px; height:38px; border-radius:50%; display:flex; align-items:center; justify-content:center;
 background:rgba(255,255,255,.25); border:1px solid rgba(255,255,255,.4); font:600 16px/1 var(--ui); margin-bottom:4px; }

/* Result tiles: glassy aquatic gradients. */
.result-tiles { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:14px; margin-bottom:14px; }
.tile { position:relative; border-radius:20px; padding:16px 18px; min-height:132px; min-width:0; color:#FFFFFF;
 container-type:inline-size; overflow:hidden; border:1px solid rgba(255,255,255,.28);
 box-shadow:var(--shadow),inset 0 1px 0 rgba(255,255,255,.3); backdrop-filter:var(--blur); -webkit-backdrop-filter:var(--blur); }
.tile::after { content:''; position:absolute; inset:0; pointer-events:none;
 background:radial-gradient(170px 100px at 100% 0%,rgba(255,255,255,.28),transparent 70%); }
.tile-label { display:flex; align-items:center; gap:8px; font-size:12px; font-weight:600; opacity:.95; margin-bottom:22px; }
.tile-label::before { content:attr(data-icon); width:26px; height:26px; border-radius:50%; flex:none;
 display:flex; align-items:center; justify-content:center; background:rgba(255,255,255,.25); font:600 13px/1 var(--ui); }
.tile-value { font:700 22px/1.2 var(--mono); overflow-wrap:anywhere; font-variant-numeric:tabular-nums; }
/* Fit ordinary numeric results to the tile while letting unusually long values wrap. */
.tile-value { font-size:clamp(14px,calc(158cqi / var(--value-length)),30px); }
.tile-status { background:var(--g-lagoon); }
.tile-root { background:var(--g-deep); }
.tile-updates { background:var(--g-reef); }
.tile-residual { background:var(--g-foam); color:#053B44; }
.tile-residual .tile-label::before { background:rgba(255,255,255,.6); }
.tile-warning { background:var(--g-warn); }
.tile-error { background:var(--g-err); }
.tile-neutral,.tile-ready { color:inherit; background:var(--glass); border-color:var(--edge); }
.tile-neutral .tile-label::before,.tile-ready .tile-label::before { background:var(--glass); border:1px solid var(--edge); }
.tile-status .tile-value,.tile-warning .tile-value,.tile-error .tile-value { font:600 14px/1.4 var(--ui); }
.tile-status .tile-value { display:inline-block; background:rgba(2,24,40,.5); color:var(--green); border-radius:999px; padding:8px 14px; }
.tile-ready .tile-value { font:600 16px var(--ui); }
.stale,.st-key-stale-results .st-key-graph { opacity:.5; }

/* Stats row under the graph */
.stats { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); margin:14px 0 6px; padding:14px 0 0; border-top:1px solid var(--hair); }
.stat { padding:0 16px; min-width:0; border-right:1px solid var(--hair); }
.stat:first-child { padding-left:0; } .stat:last-child { border:0; }
.stat-label { display:flex; align-items:center; gap:6px; color:var(--muted); font-size:12px; margin-bottom:8px; }
.stat-label::before { content:''; width:8px; height:8px; border-radius:50%; background:var(--coral); }
.stat:nth-child(2) .stat-label::before { background:var(--indigo); }
.stat:nth-child(3) .stat-label::before { background:var(--cyan); }
.stat-value { font:600 16px var(--mono); overflow-wrap:anywhere; }
.stat:nth-child(3) .stat-value { font-family:var(--ui); }
.st-key-conclusion p { font-size:15px; }

/* Assumption banner */
.assumptions { background:var(--glass-soft); border:1px solid var(--edge); border-left:4px solid var(--cyan);
 border-radius:14px; padding:12px 16px; font-size:13px; line-height:1.5; margin-bottom:6px;
 backdrop-filter:var(--blur); -webkit-backdrop-filter:var(--blur); }

/* Native alerts keep their theme colours (green/amber/red per SPEC); only the shape changes. */
[data-testid="stAlert"] { border-radius:14px; }
[data-testid="stTable"] table { border-radius:12px; overflow:hidden; }
[data-testid="stDataFrame"] { border-radius:12px; overflow:hidden; }
.st-key-workspace [data-testid="stColumn"] { min-width:0; }
.st-key-iterations { overflow:hidden; }
@media(max-width:900px) {
 .st-key-workspace [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .st-key-inputs) { flex-direction:column; }
 .st-key-workspace [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .st-key-inputs) > [data-testid="stColumn"] { width:100% !important; flex:1 1 100% !important; }
 .header-pills { justify-content:flex-start; padding-top:0; }
}
@media(max-width:700px) {
 [data-testid="stMainBlockContainer"] { padding:3.5rem 16px 24px; }
 .result-tiles { grid-template-columns:repeat(2,minmax(0,1fr)); }
 .tile { min-height:120px; }
 .st-key-inputs,.st-key-graph,.st-key-iterations,.st-key-conclusion { padding:16px; }
 .stats { gap:8px; } .stat { padding:0 8px; } .stat-value { font-size:13px; }
 .st-key-wide-table { display:none; }
 h1 { overflow-wrap:anywhere; }
}
</style>"""

STATUS_LABELS = {
    'converged': '✓ Converged', 'converged_outside_window': '✓ Converged outside window',
    'root_outside_window': '! Outside restricted window', 'invalid_input': '✕ Invalid input',
    'domain_error': '✕ Domain error', 'zero_derivative': '! Zero derivative',
    'not_converged': '! Not converged', 'diverging': '! Diverging',
    'invalid_iterate': '! Invalid iterate', 'target_unreachable': '! Target unreachable',
}


TILE_ICONS = {'Status': '◎', 'Root': '√', 'Updates': '↻', 'Residual': 'ε'}


def inject_theme() -> None:
    """Inject one shared stylesheet per Streamlit script run."""
    st.markdown(CSS, unsafe_allow_html=True)


def tile(label: str, value: str, kind: str) -> str:
    """Return escaped HTML restricted to fixed labels, statuses and numbers."""
    if label not in ('Status', 'Root', 'Root (h)', 'Root (km)', 'Updates', 'Residual'):
        raise ValueError('Unknown tile label')
    if kind not in ('status', 'root', 'updates', 'residual', 'neutral', 'warning', 'error', 'ready'):
        raise ValueError('Unknown tile kind')
    allowed = {'—', 'Ready', *STATUS_LABELS.values()}
    if value not in allowed and not re.fullmatch(r'-?\d+(?:\.\d+)?(?:e[+-]?\d+)?', value):
        raise ValueError('Tiles accept only formatted numbers and fixed status words')
    icon = TILE_ICONS[label.split(' ')[0]]
    return (f'<div class="tile tile-{html.escape(kind)}">'
            f'<div class="tile-label" data-icon="{html.escape(icon)}">{html.escape(label)}</div>'
            f'<div class="tile-value" style="--value-length:{len(value)}">{html.escape(value)}</div></div>')
