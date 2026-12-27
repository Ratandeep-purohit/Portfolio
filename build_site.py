"""Static site generator for Ratandeep Purohit's portfolio.

Generates all HTML pages from a single shared header, navigation, footer,
SVG icon set, and architecture diagrams to prevent template drift across pages.
"""

from pathlib import Path

BASE_URL = "https://ratandeep-purohit.github.io/Portfolio"
RESUME_URL = "https://drive.google.com/file/d/1YIydFYZQdU5PbP8gW9bLxcF25MDIBzRm/view?usp=sharing"
GITHUB_URL = "https://github.com/ratandeep-purohit"
LINKEDIN_URL = "https://www.linkedin.com/in/ratandeep-purohit-ab0309304/"
EMAIL = "rajatpurohit183@outlook.com"
CSS_VERSION = "7.0"

ICONS = {
    "github": '<svg class="icon" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .5C5.65.5.5 5.65.5 12c0 5.08 3.29 9.39 7.86 10.91.57.1.78-.25.78-.55 0-.27-.01-1.17-.02-2.12-3.2.7-3.88-1.36-3.88-1.36-.52-1.33-1.28-1.68-1.28-1.68-1.05-.72.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.77 2.7 1.26 3.36.96.1-.75.4-1.26.73-1.55-2.55-.29-5.24-1.28-5.24-5.69 0-1.26.45-2.29 1.19-3.1-.12-.29-.52-1.46.11-3.04 0 0 .97-.31 3.18 1.18a11.04 11.04 0 0 1 5.8 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.58.23 2.75.11 3.04.74.81 1.19 1.84 1.19 3.1 0 4.42-2.7 5.39-5.27 5.67.42.36.79 1.07.79 2.16 0 1.56-.01 2.82-.01 3.2 0 .31.21.66.79.55A11.51 11.51 0 0 0 23.5 12C23.5 5.65 18.35.5 12 .5Z"/></svg>',
    "linkedin": '<svg class="icon" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M19 3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14m-.5 15.5v-5.3a3.26 3.26 0 0 0-3.26-3.26c-.85 0-1.84.52-2.28 1.3v-1.11h-2.79v8.37h2.79v-4.93c0-.77.62-1.4 1.39-1.4a1.4 1.4 0 0 1 1.4 1.4v4.93h2.75M6.88 8.56a1.68 1.68 0 0 0 1.68-1.68c0-.93-.75-1.69-1.68-1.69a1.69 1.69 0 0 0-1.69 1.69c0 .93.76 1.68 1.69 1.68m1.39 9.94v-8.37H5.5v8.37h2.77Z"/></svg>',
    "mail": '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/></svg>',
    "external": '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/></svg>',
    "arrow-right": '<svg class="icon icon-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>',
    "file": '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"/><polyline points="14 2 14 8 20 8"/></svg>',
    "menu": '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>',
    "copy": '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect width="14" height="14" x="8" y="8" rx="2" ry="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/></svg>',
    "moon": '<svg class="icon icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg>',
    "sun": '<svg class="icon icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/></svg>',
}

NAV_ITEMS = [
    ("index.html", "Home", "home"),
    ("about.html", "About", "about"),
    ("experience.html", "Experience", "experience"),
    ("projects.html", "Projects", "projects"),
    ("skills.html", "Skills", "skills"),
    ("achievements.html", "Achievements", "achievements"),
    ("contact.html", "Contact", "contact"),
]


def picture(stem: str, fallback_ext: str, alt: str, width: int, height: int, *, lazy: bool = True, css_class: str = "") -> str:
    loading_attr = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    class_attr = f' class="{css_class}"' if css_class else ""
    return (
        f'<picture>'
        f'<source srcset="photos/{stem}.webp" type="image/webp">'
        f'<img src="photos/{stem}.{fallback_ext}" alt="{alt}" width="{width}" height="{height}"{loading_attr} decoding="async"{class_attr}>'
        f'</picture>'
    )


def browser_window(url_label: str, stem: str, fallback_ext: str, alt: str, width: int, height: int, *, lazy: bool = True, crop_chrome: bool = False) -> str:
    vp_class = "browser-viewport crop-chrome" if crop_chrome else "browser-viewport"
    return (
        f'<div class="browser-frame">'
        f'<div class="browser-bar" aria-hidden="true">'
        f'<div class="browser-dots"><span></span><span></span><span></span></div>'
        f'<div class="browser-url">{url_label}</div>'
        f'</div>'
        f'<button type="button" class="zoom-trigger" data-zoom-src="photos/{stem}.webp" data-zoom-caption="{alt}" aria-label="Expand screenshot: {alt}">'
        f'<div class="{vp_class}">'
        f'{picture(stem, fallback_ext, alt, width, height, lazy=lazy)}'
        f'</div>'
        f'</button>'
        f'</div>'
    )


def svg_salesops_diagram() -> str:
    return """<svg viewBox="0 0 820 270" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Multi-Agent SalesOps Arena Architecture Diagram">
  <rect width="820" height="270" fill="#F8FAFC"/>
  <defs>
    <marker id="arrow-s" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#64748B"/>
    </marker>
  </defs>
  <!-- Environment -->
  <rect x="24" y="88" width="144" height="94" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="96" y="114" text-anchor="middle" font-family="Inter,sans-serif" font-size="12" font-weight="700" fill="#111827">OpenEnv CRM</text>
  <text x="96" y="134" text-anchor="middle" font-family="ui-monospace,monospace" font-size="10" fill="#475569">deal_value, risk</text>
  <text x="96" y="150" text-anchor="middle" font-family="ui-monospace,monospace" font-size="10" fill="#475569">lead_score, budget</text>
  <text x="96" y="166" text-anchor="middle" font-family="ui-monospace,monospace" font-size="10" fill="#475569">acquisition_cost</text>

  <!-- Agents -->
  <rect x="214" y="24" width="150" height="58" rx="8" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1.5"/>
  <text x="289" y="48" text-anchor="middle" font-family="Inter,sans-serif" font-size="12" font-weight="600" fill="#1E3A8A">Sales Agent</text>
  <text x="289" y="66" text-anchor="middle" font-family="Inter,sans-serif" font-size="10.5" fill="#1D4ED8">Maximize revenue</text>

  <rect x="214" y="106" width="150" height="58" rx="8" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1.5"/>
  <text x="289" y="130" text-anchor="middle" font-family="Inter,sans-serif" font-size="12" font-weight="600" fill="#1E3A8A">Finance Agent</text>
  <text x="289" y="148" text-anchor="middle" font-family="Inter,sans-serif" font-size="10.5" fill="#1D4ED8">Protect CAC &amp; margin</text>

  <rect x="214" y="188" width="150" height="58" rx="8" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1.5"/>
  <text x="289" y="212" text-anchor="middle" font-family="Inter,sans-serif" font-size="12" font-weight="600" fill="#1E3A8A">Compliance Agent</text>
  <text x="289" y="230" text-anchor="middle" font-family="Inter,sans-serif" font-size="10.5" fill="#1D4ED8">Mitigate policy risk</text>

  <!-- Arbitration -->
  <rect x="412" y="76" width="174" height="118" rx="8" fill="#FFFFFF" stroke="#1D4ED8" stroke-width="1.5"/>
  <text x="499" y="104" text-anchor="middle" font-family="Inter,sans-serif" font-size="12" font-weight="700" fill="#111827">Arbitration Engine</text>
  <text x="499" y="124" text-anchor="middle" font-family="Inter,sans-serif" font-size="10.5" fill="#475569">Weighted agent votes</text>
  <text x="499" y="141" text-anchor="middle" font-family="Inter,sans-serif" font-size="10.5" fill="#475569">Risk &amp; budget dampeners</text>
  <text x="499" y="158" text-anchor="middle" font-family="Inter,sans-serif" font-size="10.5" fill="#475569">Mistral-7B reasoning</text>
  <text x="499" y="175" text-anchor="middle" font-family="Inter,sans-serif" font-size="10.5" fill="#065F46">+ Human-in-the-Loop</text>

  <!-- Reward & Q-Learning -->
  <rect x="634" y="42" width="162" height="74" rx="8" fill="#ECFDF5" stroke="#6EE7B7" stroke-width="1.5"/>
  <text x="715" y="68" text-anchor="middle" font-family="Inter,sans-serif" font-size="12" font-weight="700" fill="#065F46">Reward Engine</text>
  <text x="715" y="86" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#047857">Rev - ExpCost - Risk</text>
  <text x="715" y="101" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#047857">+ Alignment Bonus</text>

  <rect x="634" y="154" width="162" height="74" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="715" y="182" text-anchor="middle" font-family="Inter,sans-serif" font-size="12" font-weight="700" fill="#111827">Bellman Q-Learning</text>
  <text x="715" y="200" text-anchor="middle" font-family="Inter,sans-serif" font-size="10.5" fill="#475569">Policy weight updates</text>
  <text x="715" y="216" text-anchor="middle" font-family="Inter,sans-serif" font-size="10.5" fill="#475569">JSON Q-Table replay</text>

  <!-- Arrows -->
  <path d="M 168 115 L 210 58" fill="none" stroke="#64748B" stroke-width="1.5" marker-end="url(#arrow-s)"/>
  <path d="M 168 135 L 210 135" fill="none" stroke="#64748B" stroke-width="1.5" marker-end="url(#arrow-s)"/>
  <path d="M 168 155 L 210 212" fill="none" stroke="#64748B" stroke-width="1.5" marker-end="url(#arrow-s)"/>

  <path d="M 364 53 L 408 110" fill="none" stroke="#64748B" stroke-width="1.5" marker-end="url(#arrow-s)"/>
  <path d="M 364 135 L 408 135" fill="none" stroke="#64748B" stroke-width="1.5" marker-end="url(#arrow-s)"/>
  <path d="M 364 217 L 408 160" fill="none" stroke="#64748B" stroke-width="1.5" marker-end="url(#arrow-s)"/>

  <path d="M 586 115 L 630 82" fill="none" stroke="#64748B" stroke-width="1.5" marker-end="url(#arrow-s)"/>
  <path d="M 715 116 L 715 150" fill="none" stroke="#64748B" stroke-width="1.5" marker-end="url(#arrow-s)"/>
  <path d="M 634 191 L 590 168" fill="none" stroke="#64748B" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#arrow-s)"/>
</svg>"""


def svg_relay_diagram() -> str:
    return """<svg viewBox="0 0 820 230" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="RELAY AI Workflow Orchestration Pipeline Diagram">
  <rect width="820" height="230" fill="#F8FAFC"/>
  <defs>
    <marker id="arrow-r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#64748B"/>
    </marker>
  </defs>

  <rect x="20" y="65" width="136" height="96" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="88" y="92" text-anchor="middle" font-family="Inter,sans-serif" font-size="11.5" font-weight="700" fill="#111827">1. Planner</text>
  <text x="88" y="112" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#475569">Natural instruction</text>
  <text x="88" y="128" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#475569">Rule extraction</text>
  <text x="88" y="144" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#475569">Step dependencies</text>

  <rect x="180" y="65" width="144" height="96" rx="8" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1.5"/>
  <text x="252" y="92" text-anchor="middle" font-family="Inter,sans-serif" font-size="11.5" font-weight="700" fill="#1E3A8A">2. Validation</text>
  <text x="252" y="112" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#1D4ED8">Graph &amp; cycle checks</text>
  <text x="252" y="128" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#1D4ED8">Threshold policy rules</text>
  <text x="252" y="144" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#1D4ED8">Clarification gates</text>

  <rect x="348" y="65" width="142" height="96" rx="8" fill="#ECFDF5" stroke="#6EE7B7" stroke-width="1.5"/>
  <text x="419" y="92" text-anchor="middle" font-family="Inter,sans-serif" font-size="11.5" font-weight="700" fill="#065F46">3. Human Review</text>
  <text x="419" y="112" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#047857">Canonical snapshot</text>
  <text x="419" y="128" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#047857">Approval / rejection</text>
  <text x="419" y="144" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#047857">Stale detection</text>

  <rect x="514" y="65" width="142" height="96" rx="8" fill="#FFFFFF" stroke="#1D4ED8" stroke-width="1.5"/>
  <text x="585" y="92" text-anchor="middle" font-family="Inter,sans-serif" font-size="11.5" font-weight="700" fill="#111827">4. Execution Sim</text>
  <text x="585" y="112" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#475569">Immutable run state</text>
  <text x="585" y="128" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#475569">0-3 bounded retries</text>
  <text x="585" y="144" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#475569">Manual recovery</text>

  <rect x="680" y="65" width="120" height="96" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="740" y="92" text-anchor="middle" font-family="Inter,sans-serif" font-size="11.5" font-weight="700" fill="#111827">5. Persistence</text>
  <text x="740" y="112" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#475569">FastAPI + SQLite</text>
  <text x="740" y="128" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#475569">Optimistic locking</text>
  <text x="740" y="144" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#475569">Run monitoring</text>

  <path d="M 156 113 L 176 113" fill="none" stroke="#64748B" stroke-width="1.5" marker-end="url(#arrow-r)"/>
  <path d="M 324 113 L 344 113" fill="none" stroke="#64748B" stroke-width="1.5" marker-end="url(#arrow-r)"/>
  <path d="M 490 113 L 510 113" fill="none" stroke="#64748B" stroke-width="1.5" marker-end="url(#arrow-r)"/>
  <path d="M 656 113 L 676 113" fill="none" stroke="#64748B" stroke-width="1.5" marker-end="url(#arrow-r)"/>

  <text x="410" y="198" text-anchor="middle" font-family="Inter,sans-serif" font-size="11" fill="#64748B">Local-first Next.js + TypeScript UI with automatic fallback to read-only browser recovery copy if FastAPI is offline</text>
</svg>"""


