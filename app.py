# app.py
# Presskit – Círculo de Fogo (Streamlit) | Versão sem fotos (placeholders)
# Execute: streamlit run app.py

import os
from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="Círculo de Fogo — Presskit",
    page_icon="🔥",
    layout="wide",
)

# ---------------- CONFIG EDITÁVEL ----------------
PRESSKIT = {
    "titulo": "Círculo de Fogo",
    "tagline": "Luta 2.5D com sistema de Ritual, arenas brasileiras e combate arcade.",
    "descricao_curta": (
        "Jogo de luta 2.5D inspirado na cultura amazônica e no litoral de Alagoas. "
        "Combates rápidos, rituais especiais e arenas que contam histórias brasileiras."
    ),
    "contato_geral": "contato@exemplo.com",
    "contato_press": "press@exemplo.com",
    "site_url": "https://seu-dominio.com/presskit",
    # Deixe vazio ("") enquanto não tiver assets reais; placeholders serão mostrados:
    "hero_path": "",  # ex futuro: assets/presskit/hero.jpg
    "trailer_youtube": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
    "jsonld_upload_date": "2025-10-01",
    # Deixe a lista, mas com caminhos vazios. Cada item vazio vira um placeholder 16:9.
    "screens": ["", "", "", ""],
    # Se quiser, pode manter logos vazios também (placeholders não são críticos aqui):
    "logos": [
        {"src": "", "label": "Logo (claro) – PNG"},
        {"src": "", "label": "Logo (escuro) – PNG"},
        {"src": "", "label": "Logo – SVG (vetor)"},
    ],
    "facts": [
        ("Título", "Círculo de Fogo"),
        ("Gênero", "Luta 2.5D, arcade, local VS"),
        ("Engine", "Unity 6"),
        ("Plataformas alvo", "Windows, Linux (PC); futuro: Console"),
        ("Estado", "Em desenvolvimento (Alpha)"),
        ("Idiomas", "PT-BR (inicial), EN (planejado)"),
        ("Equipe", "João Mota (+ colabs)"),
        ("Local", "Maceió – AL, Brasil"),
    ],
    "features": [
        (
            "Ritual System",
            "Barra única por personagem que habilita golpes, counters e estados especiais.",
        ),
        (
            "Arenas vivas",
            "Ambientes inspirados no Brasil, com narrativas visuais e hazards leves.",
        ),
        (
            "Acessível + técnico",
            "Entrada simplificada; mecânicas avançadas para quem quiser dominar.",
        ),
    ],
    "downloads": [
        # Pode deixar já apontando para o local futuro; se o arquivo não existir, aparece aviso.
        (
            "Logos + Ícones",
            "PNG, SVG, variações claro/escuro",
            "assets/presskit/packages/logos.zip",
            "~2 MB",
        ),
        (
            "Screenshots 4K",
            "JPG sem marca d’água (licença press)",
            "assets/presskit/packages/screens_4k.zip",
            "~30 MB",
        ),
        (
            "Arte key visual",
            "Capa, banners para loja e social",
            "assets/presskit/packages/keyart.zip",
            "~8 MB",
        ),
        (
            "Ficha técnica (PDF)",
            "Resumo do jogo e equipe",
            "assets/presskit/packages/ficha_tecnica.pdf",
            "A4",
        ),
        (
            "Trailer (MP4 1080p)",
            "Uso editorial permitido",
            "assets/presskit/packages/trailer_1080p.mp4",
            "~60 MB",
        ),
    ],
    "team": [
        {
            "name": "João Mota",
            "role": "Game Designer / Programação",
            "avatar": "",  # ex futuro: assets/presskit/team/joao.jpg
            "links": [
                ("GitHub", "https://github.com/"),
                ("LinkedIn", "https://www.linkedin.com/"),
            ],
        },
    ],
}

# ---------------- ESTILO BÁSICO ----------------
st.markdown(
    """
    <style>
    .card {
        border: 1px solid #2a2a2a;
        background: rgba(15,15,15,0.35);
        border-radius: 16px;
        padding: 16px;
    }
    .grid { display: grid; gap: 16px; }
    @media(min-width: 640px){ .grid-2 { grid-template-columns: repeat(2,minmax(0,1fr)); } }
    @media(min-width: 1024px){ .grid-3 { grid-template-columns: repeat(3,minmax(0,1fr)); } }

    /* Placeholder responsivo 16:9 (usa padding-top) */
    .ph-outer {
        position: relative;
        width: 100%;
        border: 2px dashed #3a3a3a;
        border-radius: 16px;
        background: rgba(20,20,20,0.3);
        overflow: hidden;
    }
    .ph-16x9 { padding-top: 56.25%; } /* 9/16 = 0.5625 */
    .ph-inner {
        position: absolute; inset: 0;
        display: grid; place-items: center;
        color: #a1a1aa; text-align: center; padding: 12px;
    }
    .ph-caption { font-size: 12px; opacity: 0.85; margin-top: 6px; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------- JSON-LD (SEO) ----------------
json_ld = f"""
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "VideoGame",
  "name": "{PRESSKIT['titulo']}",
  "url": "{PRESSKIT['site_url']}",
  "description": "{PRESSKIT['descricao_curta']}",
  "genre": ["Fighting", "Arcade"],
  "gamePlatform": ["Windows", "Linux"],
  "operatingSystem": "Windows, Linux",
  "image": ["{PRESSKIT['site_url']}/hero.jpg"],
  "author": {{"@type": "Person","name": "João Mota"}},
  "trailer": {{
    "@type": "VideoObject",
    "name": "Trailer – {PRESSKIT['titulo']}",
    "thumbnailUrl": "{PRESSKIT['site_url']}/hero.jpg",
    "uploadDate": "{PRESSKIT['jsonld_upload_date']}",
    "description": "Trailer oficial (alpha)"
  }}
}}
</script>
"""
st.components.v1.html(json_ld, height=0)


# ---------------- HELPERS ----------------
def file_bytes(path: str) -> bytes | None:
    p = Path(path)
    return p.read_bytes() if (p.exists() and p.is_file()) else None


def show_image_or_placeholder(
    path: str, label: str = "Coloque sua imagem aqui — 1920×1080"
):
    """Se path existir, mostra a imagem. Senão, mostra um placeholder 16:9."""
    if path and Path(path).exists():
        st.image(path, use_container_width=True)
    else:
        st.markdown(
            f"""
            <div class="ph-outer ph-16x9">
              <div class="ph-inner">
                <div>
                  <div>{label}</div>
                  <div class="ph-caption">.jpg ou .png • 16:9 • ~200–300 KB (web)</div>
                </div>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