def svg_seekora_diagram() -> str:
    return """<svg viewBox="0 0 820 230" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Seekora Two-Stage Search Architecture Diagram">
  <rect width="820" height="230" fill="#F8FAFC"/>
  <defs>
    <marker id="arrow-k" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#64748B"/>
    </marker>
  </defs>

  <rect x="20" y="68" width="145" height="90" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="92" y="95" text-anchor="middle" font-family="Inter,sans-serif" font-size="11.5" font-weight="700" fill="#111827">NLP Query Pipeline</text>
  <text x="92" y="114" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#475569">Spell correction</text>
  <text x="92" y="130" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#475569">Stopword removal</text>
  <text x="92" y="146" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#475569">Token stemming</text>

  <rect x="195" y="68" width="165" height="90" rx="8" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1.5"/>
  <text x="277" y="95" text-anchor="middle" font-family="Inter,sans-serif" font-size="11.5" font-weight="700" fill="#1E3A8A">Stage 1: MySQL Index</text>
  <text x="277" y="114" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#1D4ED8">Title 10x · Meta 5x</text>
  <text x="277" y="130" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#1D4ED8">Alt 3x · Body 1x</text>
  <text x="277" y="146" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#1D4ED8">24h Freshness 1.2x</text>

  <rect x="392" y="68" width="196" height="90" rx="8" fill="#FFFFFF" stroke="#1D4ED8" stroke-width="1.5"/>
  <text x="490" y="93" text-anchor="middle" font-family="Inter,sans-serif" font-size="11.5" font-weight="700" fill="#111827">Stage 2: Live Crawler</text>
  <text x="490" y="110" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#475569">Triggered if results &lt; 10</text>
  <text x="490" y="126" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#475569">robots.txt + 1 req/s limiter</text>
  <text x="490" y="142" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#475569">10-worker ThreadPool</text>

  <rect x="620" y="68" width="180" height="90" rx="8" fill="#ECFDF5" stroke="#6EE7B7" stroke-width="1.5"/>
  <text x="710" y="95" text-anchor="middle" font-family="Inter,sans-serif" font-size="11.5" font-weight="700" fill="#065F46">Federated API Output</text>
  <text x="710" y="114" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#047857">Web · Images · Videos</text>
  <text x="710" y="130" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#047857">Query latency &amp; stats</text>
  <text x="710" y="146" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" fill="#047857">Django REST + React UI</text>

  <path d="M 165 113 L 191 113" fill="none" stroke="#64748B" stroke-width="1.5" marker-end="url(#arrow-k)"/>
  <path d="M 360 113 L 388 113" fill="none" stroke="#64748B" stroke-width="1.5" marker-end="url(#arrow-k)"/>
  <path d="M 588 113 L 616 113" fill="none" stroke="#64748B" stroke-width="1.5" marker-end="url(#arrow-k)"/>
  <path d="M 277 68 C 277 32, 710 32, 710 64" fill="none" stroke="#94A3B8" stroke-width="1.3" stroke-dasharray="4 3" marker-end="url(#arrow-k)"/>
  <text x="494" y="28" text-anchor="middle" font-family="Inter,sans-serif" font-size="10.5" fill="#64748B">Fast local hit (&gt;= 10 results) skips live crawl</text>
</svg>"""


def render_head(title: str, description: str, canonical_path: str, og_image: str = "photos/pic.jpg", schema_json: str = "") -> str:
    canonical = f"{BASE_URL}{canonical_path}"
    og_img_url = f"{BASE_URL}/{og_image}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <meta name="description" content="{description}">
    <meta name="author" content="Ratandeep Purohit">
    <link rel="canonical" href="{canonical}">
    <link rel="icon" type="image/svg+xml" href="favicon.svg">

    <meta property="og:type" content="website">
    <meta property="og:url" content="{canonical}">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{description}">
    <meta property="og:image" content="{og_img_url}">

    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:url" content="{canonical}">
    <meta name="twitter:title" content="{title}">
    <meta name="twitter:description" content="{description}">
    <meta name="twitter:image" content="{og_img_url}">

    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="style.css?v={CSS_VERSION}">
    {schema_json}
</head>"""


def render_header(active_key: str) -> str:
    links_html = []
    for href, label, key in NAV_ITEMS:
        cls = "nav-link active" if key == active_key else "nav-link"
        aria_current = ' aria-current="page"' if key == active_key else ""
        links_html.append(f'<li><a href="{href}" class="{cls}"{aria_current}>{label}</a></li>')
    links_joined = "\n                ".join(links_html)

    return f"""<body>
    <div class="scroll-progress" aria-hidden="true"></div>
    <a href="#main-content" class="skip-link">Skip to main content</a>

    <header class="site-header">
        <nav class="nav-bar container" aria-label="Primary Navigation">
            <a href="index.html" class="brand" aria-label="Ratandeep Purohit Home">
                <span class="brand-mark" aria-hidden="true">RP</span>
                <span>Ratandeep Purohit</span>
            </a>

            <ul class="nav-menu" id="primary-nav">
                {links_joined}
                <li class="nav-resume-mobile">
                    <a href="{RESUME_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">
                        {ICONS["file"]} View Resume
                    </a>
                </li>
            </ul>

            <div class="nav-actions">
                <a href="{RESUME_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm btn-resume-desktop">
                    {ICONS["file"]} Resume
                </a>
                <button type="button" class="theme-btn" id="theme-toggle" aria-label="Switch to dark theme" aria-pressed="false">
                    {ICONS["moon"]}{ICONS["sun"]}
                </button>
                <button type="button" class="nav-toggle" id="nav-toggle" aria-expanded="false" aria-controls="primary-nav" aria-label="Toggle navigation menu">
                    {ICONS["menu"]}
                </button>
            </div>
        </nav>
    </header>

    <main id="main-content">"""


def render_footer() -> str:
    return f"""
    </main>

    <footer class="site-footer">
        <div class="container">
            <div class="footer-top">
                <div class="footer-identity">
                    <strong>Ratandeep Purohit</strong>
                    <span>Software Engineer I &middot; Backend Systems &amp; Applied AI/ML</span>
                </div>

                <nav class="footer-nav" aria-label="Footer Navigation">
                    <a href="projects.html">Projects</a>
                    <a href="experience.html">Experience</a>
                    <a href="about-ratandeep.html">Public Profile</a>
                    <a href="{GITHUB_URL}" target="_blank" rel="noopener noreferrer">GitHub</a>
                    <a href="{LINKEDIN_URL}" target="_blank" rel="noopener noreferrer">LinkedIn</a>
                    <a href="mailto:{EMAIL}">Email</a>
                    <a href="{RESUME_URL}" target="_blank" rel="noopener noreferrer">Resume</a>
                    <a href="sitemap.xml">Sitemap</a>
                </nav>
            </div>

            <div class="footer-bottom">
                <p>&copy; <span id="current-year">2026</span> Ratandeep Purohit. All rights reserved.</p>
                <p>Bengaluru / Ahmedabad, India</p>
            </div>
        </div>
    </footer>

    <script src="script.js?v={CSS_VERSION}" defer></script>
</body>
</html>"""


# ==============================================================================
# PAGE CONTENTS
# ==============================================================================

SCHEMA_HOME = f"""<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": "Ratandeep Purohit",
  "url": "{BASE_URL}/",
  "image": "{BASE_URL}/photos/pic.jpg",
  "jobTitle": "Software Engineer I",
  "worksFor": {{
    "@type": "Organization",
    "name": "GlassEntials"
  }},
  "alumniOf": [
    {{
      "@type": "CollegeOrUniversity",
      "name": "Silver Oak University"
    }},
    {{
      "@type": "CollegeOrUniversity",
      "name": "Maharaja Ganga Singh University"
    }}
  ],
  "sameAs": [
    "{GITHUB_URL}",
    "{LINKEDIN_URL}"
  ],
  "knowsAbout": [
    "Python", "Django", "Flask", "FastAPI", "REST APIs", "MySQL", "PostgreSQL",
    "Multi-Tenant Architecture", "Linux", "Nginx", "Machine Learning", "PyTorch", "LangGraph"
  ]
}}
</script>"""

HOME_CONTENT = f"""
        <!-- Hero Section -->
        <section class="hero-section" aria-label="Introduction">
            <div class="container hero-grid">
                <div class="hero-stagger">
                    <h1 class="hero-title">Ratandeep Purohit</h1>
                    <p class="hero-headline">Software Engineer | Backend Systems | AI/ML</p>
                    <p class="hero-description">
                        I design and build production backend systems, multi-tenant SaaS applications, and applied AI/ML workflows. My work spans Python (Django, Flask, FastAPI), relational databases, REST APIs, Linux production deployments, and multi-agent architectures.
                    </p>

                    <div class="hero-cta-group">
                        <a href="projects.html" class="btn btn-primary">
                            Explore Case Studies {ICONS["arrow-right"]}
                        </a>
                        <a href="{RESUME_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary">
                            {ICONS["file"]} View Resume
                        </a>
                    </div>

                    <div class="hero-links">
                        <a href="{GITHUB_URL}" target="_blank" rel="noopener noreferrer" class="hero-link">
                            {ICONS["github"]} GitHub
                        </a>
                        <a href="{LINKEDIN_URL}" target="_blank" rel="noopener noreferrer" class="hero-link">
                            {ICONS["linkedin"]} LinkedIn
                        </a>
                        <a href="mailto:{EMAIL}" class="hero-link">
                            {ICONS["mail"]} {EMAIL}
                        </a>
                    </div>
                </div>

                <aside class="profile-card hero-stagger-delay" aria-label="Engineer Summary">
                    <div class="profile-photo-frame">
                        {picture("pic", "jpg", "Portrait of Ratandeep Purohit, Software Engineer", 1080, 1440, lazy=False)}
                        <div class="profile-photo-caption">
                            <span>Software Engineer I</span>
                            <span>glassentials.in</span>
                        </div>
                    </div>
                    <dl class="profile-meta-list">
                        <div class="profile-meta-row">
                            <dt>Current Role</dt>
                            <dd>Software Engineer I, GlassEntials</dd>
                        </div>
                        <div class="profile-meta-row">
                            <dt>Education</dt>
                            <dd>MCA (8.53 CGPA) &middot; BCA (7.72 CGPA)</dd>
                        </div>
                        <div class="profile-meta-row">
                            <dt>Core Focus</dt>
                            <dd>Backend APIs, SaaS, Applied AI/ML</dd>
                        </div>
                    </dl>
                </aside>
            </div>
        </section>

        <!-- Verified Track Record Band -->
        <section class="proof-strip" aria-label="Engineering Summary">
            <div class="container proof-grid">
                <div class="proof-item">
                    <span class="proof-index">01</span>
                    <span class="proof-label">Current Role</span>
                    <span class="proof-value">Software Engineer I &middot; GlassEntials</span>
                </div>
                <div class="proof-item">
                    <span class="proof-index">02</span>
                    <span class="proof-label">Production SaaS</span>
                    <span class="proof-value">GlassEntials CRM &amp; Mulzon HRMS</span>
                </div>
                <div class="proof-item">
                    <span class="proof-index">03</span>
                    <span class="proof-label">AI Hackathon 2026</span>
                    <span class="proof-value">Top 800 / 31,000+ &middot; OpenEnv &times; Scaler</span>
                </div>
                <div class="proof-item">
                    <span class="proof-index">04</span>
                    <span class="proof-label">Education</span>
                    <span class="proof-value">MCA 8.53 CGPA &middot; BCA 7.72 CGPA</span>
                </div>
            </div>
        </section>

        <!-- Experience & Interactive Production Systems Showcase -->
        <section class="section section-subtle" id="experience" aria-labelledby="exp-heading">
            <div class="container">
                <div class="section-header reveal">
                    <div>
                        <span class="section-eyebrow">01 / Industry Experience</span>
                        <h2 class="section-title" id="exp-heading">Production Engineering at GlassEntials</h2>
                        <p class="section-subtitle">Shipping and operating multi-tenant business applications in live Linux production environments.</p>
                    </div>
                    <a href="experience.html" class="text-link">Full Experience &amp; Education {ICONS["arrow-right"]}</a>
                </div>

                <article class="experience-block reveal" style="margin-bottom: 32px;">
                    <div class="experience-header">
                        <div>
                            <h3 class="experience-role">Software Engineer I</h3>
                            <p class="experience-company">GlassEntials &middot; Full-Time</p>
                        </div>
                        <div class="experience-meta">
                            <div>March 2026 &ndash; Present</div>
                            <div>Ahmedabad, India</div>
                        </div>
                    </div>
                    <ul class="bullet-list">
                        <li>Engineered and deployed a production CRM SaaS platform (<code>glassentials.in</code>) for end-to-end customer, lead, and project operations.</li>
                        <li>Built and deployed a production HRMS platform (<code>hrms.mulzon.tech</code>) covering employee lifecycle, attendance, shift rules, leave workflows, and payroll.</li>
                        <li>Developed scalable REST APIs, business logic, and relational data models in MySQL and PostgreSQL for multi-tenant applications.</li>
                        <li>Built multi-tenant architecture enforcing organization-level data isolation and role-based access control.</li>
                        <li>Managed Linux VPS deployments using Nginx, Gunicorn, systemd, and MySQL, and shipped fixes across backend, database, authentication, and UI layers.</li>
                    </ul>
                    <div class="tag-list">
                        <span class="tag">Python</span>
                        <span class="tag">Django 5</span>
                        <span class="tag">Flask</span>
                        <span class="tag">MySQL</span>
                        <span class="tag">PostgreSQL</span>
                        <span class="tag">Nginx</span>
                        <span class="tag">Gunicorn</span>
                        <span class="tag">Linux / systemd</span>
                    </div>
                </article>

                <!-- Interactive Production Systems Stage -->
                <div class="reveal" id="prod-stage">
                    <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 16px; margin-bottom: 18px;">
                        <div>
                            <span class="section-eyebrow" style="margin-bottom: 2px;">Live Production Systems</span>
                            <h3 style="font-size: 1.25rem; font-weight: 700; letter-spacing: -0.02em;">Interactive Product Showcase</h3>
                        </div>
                        <div class="segmented-control" role="tablist" aria-label="Switch production system" data-tab-control="prod-stage">
                            <span class="segmented-thumb" aria-hidden="true"></span>
                            <button type="button" class="segmented-btn active" role="tab" aria-selected="true" data-tab="crm">01 &middot; GlassEntials CRM</button>
                            <button type="button" class="segmented-btn" role="tab" aria-selected="false" data-tab="hrms">02 &middot; Mulzon HRMS</button>
                        </div>
                    </div>

                    <!-- Tab 1: GlassEntials CRM -->
                    <div class="studio-stage tab-panel" data-tab-panel="crm" role="tabpanel">
                        <div class="stage-grid">
                            <div class="stage-media-shell">
                                {browser_window("https://glassentials.in/home", "CRM", "jpeg", "GlassEntials CRM production dashboard showing customer, project, and lead workflows", 1600, 813, lazy=False, crop_chrome=True)}
                            </div>
                            <div class="stage-details">
                                <div class="product-meta-bar">
                                    <span class="product-kicker">Flask &middot; SQLAlchemy &middot; MySQL</span>
                                    <span class="status-pill">Live in Production</span>
                                </div>
                                <h3>GlassEntials CRM</h3>
                                <p>Multi-tenant CRM built for glass and mirror business operations &mdash; managing customer directories, lead pipelines, project assignments, task tracking, and expense/payment workflows with soft-delete integrity.</p>
                                <ul class="bullet-list">
                                    <li>Multi-tenant organization isolation &amp; role-based access</li>
                                    <li>Customer lifecycle, follow-up &amp; project assignment logic</li>
                                    <li>Linux VPS deployment behind Nginx &amp; Gunicorn</li>
                                </ul>
                                <div class="tag-list" style="margin-bottom: 20px;">
                                    <span class="tag">Python</span>
                                    <span class="tag">Flask</span>
                                    <span class="tag">SQLAlchemy</span>
                                    <span class="tag">MySQL</span>
                                </div>
                                <a href="https://glassentials.in" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">
                                    Visit glassentials.in {ICONS["external"]}
                                </a>
                            </div>
                        </div>
                    </div>

                    <!-- Tab 2: Mulzon HRMS -->
                    <div class="studio-stage tab-panel" data-tab-panel="hrms" role="tabpanel" hidden>
                        <div class="stage-grid">
                            <div class="stage-media-shell">
                                {browser_window("https://hrms.mulzon.tech/home", "HRMS", "jpeg", "Mulzon HRMS production dashboard showing attendance, workforce status, and leave workflows", 1600, 807, lazy=False, crop_chrome=True)}
                            </div>
                            <div class="stage-details">
                                <div class="product-meta-bar">
                                    <span class="product-kicker">Django 5 &middot; PostgreSQL &middot; RBAC</span>
                                    <span class="status-pill">Live in Production</span>
                                </div>
                                <h3>Mulzon HRMS</h3>
                                <p>Enterprise HR management system automating employee onboarding, shift scheduling, check-in/check-out attendance telemetry, leave balances, and payroll processing under strict RBAC.</p>
                                <ul class="bullet-list">
                                    <li>Shift &amp; attendance rules with conflict-aware allocations</li>
                                    <li>Leave accrual balances, approvals &amp; payroll lifecycle</li>
                                    <li>Department, team &amp; designation RBAC permissions</li>
                                </ul>
                                <div class="tag-list" style="margin-bottom: 20px;">
                                    <span class="tag">Python</span>
                                    <span class="tag">Django 5</span>
                                    <span class="tag">PostgreSQL</span>
                                    <span class="tag">Nginx / systemd</span>
                                </div>
                                <a href="https://hrms.mulzon.tech" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">
                                    Visit hrms.mulzon.tech {ICONS["external"]}
                                </a>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Featured Projects Bento Grid -->
        <section class="section" id="projects" aria-labelledby="proj-heading">
            <div class="container">
                <div class="section-header reveal">
                    <div>
                        <span class="section-eyebrow">02 / Engineering Case Studies</span>
                        <h2 class="section-title" id="proj-heading">Selected Systems &amp; Architecture</h2>
                        <p class="section-subtitle">Systems designed around explicit constraints, measurable behavior, and maintainable architecture.</p>
                    </div>
                    <a href="projects.html" class="text-link">Read All Case Studies {ICONS["arrow-right"]}</a>
                </div>

                <div class="bento-grid">
                    <!-- Flagship Wide Card: Multi-Agent SalesOps Arena -->
                    <article class="project-summary-card card-interactive bento-span-12 reveal" id="salesops-card">
                        <div class="flagship-split">
                            <div class="project-visual">
                                {svg_salesops_diagram()}
                            </div>
                            <div class="project-card-body">
                                <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px; margin-bottom: 12px;">
                                    <span class="section-eyebrow" style="margin-bottom: 0;">Flagship RL System</span>
                                    <div class="segmented-control" role="tablist" aria-label="SalesOps details" data-tab-control="salesops-card" style="padding: 3px;">
                                        <span class="segmented-thumb" aria-hidden="true"></span>
                                        <button type="button" class="segmented-btn active" role="tab" aria-selected="true" data-tab="overview" style="padding: 5px 11px; font-size: 12px;">Overview</button>
                                        <button type="button" class="segmented-btn" role="tab" aria-selected="false" data-tab="arbitration" style="padding: 5px 11px; font-size: 12px;">Arbitration</button>
                                        <button type="button" class="segmented-btn" role="tab" aria-selected="false" data-tab="results" style="padding: 5px 11px; font-size: 12px;">Benchmark</button>
                                    </div>
                                </div>

                                <h3 class="project-card-title">Multi-Agent SalesOps Arena</h3>

                                <div class="tab-panel" data-tab-panel="overview" role="tabpanel">
                                    <p class="project-one-liner">Enterprise multi-agent reinforcement learning environment on OpenEnv optimizing conflicting Sales, Finance, and Compliance goals via Bellman Q-Learning.</p>
                                    <div class="project-problem"><strong>Problem:</strong> Single-objective agents cannot resolve competing revenue, CAC, and regulatory risk constraints in CRM pipelines.</div>
                                </div>

                                <div class="tab-panel" data-tab-panel="arbitration" role="tabpanel" hidden>
                                    <p class="project-one-liner">Three competing agents vote across an 8-action CRM space. The Arbitration Engine applies economy-aware dampeners (<code>risk &gt; 0.65</code> or <code>budget &lt; 20%</code>), Mistral-7B reasoning, and human-in-the-loop conflict resolution.</p>
                                    <div class="project-problem"><strong>Reward Formula:</strong> Revenue &minus; Exponential Budget Cost &minus; Risk Penalty + Alignment Bonus.</div>
                                </div>

                                <div class="tab-panel" data-tab-panel="results" role="tabpanel" hidden>
                                    <p class="project-one-liner">In the repository&rsquo;s 100-episode benchmark, the Multi-Agent RL policy converged to <strong>+4,800.00</strong> average reward (1.60 conversions, 0.30 risk incidents), outperforming Greedy (<strong>-16,327.23</strong>) and Random (<strong>-24,267.75</strong>).</p>
                                    <div class="project-problem"><strong>Competition:</strong> OpenEnv &times; Scaler AI Hackathon 2026 &mdash; National Finalist (Top 800 / 31,000+ teams).</div>
                                </div>

                                <div class="tag-list" style="margin-bottom: 16px;">
                                    <span class="tag">Python</span>
                                    <span class="tag">OpenEnv</span>
                                    <span class="tag">Bellman Q-Learning</span>
                                    <span class="tag">Mistral-7B</span>
                                    <span class="tag">Streamlit</span>
                                </div>
                                <div class="project-actions">
                                    <a href="projects.html#salesops" class="btn btn-primary btn-sm">Full Case Study</a>
                                    <a href="https://github.com/Ratandeep-purohit/Multi-Agent-SalesOps" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">{ICONS["github"]} Repository</a>
                                    <a href="https://huggingface.co/spaces/Ratandeep-purohit/Multi-Agent-SalesOps" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">{ICONS["external"]} Live Demo</a>
                                </div>
                            </div>
                        </div>
                    </article>

                    <!-- Bento Card: Voice Cloning Detection -->
                    <article class="project-summary-card card-interactive bento-span-6 reveal">
                        {browser_window("https://ai-powered-voice-cloning-detection.vercel.app", "voice-clone", "png", "VoiceGuard AI synthetic voice cloning detection and risk analysis web interface", 1920, 869)}
                        <div class="project-card-body">
                            <span class="section-eyebrow" style="margin-bottom: 6px;">Audio Forensics &amp; Security</span>
                            <h3 class="project-card-title">Voice Cloning Detection &amp; Prevention</h3>
                            <p class="project-one-liner">Full-stack synthetic speech detection platform pairing AASIST PyTorch inference with a deterministic risk and policy engine.</p>
                            <div class="project-problem"><strong>Key Decision:</strong> Separated probabilistic ML inference from deterministic Risk (<code>SAFE</code>&ndash;<code>CRITICAL</code>) and Policy enforcement with RBAC &amp; WebSockets.</div>
                            <div class="tag-list" style="margin-bottom: 16px;">
                                <span class="tag">PyTorch</span>
                                <span class="tag">AASIST</span>
                                <span class="tag">FastAPI</span>
                                <span class="tag">React / TS</span>
                                <span class="tag">PostgreSQL</span>
                            </div>
                            <div class="project-actions">
                                <a href="projects.html#voice-guard" class="btn btn-primary btn-sm">Case Study</a>
                                <a href="https://github.com/Ratandeep-purohit/AI-Powered-Voice-Cloning-Detection-System" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">{ICONS["github"]} Repo</a>
                                <a href="https://ai-powered-voice-cloning-detection.vercel.app" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">{ICONS["external"]} Live Demo</a>
                            </div>
                        </div>
                    </article>

                    <!-- Bento Card: RELAY AI -->
                    <article class="project-summary-card card-interactive bento-span-6 reveal">
                        <div class="project-visual">
                            {svg_relay_diagram()}
                        </div>
                        <div class="project-card-body">
                            <span class="section-eyebrow" style="margin-bottom: 6px;">Workflow Orchestration Prototype</span>
                            <h3 class="project-card-title">RELAY AI</h3>
                            <p class="project-one-liner">Local-first workflow orchestration platform converting natural-language instructions into validated, human-reviewed, and recoverable execution plans.</p>
                            <div class="project-problem"><strong>Key Decision:</strong> Deterministic planner &amp; policy validation, canonical-snapshot approval stale checks, and FastAPI + SQLite optimistic-version persistence.</div>
                            <div class="tag-list" style="margin-bottom: 16px;">
                                <span class="tag">Next.js</span>
                                <span class="tag">TypeScript</span>
                                <span class="tag">React</span>
                                <span class="tag">FastAPI</span>
                                <span class="tag">SQLite</span>
                            </div>
                            <div class="project-actions">
                                <a href="projects.html#relay-ai" class="btn btn-primary btn-sm">Case Study</a>
                                <a href="https://github.com/Ratandeep-purohit/relay-ai" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">{ICONS["github"]} Repository</a>
                            </div>
                        </div>
                    </article>

                    <!-- Bento Wide Card: Seekora Search Engine -->
                    <article class="project-summary-card card-interactive bento-span-12 reveal">
                        <div class="flagship-split">
                            <div class="project-visual">
                                {svg_seekora_diagram()}
                            </div>
                            <div class="project-card-body">
                                <span class="section-eyebrow" style="margin-bottom: 6px;">Information Retrieval &amp; Crawling</span>
                                <h3 class="project-card-title">Seekora &mdash; Intelligent Search Engine</h3>
                                <p class="project-one-liner">Two-stage federated search engine combining weighted MySQL inverted indexing with a rate-limited, <code>robots.txt</code>-compliant live crawler.</p>
                                <div class="project-problem"><strong>Architecture:</strong> NLP query pipeline (spell check, stopwords, stemming) &rarr; SQL weighted ranking (10&times; title, 5&times; meta, 3&times; alt) &rarr; 10-worker live crawl fallback.</div>
                                <div class="tag-list" style="margin-bottom: 16px;">
                                    <span class="tag">Django REST</span>
                                    <span class="tag">MySQL</span>
                                    <span class="tag">React / TS</span>
                                    <span class="tag">NLP</span>
                                    <span class="tag">ThreadPool</span>
                                </div>
                                <div class="project-actions">
                                    <a href="projects.html#seekora" class="btn btn-primary btn-sm">Case Study</a>
                                    <a href="https://github.com/Ratandeep-purohit/Seekora" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">{ICONS["github"]} Repository</a>
                                </div>
                            </div>
                        </div>
                    </article>
                </div>
            </div>
        </section>

        <!-- Technical Skills Overview -->
        <section class="section section-subtle" id="skills" aria-labelledby="skills-heading">
            <div class="container">
                <div class="section-header reveal">
                    <div>
                        <span class="section-eyebrow">03 / Capabilities</span>
                        <h2 class="section-title" id="skills-heading">Technical Stack</h2>
                        <p class="section-subtitle">Core technologies used across production deployments, backend services, and applied AI projects.</p>
                    </div>
                    <a href="skills.html" class="text-link">Full Skills Breakdown {ICONS["arrow-right"]}</a>
                </div>

                <div class="grid-3">
                    <div class="card card-interactive reveal">
                        <h3 style="font-size: 1rem; font-weight: 700; margin-bottom: 12px;">Languages &amp; Backend</h3>
                        <div class="tag-list">
                            <span class="tag">Python</span>
                            <span class="tag">Java</span>
                            <span class="tag">JavaScript / TS</span>
                            <span class="tag">SQL</span>
                            <span class="tag">Django / DRF</span>
                            <span class="tag">Flask</span>
                            <span class="tag">FastAPI</span>
                            <span class="tag">REST APIs</span>
                        </div>
                    </div>

                    <div class="card card-interactive reveal">
                        <h3 style="font-size: 1rem; font-weight: 700; margin-bottom: 12px;">Databases &amp; Infrastructure</h3>
                        <div class="tag-list">
                            <span class="tag">MySQL</span>
                            <span class="tag">PostgreSQL</span>
                            <span class="tag">SQLite</span>
                            <span class="tag">Redis</span>
                            <span class="tag">Linux VPS</span>
                            <span class="tag">Nginx</span>
                            <span class="tag">Gunicorn</span>
                            <span class="tag">Docker</span>
                            <span class="tag">GitHub Actions</span>
                        </div>
                    </div>

                    <div class="card card-interactive reveal">
                        <h3 style="font-size: 1rem; font-weight: 700; margin-bottom: 12px;">Frontend &amp; AI/ML</h3>
                        <div class="tag-list">
                            <span class="tag">React</span>
                            <span class="tag">Next.js</span>
                            <span class="tag">Tailwind CSS</span>
                            <span class="tag">PyTorch</span>
                            <span class="tag">XGBoost</span>
                            <span class="tag">Scikit-learn</span>
                            <span class="tag">LangChain</span>
                            <span class="tag">LangGraph</span>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Achievements & Education Summary -->
        <section class="section" aria-labelledby="recognition-heading">
            <div class="container">
                <div class="section-header reveal">
                    <div>
                        <span class="section-eyebrow">04 / Recognition &amp; Education</span>
                        <h2 class="section-title" id="recognition-heading">Achievements &amp; Academic Background</h2>
                    </div>
                </div>

                <div class="grid-2">
                    <article class="card card-interactive reveal">
                        <span class="section-eyebrow">National Competition</span>
                        <h3 style="font-size: 1.125rem; font-weight: 700; margin-bottom: 8px;">OpenEnv &times; Scaler AI Hackathon 2026 &mdash; National Finalist</h3>
                        <p style="font-size: 0.9375rem; color: var(--text-secondary); margin-bottom: 16px;">
                            Selected in the Top 800 finalist teams out of 31,000+ registered teams (Team RDJ) for the national finale in Bangalore (April 25&ndash;26, 2026), co-hosted with Meta, PyTorch, Hugging Face, and Scaler.
                        </p>
                        <a href="achievements.html" class="text-link">View Achievements &amp; Certifications {ICONS["arrow-right"]}</a>
                    </article>

                    <article class="card card-interactive reveal">
                        <span class="section-eyebrow">Education</span>
                        <h3 style="font-size: 1.125rem; font-weight: 700; margin-bottom: 14px;">Computer Applications Degrees</h3>
                        <dl class="dl-grid">
                            <div class="dl-row">
                                <dt>2025 &ndash; 2027</dt>
                                <dd><strong>MCA</strong>, Silver Oak University, Ahmedabad (CGPA: 8.53)</dd>
                            </div>
                            <div class="dl-row">
                                <dt>2022 &ndash; 2025</dt>
                                <dd><strong>BCA</strong>, Shree Jain PG College, Bikaner / MGSU (CGPA: 7.72)</dd>
                            </div>
                        </dl>
                    </article>
                </div>
            </div>
        </section>

        <!-- Contact Callout -->
        <section class="section section-subtle" aria-labelledby="cta-heading">
            <div class="container">
                <div class="card reveal" style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 24px; padding: 34px;">
                    <div>
                        <h2 class="section-title" id="cta-heading" style="font-size: 1.5rem;">Have an engineering opportunity or a challenging problem to solve?</h2>
                        <p class="section-subtitle" style="margin-top: 6px;">Let&rsquo;s connect. Available for Backend, Full-Stack, and Applied AI Software Engineering roles.</p>
                    </div>
                    <div style="display: flex; flex-wrap: wrap; gap: 12px;">
                        <a href="mailto:{EMAIL}" class="btn btn-primary">{ICONS["mail"]} Email Me</a>
                        <a href="contact.html" class="btn btn-secondary">Contact Details</a>
                    </div>
                </div>
            </div>
        </section>