# ---------------- HERO ----------------
col1, col2 = st.columns([1.1, 1])
with col1:
    st.title(PRESSKIT["titulo"])
    st.write(PRESSKIT["tagline"])
    st.write(PRESSKIT["descricao_curta"])
    c1, c2 = st.columns([0.45, 0.55])
    with c1:
        st.page_link(PRESSKIT["site_url"], label="Abrir presskit online", icon="🌐")
    with c2:
        st.session_state.setdefault("show_trailer", False)
        if st.button("🎬 Ver trailer"):
            st.session_state["show_trailer"] = True
with col2:
    # Hero: placeholder até existir imagem real
    show_image_or_placeholder(PRESSKIT["hero_path"], "Imagem hero — 1920×1080")

if st.session_state.get("show_trailer"):
    with st.expander("Trailer (fechar)"):
        st.video(PRESSKIT["trailer_youtube"])

st.markdown("---")

# ---------------- TABS ----------------
tabs = st.tabs(
    ["Fatos rápidos", "Sobre", "Destaques", "Mídia", "Downloads", "Equipe", "Contato"]
)

with tabs[0]:
    st.subheader("Fatos rápidos")
    st.markdown('<div class="grid grid-2 grid-3">', unsafe_allow_html=True)
    for label, value in PRESSKIT["facts"]:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.caption(label)
        st.write(f"**{value}**")
        st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

with tabs[1]:
    st.subheader("Sobre o jogo")
    st.write(
        "Círculo de Fogo é um jogo de luta 2.5D com ênfase em *footsies*, "
        "juggles curtos e um medidor de Ritual que destrava habilidades únicas por personagem. "
        "Cada arena é inspirada em locais reais (Amazonas, Maceió) e possui hazards leves e transições temáticas."
    )
    st.markdown(
        "- Gameplay acessível (4 botões) com profundidade competitiva.\n"
        "- Elenco inicial de 6 lutadores; roadmap para 10.\n"
        "- Local VS, Arcade e Treino; Online (rollback) em estudo.\n"
        "- Trilha percussiva com elementos regionais."
    )

with tabs[2]:
    st.subheader("Destaques")
    st.markdown('<div class="grid grid-2 grid-3">', unsafe_allow_html=True)
    for t, d in PRESSKIT["features"]:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.write(f"**{t}**")
        st.write(d)
        st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

with tabs[3]:
    st.subheader("Mídia")
    st.write(
        "Galeria de screenshots (substitua os placeholders por imagens reais quando estiverem prontas)."
    )
    gcols = st.columns(2)
    for i, path in enumerate(PRESSKIT["screens"]):
        with gcols[i % 2]:
            show_image_or_placeholder(path, f"Screenshot {i+1} — 1920×1080")

with tabs[4]:
    st.subheader("Downloads (press)")
    st.write(
        "Material para jornalistas, criadores e parceiros. Uso editorial permitido com crédito."
    )
    for title, desc, path, size in PRESSKIT["downloads"]:
        b = file_bytes(path)
        col_a, col_b = st.columns([0.75, 0.25])
        with col_a:
            st.write(f"**{title}**")
            st.caption(desc)
        with col_b:
            if b is None:
                st.warning("Arquivo não encontrado (adicione depois)")
            else:
                mime = "application/octet-stream"
                if path.endswith(".zip"):
                    mime = "application/zip"
                if path.endswith(".pdf"):
                    mime = "application/pdf"
                if path.endswith(".mp4"):
                    mime = "video/mp4"
                st.download_button(
                    label=f"Baixar ({size})",
                    data=b,
                    file_name=os.path.basename(path),
                    mime=mime,
                    use_container_width=True,
                )

with tabs[5]:
    st.subheader("Equipe")
    cols = st.columns(3)
    for i, m in enumerate(PRESSKIT["team"]):
        with cols[i % 3]:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            # avatar opcional; se vazio → placeholder circular simples
            if m.get("avatar") and Path(m["avatar"]).exists():
                st.image(m["avatar"], width=96)
            else:
                st.markdown(
                    """
                    <div style="width:96px;height:96px;border:2px dashed #3a3a3a;border-radius:999px;
                                display:grid;place-items:center;color:#a1a1aa;font-size:12px;">
                      avatar
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            st.write(f"**{m['name']}**")
            st.caption(m["role"])
            for label, href in m["links"]:
                st.page_link(href, label=label, icon="↗")
            st.markdown("</div>", unsafe_allow_html=True)

with tabs[6]:
    st.subheader("Contato")
    st.write(
        f"Para **imprensa**: **{PRESSKIT['contato_press']}**  \n"
        f"Dúvidas gerais: **{PRESSKIT['contato_geral']}**"
    )
    st.info("Use este presskit livremente com crédito. © 2025 Círculo de Fogo")