"""

ABOUT_CONTENT = f"""
        <section class="page-header">
            <div class="container">
                <span class="section-eyebrow">About</span>
                <h1 class="page-title">Engineering Background &amp; Approach</h1>
                <p class="page-lead">Software Engineer focused on backend architecture, multi-tenant web applications, Linux production operations, and applied AI/ML systems.</p>
            </div>
        </section>

        <section class="section">
            <div class="container grid-2" style="align-items: start;">
                <div class="prose">
                    <h2 class="section-title" style="font-size: 1.375rem; margin-bottom: 16px;">Background &amp; Current Work</h2>
                    <p>
                        I am a Software Engineer currently working as <strong>Software Engineer I at GlassEntials</strong>, while completing my Master of Computer Applications (MCA) at Silver Oak University. Previously, I earned my Bachelor of Computer Applications (BCA) from Shree Jain PG College, Bikaner (Maharaja Ganga Singh University).
                    </p>
                    <p>
                        In my professional role, I build and operate production web software rather than prototypes. I have engineered and deployed both an industry-specific CRM platform (<code>glassentials.in</code>) and an enterprise HRMS platform (<code>hrms.mulzon.tech</code>), handling REST API design, MySQL and PostgreSQL schema modeling, multi-tenant data isolation, authentication, and Linux VPS deployment under Nginx, Gunicorn, and systemd.
                    </p>
                    <p>
                        Alongside backend and full-stack product engineering, I build applied AI/ML systems with an emphasis on deterministic guardrails, explainability, and clean architecture &mdash; ranging from multi-agent reinforcement learning environments to voice anti-spoofing detection and workflow validation engines.
                    </p>
                </div>

                <aside class="card">
                    <h2 style="font-size: 1rem; font-weight: 600; margin-bottom: 16px;">Snapshot</h2>
                    <dl class="dl-grid">
                        <div class="dl-row">
                            <dt>Current Role</dt>
                            <dd>Software Engineer I, GlassEntials</dd>
                        </div>
                        <div class="dl-row">
                            <dt>Primary Stack</dt>
                            <dd>Python, Django, Flask, FastAPI, React, TypeScript, MySQL, PostgreSQL</dd>
                        </div>
                        <div class="dl-row">
                            <dt>Infrastructure</dt>
                            <dd>Linux VPS, Nginx, Gunicorn, systemd, Docker, GitHub Actions</dd>
                        </div>
                        <div class="dl-row">
                            <dt>Education</dt>
                            <dd>MCA (8.53 CGPA), BCA (7.72 CGPA)</dd>
                        </div>
                        <div class="dl-row">
                            <dt>Location</dt>
                            <dd>Bengaluru / Ahmedabad, India</dd>
                        </div>
                    </dl>
                </aside>
            </div>
        </section>

        <section class="section section-subtle">
            <div class="container">
                <div class="section-header">
                    <div>
                        <span class="section-eyebrow">Engineering Principles</span>
                        <h2 class="section-title">How I Approach Software Systems</h2>
                    </div>
                </div>

                <div class="grid-2">
                    <div class="card">
                        <h3 style="font-size: 1.0625rem; font-weight: 600; margin-bottom: 8px;">Clear Separation of Concerns</h3>
                        <p style="font-size: 0.9375rem; color: var(--text-secondary);">Keep HTTP routing, validation schemas, domain logic, and persistence layers cleanly decoupled so systems remain testable and safe to change as requirements evolve.</p>
                    </div>
                    <div class="card">
                        <h3 style="font-size: 1.0625rem; font-weight: 600; margin-bottom: 8px;">Data Isolation &amp; Access Control</h3>
                        <p style="font-size: 0.9375rem; color: var(--text-secondary);">Treat organization-level multi-tenancy, server-side RBAC, soft-delete integrity, and input validation as foundational backend invariants rather than afterthoughts.</p>
                    </div>
                    <div class="card">
                        <h3 style="font-size: 1.0625rem; font-weight: 600; margin-bottom: 8px;">Deterministic Boundaries Around AI</h3>
                        <p style="font-size: 0.9375rem; color: var(--text-secondary);">Use ML and LLM components where probabilistic reasoning helps, while keeping policy decisions, risk thresholds, validation, and state transitions deterministic and auditable.</p>
                    </div>
                    <div class="card">
                        <h3 style="font-size: 1.0625rem; font-weight: 600; margin-bottom: 8px;">End-to-End Production Ownership</h3>
                        <p style="font-size: 0.9375rem; color: var(--text-secondary);">Take responsibility from database schema migrations and API contracts through Nginx/Gunicorn deployment, process management, and diagnosing live production defects.</p>
                    </div>
                </div>
            </div>
        </section>
"""

EXPERIENCE_CONTENT = f"""
        <section class="page-header">
            <div class="container">
                <span class="section-eyebrow">Career &amp; Education</span>
                <h1 class="page-title">Professional Experience</h1>
                <p class="page-lead">Production software engineering experience, deployed SaaS platforms, and academic background.</p>
            </div>
        </section>

        <section class="section">
            <div class="container">
                <span class="section-eyebrow">Industry Experience</span>
                <article class="experience-block" style="margin-bottom: 32px;">
                    <div class="experience-header">
                        <div>
                            <h2 class="experience-role">Software Engineer I</h2>
                            <p class="experience-company">GlassEntials &middot; Full-Time</p>
                        </div>
                        <div class="experience-meta">
                            <div>March 2026 &ndash; Present</div>
                            <div>Ahmedabad, India</div>
                        </div>
                    </div>

                    <ul class="bullet-list">
                        <li>Engineered and deployed a production CRM SaaS platform (<code>glassentials.in</code>) supporting customer, lead, project, task, and finance operations.</li>
                        <li>Built and deployed a production HRMS platform (<code>hrms.mulzon.tech</code>) covering employee lifecycle, attendance tracking, shift management, leave workflows, and payroll administration.</li>
                        <li>Developed scalable REST APIs, core business logic, and normalized MySQL and PostgreSQL data models for production web applications.</li>
                        <li>Implemented multi-tenant architecture enforcing organization-level data isolation and role-based access control (RBAC).</li>
                        <li>Managed Linux VPS deployments using Nginx, Gunicorn, systemd services, and MySQL administration.</li>
                        <li>Debugged and shipped production fixes across backend services, SQL queries, authentication flows, and frontend interfaces.</li>
                    </ul>

                    <div class="tag-list">
                        <span class="tag">Python</span>
                        <span class="tag">Django 5</span>
                        <span class="tag">Flask</span>
                        <span class="tag">SQLAlchemy</span>
                        <span class="tag">MySQL</span>
                        <span class="tag">PostgreSQL</span>
                        <span class="tag">REST APIs</span>
                        <span class="tag">Multi-Tenant RBAC</span>
                        <span class="tag">Linux VPS</span>
                        <span class="tag">Nginx</span>
                        <span class="tag">Gunicorn</span>
                        <span class="tag">systemd</span>
                    </div>
                </article>

                <h2 class="section-title" style="font-size: 1.375rem; margin-bottom: 20px;">Production Systems Built &amp; Shipped</h2>
                <div class="grid-2">
                    <article class="product-showcase-card card-interactive">
                        {browser_window("https://glassentials.in/home", "CRM", "jpeg", "GlassEntials CRM production interface", 1600, 813, lazy=False, crop_chrome=True)}
                        <div class="product-content">
                            <div class="product-meta-bar">
                                <span class="product-kicker">Flask &middot; SQLAlchemy &middot; MySQL</span>
                                <span class="status-pill">Live</span>
                            </div>
                            <h3>GlassEntials CRM</h3>
                            <p>Built for glass and mirror business operations. Handles customer directories, lead tracking, project/task assignments, expense approvals, payment tracking, and soft-delete data retention.</p>
                            <div class="product-footer">
                                <a href="https://glassentials.in" target="_blank" rel="noopener noreferrer" class="text-link">
                                    glassentials.in {ICONS["external"]}
                                </a>
                            </div>
                        </div>
                    </article>

                    <article class="product-showcase-card card-interactive">
                        {browser_window("https://hrms.mulzon.tech/home", "HRMS", "jpeg", "Mulzon HRMS production interface", 1600, 807, lazy=False, crop_chrome=True)}
                        <div class="product-content">
                            <div class="product-meta-bar">
                                <span class="product-kicker">Django 5 &middot; PostgreSQL &middot; RBAC</span>
                                <span class="status-pill">Live</span>
                            </div>
                            <h3>Mulzon HRMS</h3>
                            <p>Built on Django 5 with PostgreSQL to manage workforce hierarchies, bulk onboarding imports, shift rules, check-in/check-out attendance, leave approvals, and payroll workflows.</p>
                            <div class="product-footer">
                                <a href="https://hrms.mulzon.tech" target="_blank" rel="noopener noreferrer" class="text-link">
                                    hrms.mulzon.tech {ICONS["external"]}
                                </a>
                            </div>
                        </div>
                    </article>
                </div>
            </div>
        </section>

        <section class="section section-subtle">
            <div class="container">
                <span class="section-eyebrow">Education</span>
                <h2 class="section-title" style="margin-bottom: 24px;">Academic Background</h2>
                <div class="grid-2">
                    <article class="card">
                        <div style="display: flex; justify-content: space-between; gap: 12px; margin-bottom: 8px;">
                            <h3 style="font-size: 1.125rem; font-weight: 600;">Master of Computer Applications (MCA)</h3>
                            <span class="tag tag-accent">2025 &ndash; 2027</span>
                        </div>
                        <p style="font-size: 0.9375rem; font-weight: 500; color: var(--text-primary); margin-bottom: 6px;">Silver Oak University, Ahmedabad</p>
                        <p style="font-size: 0.875rem; color: var(--text-secondary);">CGPA: <strong>8.53</strong> &middot; Coursework and applied project work in software engineering, system architecture, databases, and artificial intelligence.</p>
                    </article>

                    <article class="card">
                        <div style="display: flex; justify-content: space-between; gap: 12px; margin-bottom: 8px;">
                            <h3 style="font-size: 1.125rem; font-weight: 600;">Bachelor of Computer Applications (BCA)</h3>
                            <span class="tag">2022 &ndash; 2025</span>
                        </div>
                        <p style="font-size: 0.9375rem; font-weight: 500; color: var(--text-primary); margin-bottom: 6px;">Shree Jain PG College, Bikaner (Maharaja Ganga Singh University)</p>
                        <p style="font-size: 0.875rem; color: var(--text-secondary);">CGPA: <strong>7.72</strong> &middot; Core foundations in Data Structures, Algorithms, Object-Oriented Programming, DBMS, and Operating Systems.</p>
                    </article>
                </div>
            </div>
        </section>
"""

PROJECTS_CONTENT = f"""
        <section class="page-header">
            <div class="container">
                <span class="section-eyebrow">Projects &amp; Case Studies</span>
                <h1 class="page-title">Technical Case Studies</h1>
                <p class="page-lead">Architectural breakdowns of selected software systems, detailing problem framing, implementation choices, trade-offs, and verified outcomes.</p>
            </div>
        </section>

        <section class="section">
            <div class="container">
                <div class="segmented-control" role="group" aria-label="Filter projects by domain" data-filter-group style="margin-bottom: 36px;">
                    <span class="segmented-thumb" aria-hidden="true"></span>
                    <button type="button" class="segmented-btn active" data-filter="all" aria-pressed="true">All Systems</button>
                    <button type="button" class="segmented-btn" data-filter="ai" aria-pressed="false">AI / ML &amp; Agents</button>
                    <button type="button" class="segmented-btn" data-filter="backend" aria-pressed="false">Backend &amp; Architecture</button>
                    <button type="button" class="segmented-btn" data-filter="fullstack" aria-pressed="false">Full Stack</button>
                </div>

                <div class="case-studies-stack">

                    <!-- 1. Multi-Agent SalesOps Arena -->
                    <article class="case-study" id="salesops" data-project-item data-categories="ai backend">
                        <header class="case-study-header">
                            <div>
                                <span class="section-eyebrow">Case Study 01 &middot; Multi-Agent Reinforcement Learning</span>
                                <h2 class="case-study-title">Multi-Agent SalesOps Arena</h2>
                                <p class="case-study-subtitle">An OpenEnv reinforcement learning environment modeling competing Sales, Finance, and Compliance incentives with Bellman Q-Learning and human-in-the-loop arbitration.</p>
                            </div>
                            <div class="case-study-links">
                                <a href="https://github.com/Ratandeep-purohit/Multi-Agent-SalesOps" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">{ICONS["github"]} GitHub</a>
                                <a href="https://huggingface.co/spaces/Ratandeep-purohit/Multi-Agent-SalesOps" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">{ICONS["external"]} Live Demo</a>
                            </div>
                        </header>

                        <figure class="case-study-diagram">
                            {svg_salesops_diagram()}
                            <figcaption>System flow: CRM lead state enters three competing utility agents, passes through weighted arbitration with budget/risk dampeners, and updates policy weights via Bellman Q-Learning.</figcaption>
                        </figure>

                        <div class="case-study-grid">
                            <div class="case-study-block">
                                <h3>Problem Statement</h3>
                                <p>Enterprise sales operations balance conflicting goals: Sales pushes deal volume, Finance protects Customer Acquisition Cost and budget reserves, and Compliance prevents regulatory risk. Single-agent policies tend to collapse into either overly aggressive spending or overly conservative rejections.</p>
                            </div>
                            <div class="case-study-block">
                                <h3>Architecture &amp; Environment</h3>
                                <p>Built on OpenEnv with a continuous lead observation space (<code>deal_value</code>, <code>risk_score</code>, <code>lead_score</code>, <code>urgency</code>, <code>acquisition_cost</code>) and an 8-action discrete space (<code>pursue_lead</code>, <code>nurture_lead</code>, <code>reject_lead</code>, <code>escalate_to_enterprise</code>, <code>offer_discount</code>, <code>request_more_info</code>, <code>notify_compliance</code>, <code>schedule_demo</code>).</p>
                            </div>
                            <div class="case-study-block">
                                <h3>Engineering Decisions &amp; Arbitration</h3>
                                <p>Rather than averaging objectives upfront, each specialized agent argues its local incentive with a confidence score. The Arbitration Engine applies economy-aware dampeners (suppressing Sales weights when <code>risk_score &gt; 0.65</code> or <code>budget_remaining &lt; 20%</code>) and supports Mistral-7B reasoning plus human-in-the-loop conflict resolution.</p>
                            </div>
                            <div class="case-study-block">
                                <h3>Reward Shaping &amp; Results</h3>
                                <p>Dynamic reward calculation (<code>Revenue - Exponential Budget Cost - Risk Penalty + Alignment Bonus</code>) drives JSON-persisted Bellman Q-table updates across Easy, Medium, and Hard crisis tasks. In the repository&rsquo;s 100-episode benchmark, the Multi-Agent RL policy achieved <strong>+4,800.00</strong> average reward (1.60 conversions, 0.30 risk incidents) versus <strong>-16,327.23</strong> for Greedy and <strong>-24,267.75</strong> for Random baselines.</p>
                            </div>
                        </div>

                        <footer class="case-study-footer">
                            <div class="tag-list">
                                <span class="tag">Python</span>
                                <span class="tag">OpenEnv</span>
                                <span class="tag">Bellman Q-Learning</span>
                                <span class="tag">Mistral-7B</span>
                                <span class="tag">Streamlit</span>
                                <span class="tag">Docker</span>
                            </div>
                            <span style="font-size: 0.8125rem; color: var(--text-muted);">Role: Sole author &mdash; environment design, arbitration, reward shaping, benchmark &amp; UI</span>
                        </footer>
                    </article>

                    <!-- 2. RELAY AI -->
                    <article class="case-study" id="relay-ai" data-project-item data-categories="ai backend fullstack">
                        <header class="case-study-header">
                            <div>
                                <span class="section-eyebrow">Case Study 02 &middot; Workflow Orchestration Prototype</span>
                                <h2 class="case-study-title">RELAY AI</h2>
                                <p class="case-study-subtitle">A local-first workflow orchestration platform translating natural-language instructions into structured, dependency-checked, human-reviewed execution plans.</p>
                            </div>
                            <div class="case-study-links">
                                <a href="https://github.com/Ratandeep-purohit/relay-ai" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">{ICONS["github"]} GitHub</a>
                            </div>
                        </header>

                        <figure class="case-study-diagram">
                            {svg_relay_diagram()}
                            <figcaption>RELAY AI pipeline: deterministic local rule planning, structural/policy validation, canonical-snapshot human review, immutable dry-run execution, and FastAPI + SQLite persistence.</figcaption>
                        </figure>

                        <div class="case-study-grid">
                            <div class="case-study-block">
                                <h3>Problem Statement</h3>
                                <p>Teams receive operational requests as unstructured messages and manually translate them into tasks, approvals, and follow-ups. Generic LLM wrappers risk silent hallucinations, missing dependencies, or executing sensitive steps without explicit human sign-off.</p>
                            </div>
                            <div class="case-study-block">
                                <h3>Technical Implementation</h3>
                                <p>Built with Next.js, React, and TypeScript on the frontend (<code>src/lib/planning/</code>, <code>validation/</code>, <code>execution/</code>) backed by a local FastAPI + SQLite persistence service. The planner extracts intents, roles, dependencies, and clarification questions deterministically, isolating future LLM provider interfaces.</p>
                            </div>
                            <div class="case-study-block">
                                <h3>Key Engineering Decisions</h3>
                                <p>Enforced strict workflow safety boundaries: structural validation detects cycles and missing inputs; human review captures a canonical workflow snapshot and marks prior approvals stale on material edits; dry-run runs freeze step snapshots with deterministic integrity fingerprints, 0&ndash;3 bounded retries, and dependency-safe manual recovery.</p>
                            </div>
                            <div class="case-study-block">
                                <h3>Honest Scope &amp; Current Status</h3>
                                <p>Currently a <strong>local prototype</strong> (Phases 1&ndash;7 implemented with automated Node tests for planning, validation, approval, and execution). Backend updates use optimistic version checks with automatic read-only localStorage recovery if the API is unreachable; external SaaS integrations and production multi-tenant auth are intentionally deferred.</p>
                            </div>
                        </div>

                        <footer class="case-study-footer">
                            <div class="tag-list">
                                <span class="tag">Next.js</span>
                                <span class="tag">React</span>
                                <span class="tag">TypeScript</span>
                                <span class="tag">Tailwind CSS</span>
                                <span class="tag">Python</span>
                                <span class="tag">FastAPI</span>
                                <span class="tag">SQLite</span>
                            </div>
                            <span style="font-size: 0.8125rem; color: var(--text-muted);">Role: Architecture, planner/validation/execution engines, FastAPI persistence &amp; tests</span>
                        </footer>
                    </article>

                    <!-- 3. Voice Cloning Detection -->
                    <article class="case-study" id="voice-guard" data-project-item data-categories="ai backend fullstack">
                        <header class="case-study-header">
                            <div>
                                <span class="section-eyebrow">Case Study 03 &middot; Audio Forensics &amp; Security</span>
                                <h2 class="case-study-title">AI-Powered Voice Cloning Detection &amp; Prevention System</h2>
                                <p class="case-study-subtitle">A security platform pairing AASIST deep learning voice spoofing detection with deterministic risk scoring, policy enforcement, and analyst alert workflows.</p>
                            </div>
                            <div class="case-study-links">
                                <a href="https://github.com/Ratandeep-purohit/AI-Powered-Voice-Cloning-Detection-System" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">{ICONS["github"]} GitHub</a>
                                <a href="https://ai-powered-voice-cloning-detection.vercel.app" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">{ICONS["external"]} Live Demo</a>
                            </div>
                        </header>

                        <figure class="case-study-diagram">
                            {browser_window("https://ai-powered-voice-cloning-detection.vercel.app", "voice-clone", "png", "VoiceGuard AI synthetic speech analysis and risk scoring dashboard", 1920, 869)}
                            <figcaption>Frontend interface for live audio spoofing probability analysis and policy response states. Click image to expand.</figcaption>
                        </figure>

                        <div class="case-study-grid">
                            <div class="case-study-block">
                                <h3>Problem Statement</h3>
                                <p>Synthetic voice cloning enables executive impersonation and social engineering over audio channels. Security teams need not just a raw model score, but validated audio intake, repeatable risk classification, policy-controlled holds, and auditable investigation workflows.</p>
                            </div>
                            <div class="case-study-block">
                                <h3>Architecture &amp; Stack</h3>
                                <p>React + TypeScript + Vite + Tailwind frontend communicating with a FastAPI + SQLAlchemy + Alembic + PostgreSQL backend, using PyTorch, torchaudio, librosa, and WebRTC VAD for audio preprocessing and AASIST-family anti-spoofing inference, plus WebSockets for live analysis updates.</p>
                            </div>
                            <div class="case-study-block">
                                <h3>Security &amp; Engineering Decisions</h3>
                                <p>Separated the probabilistic ML signal from a deterministic <strong>Risk Engine</strong> (<code>SAFE</code> to <code>CRITICAL</code>) and <strong>Policy Engine</strong> so enforcement cannot be bypassed by an LLM copilot (kept strictly advisory). Implemented JWT + Argon2 auth, server-side RBAC, organization isolation, request correlation IDs, and readiness probes.</p>
                            </div>
                            <div class="case-study-block">
                                <h3>Challenges &amp; Verification</h3>
                                <p>Handled external AASIST checkpoint loading cleanly outside Git for Hugging Face Docker Spaces and Render/Vercel split deployment, paired with Phase 12/13 validation scripts checking pipeline readiness, FFmpeg availability, and frontend build/lint/test gates.</p>
                            </div>
                        </div>

                        <footer class="case-study-footer">
                            <div class="tag-list">
                                <span class="tag">PyTorch</span>
                                <span class="tag">AASIST</span>
                                <span class="tag">FastAPI</span>
                                <span class="tag">PostgreSQL</span>
                                <span class="tag">WebSockets</span>
                                <span class="tag">React / TypeScript</span>
                                <span class="tag">Docker</span>
                            </div>
                            <span style="font-size: 0.8125rem; color: var(--text-muted);">Deployment: Vercel (Frontend) &amp; Render / HF Docker Space (Backend)</span>
                        </footer>
                    </article>

                    <!-- 4. Seekora -->
                    <article class="case-study" id="seekora" data-project-item data-categories="backend fullstack">
                        <header class="case-study-header">
                            <div>
                                <span class="section-eyebrow">Case Study 04 &middot; Information Retrieval &amp; Crawling</span>
                                <h2 class="case-study-title">Seekora &mdash; Intelligent Search Engine</h2>
                                <p class="case-study-subtitle">A two-stage federated search system combining weighted MySQL inverted indexing with a compliant, rate-limited live discovery crawler.</p>
                            </div>
                            <div class="case-study-links">
                                <a href="https://github.com/Ratandeep-purohit/Seekora" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">{ICONS["github"]} GitHub</a>
                            </div>
                        </header>

                        <figure class="case-study-diagram">
                            {svg_seekora_diagram()}
                            <figcaption>Two-stage search architecture: NLP query processing queries the local MySQL index first and triggers parallel robots.txt-compliant live crawling when local hits fall below threshold.</figcaption>
                        </figure>

                        <div class="case-study-grid">
                            <div class="case-study-block">
                                <h3>Problem Statement</h3>
                                <p>Custom search indexes return empty results for unseen topics unless backed by live discovery, whereas naive web scrapers trigger IP bans, duplicate URLs, and ignore <code>robots.txt</code> rules.</p>
                            </div>
                            <div class="case-study-block">
                                <h3>Technical Implementation</h3>
                                <p>Built with Django REST Framework and MySQL on the backend and React + TypeScript + TanStack Query on the frontend. Implements an NLP query processor (spell correction, stopword removal, stemming) and weighted SQL ranking (Title 10&times;, Meta 5&times;, Alt text 3&times;, Body 1&times;, 24h freshness 1.2&times;).</p>
                            </div>
                            <div class="case-study-block">
                                <h3>Crawler Reliability &amp; Ethics</h3>
                                <p>When local index hits are fewer than 10, a 10-worker <code>ThreadPoolExecutor</code> discovers candidate URLs, checks <code>urllib.robotparser</code> permissions, enforces a 1 req/sec per-host rate limit with exponential backoff, normalizes redirects, and indexes web, image, and video metadata.</p>
                            </div>
                            <div class="case-study-block">
                                <h3>Outcomes</h3>
                                <p>Returns federated Web, Images, and Videos views alongside live query execution latency and crawl telemetry (URLs discovered, crawled, blocked, and failed) without fabricated results.</p>
                            </div>
                        </div>

                        <footer class="case-study-footer">
                            <div class="tag-list">
                                <span class="tag">Python</span>
                                <span class="tag">Django REST</span>
                                <span class="tag">MySQL</span>
                                <span class="tag">React</span>
                                <span class="tag">TypeScript</span>
                                <span class="tag">TanStack Query</span>
                            </div>
                            <span style="font-size: 0.8125rem; color: var(--text-muted);">Role: Crawler engine, NLP query processor, ranking schema &amp; React client</span>
                        </footer>
                    </article>

                    <!-- 5. BURNOUT-X (AETHER) -->
                    <article class="case-study" id="burnout-x" data-project-item data-categories="ai fullstack">
                        <header class="case-study-header">
                            <div>
                                <span class="section-eyebrow">Case Study 05 &middot; Applied Machine Learning</span>
                                <h2 class="case-study-title">BURNOUT-X (AETHER)</h2>
                                <p class="case-study-subtitle">An explainable machine learning service for predicting burnout risk using multi-modal behavioral features, XGBoost, and SHAP attribution.</p>
                            </div>
                            <div class="case-study-links">
                                <a href="https://github.com/Ratandeep-purohit/AETHER" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">{ICONS["github"]} GitHub</a>
                            </div>
                        </header>

                        <figure class="case-study-diagram">
                            {browser_window("github.com/Ratandeep-purohit/AETHER", "burnout-x", "png", "BURNOUT-X web application interface", 1024, 472)}
                            <figcaption>BURNOUT-X dashboard exposing predicted risk tiers and feature attribution outputs. Click image to expand.</figcaption>
                        </figure>

                        <div class="case-study-grid">
                            <div class="case-study-block">
                                <h3>Problem Statement</h3>
                                <p>Black-box risk scores are difficult for individuals or HR teams to act on because they hide which workload or recovery factors are driving the prediction.</p>
                            </div>
                            <div class="case-study-block">
                                <h3>ML Pipeline &amp; Explainability</h3>
                                <p>Constructed a 50+ feature engineering pipeline across lifestyle, work intensity, digital activity, and self-reported stress signals (including sleep debt, strain index, and burnout velocity), trained an XGBoost 4-class classifier with 5-fold stratified CV (85.3% validation accuracy, 0.839 F1 in project training runs), and surfaced per-prediction SHAP TreeExplainer attributions via FastAPI.</p>
                            </div>
                        </div>

                        <footer class="case-study-footer">
                            <div class="tag-list">
                                <span class="tag">Python</span>
                                <span class="tag">FastAPI</span>
                                <span class="tag">XGBoost</span>
                                <span class="tag">SHAP</span>
                                <span class="tag">Scikit-learn</span>
                                <span class="tag">React</span>
                            </div>
                            <span style="font-size: 0.8125rem; color: var(--text-muted);">Non-diagnostic analytical system; SHAP explanations exposed via REST API</span>
                        </footer>
                    </article>

                </div>

                <!-- Supporting Repositories -->
                <div style="margin-top: 56px;">
                    <span class="section-eyebrow">Additional Engineering Work</span>
                    <h2 class="section-title" style="margin-bottom: 20px;">Supporting Repositories</h2>
                    <div class="grid-3">
                        <article class="card card-interactive">
                            <h3 style="font-size: 1rem; font-weight: 600; margin-bottom: 6px;">LibraTech</h3>
                            <p style="font-size: 0.875rem; color: var(--text-secondary); margin-bottom: 12px;">Flask + SQLAlchemy + MySQL library ERP with circulation tracking, overdue fine calculation, RBAC, and openpyxl reporting.</p>
                            <a href="https://github.com/Ratandeep-purohit/libratech" target="_blank" rel="noopener noreferrer" class="text-link">GitHub {ICONS["external"]}</a>
                        </article>

                        <article class="card card-interactive">
                            <h3 style="font-size: 1rem; font-weight: 600; margin-bottom: 6px;">WASP-Guard</h3>
                            <p style="font-size: 0.875rem; color: var(--text-secondary); margin-bottom: 12px;">Manifest V3 Chrome Extension running client-side Python spam classification inside Gmail via Pyodide WebAssembly.</p>
                            <a href="https://github.com/Ratandeep-purohit/WASP-Guard" target="_blank" rel="noopener noreferrer" class="text-link">GitHub {ICONS["external"]}</a>
                        </article>

                        <article class="card card-interactive">
                            <h3 style="font-size: 1rem; font-weight: 600; margin-bottom: 6px;">Pharmacy Management REST API</h3>
                            <p style="font-size: 0.875rem; color: var(--text-secondary); margin-bottom: 12px;">Modular Flask REST API with JWT authentication, Marshmallow schema validation, MySQL persistence, and RBAC.</p>
                            <a href="https://github.com/Ratandeep-purohit/Pharmacy-Management-System-REST-API-" target="_blank" rel="noopener noreferrer" class="text-link">GitHub {ICONS["external"]}</a>
                        </article>
                    </div>
                </div>
            </div>
        </section>
"""

SKILLS_CONTENT = """
        <section class="page-header">
            <div class="container">
                <span class="section-eyebrow">Technical Capabilities</span>
                <h1 class="page-title">Technical Skills</h1>
                <p class="page-lead">Organized by engineering domain based on production deployments, academic coursework, and open-source project implementations.</p>
            </div>
        </section>

        <section class="section">
            <div class="container">
                <div class="skills-matrix">

                    <div class="skill-group card-interactive">
                        <h3>1. Programming Languages</h3>
                        <p>Primary languages used for backend services, data pipelines, frontend applications, and core CS implementations.</p>
                        <div class="tag-list">
                            <span class="tag">Python</span>
                            <span class="tag">Java</span>
                            <span class="tag">JavaScript</span>
                            <span class="tag">TypeScript</span>
                            <span class="tag">SQL</span>
                            <span class="tag">C++</span>
                        </div>
                    </div>

                    <div class="skill-group card-interactive">
                        <h3>2. Backend Engineering</h3>
                        <p>Designing REST APIs, multi-tenant data access layers, authentication flows, and server-rendered enterprise workflows.</p>
                        <div class="tag-list">
                            <span class="tag">Django</span>
                            <span class="tag">Django REST Framework</span>
                            <span class="tag">Flask</span>
                            <span class="tag">FastAPI</span>
                            <span class="tag">Node.js</span>
                            <span class="tag">SQLAlchemy</span>
                            <span class="tag">REST APIs</span>
                            <span class="tag">JWT &amp; RBAC</span>
                            <span class="tag">WebSockets</span>
                        </div>
                    </div>

                    <div class="skill-group card-interactive">
                        <h3>3. Frontend Development</h3>
                        <p>Building structured, responsive, accessible client interfaces connected to REST and real-time backends.</p>
                        <div class="tag-list">
                            <span class="tag">React</span>
                            <span class="tag">Next.js</span>
                            <span class="tag">HTML5</span>
                            <span class="tag">CSS3</span>
                            <span class="tag">Tailwind CSS</span>
                            <span class="tag">TanStack Query</span>
                        </div>
                    </div>

                    <div class="skill-group card-interactive">
                        <h3>4. AI / Machine Learning</h3>
                        <p>Applied machine learning, audio anti-spoofing, multi-agent RL environments, and agentic LLM orchestration.</p>
                        <div class="tag-list">
                            <span class="tag">PyTorch</span>
                            <span class="tag">TensorFlow</span>
                            <span class="tag">Scikit-learn</span>
                            <span class="tag">XGBoost</span>
                            <span class="tag">SHAP</span>
                            <span class="tag">NLP</span>
                            <span class="tag">LangChain</span>
                            <span class="tag">LangGraph</span>
                            <span class="tag">Generative AI</span>
                        </div>
                    </div>

                    <div class="skill-group card-interactive">
                        <h3>5. Databases &amp; Storage</h3>
                        <p>Relational schema normalization, ORM modeling, indexing, caching, and vector storage.</p>
                        <div class="tag-list">
                            <span class="tag">MySQL</span>
                            <span class="tag">PostgreSQL</span>
                            <span class="tag">SQLite</span>
                            <span class="tag">Redis</span>
                            <span class="tag">Supabase</span>
                            <span class="tag">Vector DB (Qdrant)</span>
                        </div>
                    </div>

                    <div class="skill-group card-interactive">
                        <h3>6. DevOps &amp; Infrastructure</h3>
                        <p>Deploying and maintaining Linux-hosted applications with reverse proxies, process supervisors, containers, and CI/CD.</p>
                        <div class="tag-list">
                            <span class="tag">Linux</span>
                            <span class="tag">Nginx</span>
                            <span class="tag">Gunicorn</span>
                            <span class="tag">systemd</span>
                            <span class="tag">Docker</span>
                            <span class="tag">Git</span>
                            <span class="tag">GitHub Actions</span>
                            <span class="tag">CI/CD</span>
                            <span class="tag">AWS (EC2)</span>
                        </div>
                    </div>

                    <div class="skill-group card-interactive" style="grid-column: 1 / -1;">
                        <h3>7. Engineering Practices</h3>
                        <p>Core software engineering workflows applied across production codebases and collaborative development.</p>
                        <div class="tag-list">
                            <span class="tag">System Design</span>
                            <span class="tag">Database Schema Design</span>
                            <span class="tag">Multi-Tenant Architecture</span>
                            <span class="tag">API Architecture</span>
                            <span class="tag">Software Modularization</span>
                            <span class="tag">Production Debugging</span>
                            <span class="tag">Unit &amp; Integration Testing</span>
                            <span class="tag">Linux VPS Deployment</span>
                        </div>
                    </div>

                </div>
            </div>
        </section>
"""

ACHIEVEMENTS_CONTENT = f"""
        <section class="page-header">
            <div class="container">
                <span class="section-eyebrow">Recognition &amp; Credentials</span>
                <h1 class="page-title">Achievements &amp; Certifications</h1>
                <p class="page-lead">Verified competition milestones and technical coursework completed alongside engineering work.</p>
            </div>
        </section>

        <section class="section">
            <div class="container">
                <span class="section-eyebrow">National Competition</span>
                <article class="achievement-highlight">
                    <div class="achievement-media">
                        <button type="button" class="zoom-trigger" data-zoom-src="photos/finalinhackathon.webp" data-zoom-caption="OpenEnv x Scaler AI Hackathon 2026 — National Finalist (Team RDJ)" aria-label="Expand OpenEnv x Scaler AI Hackathon finalist graphic">
                            {picture("finalinhackathon", "jpeg", "OpenEnv x Scaler AI Hackathon 2026 National Finalist notice for Team RDJ", 673, 670, lazy=False)}
                        </button>
                    </div>
                    <div>
                        <span class="status-pill" style="margin-bottom: 12px;">National Finalist &middot; April 2026</span>
                        <h2 class="section-title" style="font-size: 1.5rem; margin-bottom: 10px;">OpenEnv &times; Scaler AI Hackathon 2026</h2>
                        <p style="font-size: 0.9375rem; font-weight: 600; color: var(--accent); margin-bottom: 12px;">
                            Team RDJ &middot; Top 800 Finalists out of 31,000+ Registered Teams &middot; Bangalore (25&ndash;26 April 2026)
                        </p>
                        <p style="font-size: 0.9375rem; color: var(--text-secondary); margin-bottom: 16px;">
                            Selected for the national finale of India&rsquo;s Biggest AI Hackathon co-hosted by Meta, PyTorch, Hugging Face (OpenEnv), and Scaler School of Technology. Built and submitted <strong>Multi-Agent SalesOps Arena</strong>, an enterprise multi-agent reinforcement learning environment optimizing conflicting CRM incentives under Bellman Q-Learning.
                        </p>
                        <div style="display: flex; flex-wrap: wrap; gap: 10px;">
                            <a href="projects.html#salesops" class="btn btn-primary btn-sm">Read SalesOps Case Study</a>
                            <a href="https://github.com/Ratandeep-purohit/Multi-Agent-SalesOps" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">{ICONS["github"]} View Submission Repo</a>
                        </div>
                    </div>
                </article>
            </div>
        </section>

        <section class="section section-subtle">
            <div class="container">
                <div class="section-header">
                    <div>
                        <span class="section-eyebrow">Verified Credentials</span>
                        <h2 class="section-title">Technical Certifications</h2>
                    </div>
                </div>

                <div class="grid-3">
                    <article class="cert-card card-interactive">
                        <button type="button" class="zoom-trigger" data-zoom-src="photos/langchain-pic.webp" data-zoom-caption="LangChain Academy — Foundation: Introduction to LangGraph - Python" aria-label="Expand LangChain Academy certificate">
                            <div class="cert-media">
                                {picture("langchain-pic", "jpeg", "Certificate of Completion for Foundation: Introduction to LangGraph - Python from LangChain Academy", 1397, 854)}
                            </div>
                        </button>
                        <div class="cert-body">
                            <p class="cert-issuer">LangChain Academy</p>
                            <h3>Foundation: Introduction to LangGraph &ndash; Python</h3>
                            <p>Completed structured training on stateful, graph-based multi-step agent workflows and control flow in Python.</p>
                        </div>
                    </article>

                    <article class="cert-card card-interactive">
                        <button type="button" class="zoom-trigger" data-zoom-src="photos/ratandeep_python-certificate.webp" data-zoom-caption="Scaler Topics — Python Course: Mastering the Essentials (Nov 2025)" aria-label="Expand Scaler Topics Python certificate">
                            <div class="cert-media">
                                {picture("ratandeep_python-certificate", "png", "Scaler Topics Certificate of Excellence in Python Course", 1727, 1276)}
                            </div>
                        </button>
                        <div class="cert-body">
                            <p class="cert-issuer">Scaler Topics &middot; Nov 2025</p>
                            <h3>Python Course: Mastering the Essentials</h3>
                            <p>16 modules and 10 coding challenges covering Python fundamentals, data structures, and modular problem solving.</p>
                        </div>
                    </article>

                    <article class="cert-card card-interactive">
                        <button type="button" class="zoom-trigger" data-zoom-src="photos/Networking.webp" data-zoom-caption="Scaler Topics — Master Computer Networking (Nov 2025)" aria-label="Expand Scaler Topics Networking certificate">
                            <div class="cert-media">
                                {picture("Networking", "jpeg", "Scaler Topics Certificate of Excellence in Computer Networking", 1172, 855)}
                            </div>
                        </button>
                        <div class="cert-body">
                            <p class="cert-issuer">Scaler Topics &middot; Nov 2025</p>
                            <h3>Master Computer Networking</h3>
                            <p>6 modules covering OSI &amp; TCP/IP models, IP addressing, DNS, DHCP, HTTP/HTTPS, and network diagnostics.</p>
                        </div>
                    </article>
                </div>
            </div>
        </section>
"""

CONTACT_CONTENT = f"""
        <section class="page-header">
            <div class="container">
                <span class="section-eyebrow">Contact</span>
                <h1 class="page-title">Get in Touch</h1>
                <p class="page-lead">Have an engineering opportunity or a challenging problem to solve? Let&rsquo;s connect.</p>
            </div>
        </section>

        <section class="section">
            <div class="container contact-grid">
                <div class="contact-list">
                    <div class="contact-item">
                        <div>
                            <span class="contact-item-label">Email</span>
                            <a href="mailto:{EMAIL}" class="contact-item-value">{EMAIL}</a>
                        </div>
                        <div style="display: flex; align-items: center; gap: 10px;">
                            <span id="copy-status" class="copy-feedback" aria-live="polite"></span>
                            <button type="button" class="btn btn-secondary btn-sm" data-copy-email="{EMAIL}">
                                {ICONS["copy"]} Copy Email
                            </button>
                            <a href="mailto:{EMAIL}" class="btn btn-primary btn-sm">Send Email</a>
                        </div>
                    </div>

                    <div class="contact-item">
                        <div>
                            <span class="contact-item-label">LinkedIn</span>
                            <span class="contact-item-value">linkedin.com/in/ratandeep-purohit-ab0309304</span>
                        </div>
                        <a href="{LINKEDIN_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">
                            {ICONS["linkedin"]} Open Profile
                        </a>
                    </div>

                    <div class="contact-item">
                        <div>
                            <span class="contact-item-label">GitHub</span>
                            <span class="contact-item-value">github.com/ratandeep-purohit</span>
                        </div>
                        <a href="{GITHUB_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">
                            {ICONS["github"]} View Repositories
                        </a>
                    </div>

                    <div class="contact-item">
                        <div>
                            <span class="contact-item-label">Portfolio URL</span>
                            <span class="contact-item-value">{BASE_URL}/</span>
                        </div>
                        <a href="{BASE_URL}/" class="btn btn-secondary btn-sm">
                            {ICONS["external"]} Visit
                        </a>
                    </div>
                </div>

                <aside class="card">
                    <h2 style="font-size: 1.125rem; font-weight: 600; margin-bottom: 10px;">Resume &amp; Availability</h2>
                    <p style="font-size: 0.9375rem; color: var(--text-secondary); margin-bottom: 20px;">
                        Open to Software Engineer, Backend Engineer, Full-Stack, and Applied AI/ML engineering roles.
                    </p>
                    <dl class="dl-grid" style="margin-bottom: 20px;">
                        <div class="dl-row">
                            <dt>Current Role</dt>
                            <dd>Software Engineer I, GlassEntials</dd>
                        </div>
                        <div class="dl-row">
                            <dt>Location</dt>
                            <dd>Bengaluru / Ahmedabad, India</dd>
                        </div>
                    </dl>
                    <a href="{RESUME_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary" style="width: 100%;">
                        {ICONS["file"]} View / Download Resume
                    </a>
                </aside>
            </div>
        </section>
"""

SCHEMA_PROFILE = f"""<script type="application/ld+json">
{{
  "@context": "https://schema.org/",
  "@type": "Person",
  "@id": "{BASE_URL}/#person",
  "name": "Ratandeep Purohit",
  "url": "{BASE_URL}/",
  "image": "{BASE_URL}/photos/pic.jpg",
  "jobTitle": "Software Engineer I",
  "worksFor": {{
    "@type": "Organization",
    "name": "GlassEntials"
  }},
  "description": "Software Engineer focused on backend systems, multi-tenant SaaS applications, and applied AI/ML.",
  "birthDate": "2004-11-12",
  "birthPlace": {{
    "@type": "Place",
    "name": "Bikaner, Rajasthan, India"
  }},
  "alumniOf": [
    {{
      "@type": "CollegeOrUniversity",
      "name": "Silver Oak University"
    }},
    {{
      "@type": "CollegeOrUniversity",
      "name": "Maharaja Ganga Singh University"
    }}
  ],
  "sameAs": [
    "{GITHUB_URL}",
    "{LINKEDIN_URL}"
  ],
  "knowsAbout": [
    "Software Engineering", "Backend Development", "Python", "Django", "Flask", "FastAPI", "Machine Learning", "AI/ML"
  ]
}}
</script>"""

PROFILE_CONTENT = f"""
        <section class="page-header">
            <div class="container">
                <span class="section-eyebrow">Public Profile</span>
                <h1 class="page-title">Ratandeep Purohit</h1>
                <p class="page-lead">Verified public profile and structured summary for recruiters, engineering teams, and search indexing.</p>
            </div>
        </section>

        <section class="section">
            <div class="container grid-2" style="align-items: start;">
                <article class="card">
                    <h2 style="font-size: 1.125rem; font-weight: 600; margin-bottom: 16px;">Identity &amp; Background</h2>
                    <dl class="dl-grid">
                        <div class="dl-row">
                            <dt>Full Name</dt>
                            <dd>Ratandeep Purohit</dd>
                        </div>
                        <div class="dl-row">
                            <dt>Current Role</dt>
                            <dd>Software Engineer I at GlassEntials (March 2026 &ndash; Present)</dd>
                        </div>
                        <div class="dl-row">
                            <dt>Birthdate</dt>
                            <dd>12 November 2004</dd>
                        </div>
                        <div class="dl-row">
                            <dt>Birthplace</dt>
                            <dd>Bikaner, Rajasthan, India</dd>
                        </div>
                        <div class="dl-row">
                            <dt>MCA</dt>
                            <dd>Silver Oak University, Ahmedabad (2025 &ndash; 2027, CGPA: 8.53)</dd>
                        </div>
                        <div class="dl-row">
                            <dt>BCA</dt>
                            <dd>Shree Jain PG College, Bikaner / MGSU (2022 &ndash; 2025, CGPA: 7.72)</dd>
                        </div>
                    </dl>
                </article>

                <article class="card">
                    <h2 style="font-size: 1.125rem; font-weight: 600; margin-bottom: 16px;">Verified Links &amp; Selected Work</h2>
                    <dl class="dl-grid" style="margin-bottom: 20px;">
                        <div class="dl-row">
                            <dt>Production SaaS</dt>
                            <dd>GlassEntials CRM (<code>glassentials.in</code>), Mulzon HRMS (<code>hrms.mulzon.tech</code>)</dd>
                        </div>
                        <div class="dl-row">
                            <dt>Open-Source</dt>
                            <dd>Multi-Agent SalesOps Arena, RELAY AI, Voice Cloning Detection, Seekora</dd>
                        </div>
                        <div class="dl-row">
                            <dt>Recognition</dt>
                            <dd>OpenEnv &times; Scaler AI Hackathon 2026 &mdash; National Finalist (Top 800 / 31,000+ teams)</dd>
                        </div>
                    </dl>
                    <div style="display: flex; flex-wrap: wrap; gap: 10px;">
                        <a href="{GITHUB_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">{ICONS["github"]} GitHub</a>
                        <a href="{LINKEDIN_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">{ICONS["linkedin"]} LinkedIn</a>
                        <a href="{RESUME_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">{ICONS["file"]} Resume</a>
                    </div>
                </article>
            </div>
        </section>
"""

CONTENT_404 = f"""
        <section class="section" style="padding-block: 96px; text-align: center;">
            <div class="container" style="max-width: 560px;">
                <span class="section-eyebrow">404 Error</span>
                <h1 class="page-title">Page Not Found</h1>
                <p style="color: var(--text-secondary); margin-bottom: 28px;">
                    The requested URL could not be found on this site. It may have been moved or removed.
                </p>
                <div style="display: flex; justify-content: center; gap: 12px; flex-wrap: wrap;">
                    <a href="index.html" class="btn btn-primary">Return Home</a>
                    <a href="projects.html" class="btn btn-secondary">View Projects</a>
                </div>
            </div>
        </section>
"""

PAGES = [
    (
        "index.html",
        "home",
        "Ratandeep Purohit | Software Engineer — Backend Systems & AI/ML",
        "Portfolio of Ratandeep Purohit, Software Engineer I at GlassEntials specializing in Python (Django, Flask, FastAPI), multi-tenant SaaS, Linux production deployments, and applied AI/ML.",
        "/",
        "photos/pic.jpg",
        SCHEMA_HOME,
        HOME_CONTENT,
    ),
    (
        "about.html",
        "about",
        "About | Ratandeep Purohit — Software Engineer",
        "Engineering background, production software experience at GlassEntials, academic credentials, and systems design principles of Ratandeep Purohit.",
        "/about.html",
        "photos/pic.jpg",
        "",
        ABOUT_CONTENT,
    ),
    (
        "experience.html",
        "experience",
        "Experience & Education | Ratandeep Purohit",
        "Professional experience of Ratandeep Purohit as Software Engineer I at GlassEntials, production CRM and HRMS platforms shipped, and MCA/BCA education.",
        "/experience.html",
        "photos/CRM.jpeg",
        "",
        EXPERIENCE_CONTENT,
    ),
    (
        "projects.html",
        "projects",
        "Projects & Case Studies | Ratandeep Purohit",
        "Technical case studies by Ratandeep Purohit: Multi-Agent SalesOps Arena, RELAY AI, Voice Cloning Detection, Seekora Search Engine, and BURNOUT-X.",
        "/projects.html",
        "photos/voice-clone.png",
        "",
        PROJECTS_CONTENT,
    ),
    (
        "skills.html",
        "skills",
        "Technical Skills | Ratandeep Purohit",
        "Categorized technical capabilities of Ratandeep Purohit across Python, Django, Flask, FastAPI, React, TypeScript, MySQL, PostgreSQL, Linux, Docker, and AI/ML.",
        "/skills.html",
        "photos/pic.jpg",
        "",
        SKILLS_CONTENT,
    ),
    (
        "achievements.html",
        "achievements",
        "Achievements & Certifications | Ratandeep Purohit",
        "OpenEnv x Scaler AI Hackathon 2026 National Finalist milestone and verified technical certifications of Ratandeep Purohit.",
        "/achievements.html",
        "photos/finalinhackathon.jpeg",
        "",
        ACHIEVEMENTS_CONTENT,
    ),
    (
        "contact.html",
        "contact",
        "Contact | Ratandeep Purohit",
        "Contact Ratandeep Purohit via email, LinkedIn, GitHub, or view his latest Software Engineering resume.",
        "/contact.html",
        "photos/pic.jpg",
        "",
        CONTACT_CONTENT,
    ),
    (
        "about-ratandeep.html",
        "about",
        "Public Profile | Ratandeep Purohit — Software Engineer I",
        "Verified public engineering profile of Ratandeep Purohit: Software Engineer I at GlassEntials, MCA student at Silver Oak University, and open-source AI/ML builder.",
        "/about-ratandeep.html",
        "photos/pic.jpg",
        SCHEMA_PROFILE,
        PROFILE_CONTENT,
    ),
    (
        "404.html",
        "",
        "404 Page Not Found | Ratandeep Purohit",
        "The requested page could not be found.",
        "/404.html",
        "photos/pic.jpg",
        "",
        CONTENT_404,
    ),
]


def main() -> None:
    root = Path(__file__).resolve().parent
    for filename, active_key, title, desc, canonical_path, og_img, schema, body in PAGES:
        html = (
            render_head(title, desc, canonical_path, og_img, schema)
            + "\n"
            + render_header(active_key)
            + body
            + render_footer()
            + "\n"
        )
        (root / filename).write_text(html, encoding="utf-8")
        print(f"Generated {filename}")


if __name__ == "__main__":
    main()
