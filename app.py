# app.py
# Presskit – Círculo de Fogo (Streamlit)
# 2D • 1 personagem • 1 arena • Hero banner controlado • MP4 local
# Execute: streamlit run app.py

import os
import base64
import mimetypes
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
    "tagline": "Arcade de luta 2D — ritmo agressivo, rituais e arenas do Brasil.",
    "descricao_curta": (
        "Lutas rápidas, footsies precisos e o Sistema de Ritual para reviravoltas cinematográficas. "
        "Arenas com identidade brasileira: litoral, floresta, cimento quente e grafite."
    ),
    "contato_geral": "ejoao282@exemplo.com",
    "site_url": "https://seu-dominio.com/presskit",
    # Imagens principais
    "hero_path": "assets/zemar.png",  # (fallback) se não usar banner
    "character_image": "assets/zemar.png",  # retrato/arte do personagem
    "jsonld_upload_date": "2025-10-01",
    # Trailer — MP4 local (com fallback YouTube)
    "trailer_mp4": "assets/trailer.mp4",
    "trailer_youtube": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
    # Screens — arena como 1ª screenshot + placeholders
    "screens": ["assets/arena-maceio.png", "", "", ""],
    # Logos (opcional por enquanto)
    "logos": [
        {"src": "", "label": "Logo (claro) – PNG"},
        {"src": "", "label": "Logo (escuro) – PNG"},
        {"src": "", "label": "Logo – SVG (vetor)"},
    ],
    # Fatos rápidos (2D • 1 personagem • 1 arena)
    "facts": [
        ("Título", "Círculo de Fogo"),
        ("Gênero", "Luta 2D, arcade, local VS"),
        ("Engine", "Unity 6"),
        ("Plataformas alvo", "Windows, Linux (PC)"),
        ("Estado", "Em desenvolvimento (Alpha)"),
        ("Elenco atual", "1 lutador"),
        ("Arenas atuais", "1 arena"),
        ("Idiomas", "PT-BR (inicial)"),
        ("Equipe", "João Mota (+ colabs)"),
        ("Local", "Maceió – AL, Brasil"),
    ],
    # Destaques alinhados ao estado atual
    "features": [
        (
            "Sistema de Ritual (MVP)",
            "Barra que habilita ações especiais no timing certo; ajustando balanço.",
        ),
        (
            "Arena inicial",
            "Primeira arena jogável com identidade brasileira e hazards leves.",
        ),
        (
            "Foco em footsies",
            "Entrada simples, espaço para precisão e punições limpas.",
        ),
    ],
    # Downloads (aparecem botões se o arquivo existir)
    "downloads": [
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
            "assets/trailer.mp4",
            "~60–120 MB",
        ),
    ],
    # --- HERO (novo banner) ---
    "hero_mode": "banner",  # "banner" (recomendado) ou "image"
    "hero_bg_path": "assets/arena-maceio.png",  # fundo do banner (sugiro a arena)
    "hero_fg_path": "assets/zemar.png",  # retrato/arte do personagem
    "hero_max_w": 980,  # largura máxima do hero
    "hero_max_h": 420,  # altura máxima do hero
    "hero_object_position": "50% 40%",  # foco do fundo (CSS object-position)
}

# ---------- PALETA ----------
PALETTE = {
    "bg0": "#0b0c10",
    "bg1": "#121318",
    "steel": "#2f333b",
    "edge": "#3b4049",
    "text": "#e6e6e6",
    "muted": "#a1a1aa",
    "accent_blue": "#2962FF",
    "accent_green": "#00C853",
    "accent_yellow": "#FFEA00",
}

# ---------------- ESTILO ----------------
st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Anton&family=Oswald:wght@500;700&display=swap');

    html, body, .stApp {{
        background:
          radial-gradient(1200px 700px at 20% -10%, rgba(41,98,255,0.25), transparent 60%),
          radial-gradient(800px 500px at 120% 10%, rgba(0,200,83,0.18), transparent 60%),
          linear-gradient(180deg, {PALETTE["bg0"]} 0%, {PALETTE["bg1"]} 100%);
        color: {PALETTE["text"]};
    }}

    h1, .big-title {{ font-family: 'Anton', system-ui, sans-serif; letter-spacing: .5px; }}
    h2, h3, .arcade {{ font-family: 'Oswald', system-ui, sans-serif; }}

    .grid {{ display: grid; gap: 16px; }}
    @media(min-width: 640px){{ .grid-2 {{ grid-template-columns: repeat(2,1fr); }} }}
    @media(min-width: 1024px){{ .grid-3 {{ grid-template-columns: repeat(3,1fr); }} }}

    .card {{
        border: 1px solid {PALETTE["steel"]};
        background: linear-gradient(180deg, rgba(255,255,255,0.02), rgba(0,0,0,0.08));
        border-radius: 16px; padding: 16px;
        box-shadow: 0 0 0 1px rgba(255,255,255,0.02) inset, 0 10px 30px rgba(0,0,0,0.35);
        transition: transform .12s ease, box-shadow .12s ease, border-color .12s;
    }}
    .card:hover {{
        transform: translateY(-1px);
        border-color: {PALETTE["edge"]};
        box-shadow: 0 12px 36px rgba(0,0,0,0.45), 0 0 12px rgba(41,98,255,0.25);
    }}

    .cta {{
        display:inline-flex; align-items:center; gap:.5rem;
        padding: 10px 16px; border-radius: 14px;
        font-weight: 700; text-transform: uppercase; letter-spacing:.4px;
        background: linear-gradient(90deg, {PALETTE["accent_blue"]}, {PALETTE["accent_green"]});
        color: #0b0c10; border: none; cursor: pointer;
        box-shadow: 0 8px 22px rgba(41,98,255,.25), 0 0 0 1px rgba(255,255,255,.06) inset;
    }}

    .separator {{
        height: 2px; width: 100%;
        background: linear-gradient(90deg, transparent, {PALETTE["accent_blue"]}, {PALETTE["accent_green"]}, {PALETTE["accent_yellow"]}, transparent);
        margin: 6px 0 16px 0; opacity:.6;
    }}

    /* Placeholders */
    .ph-outer {{ position: relative; width: 100%; border: 2px dashed {PALETTE["edge"]}; border-radius: 16px; overflow: hidden; }}
    .ph-16x9 {{ padding-top: 56.25%; }}
    .ph-inner {{ position: absolute; inset: 0; display: grid; place-items: center; color: {PALETTE["muted"]}; text-align: center; padding: 12px; }}
    .ph-caption {{ font-size: 12px; opacity: 0.85; margin-top: 6px; }}

    /* Hero banner */
    .hero-banner {{
      position: relative; width: 100%;
      max-width: {PRESSKIT["hero_max_w"]}px; margin: 0 auto;
      border-radius: 18px; overflow: hidden;
      border: 1px solid {PALETTE["steel"]};
      box-shadow: 0 10px 30px rgba(0,0,0,.35);
    }}
    .hero-bg {{
      position: relative; width: 100%;
      height: min({PRESSKIT["hero_max_h"]}px, 56.25vw);
      background-size: cover;
      background-position: {PRESSKIT["hero_object_position"]};
      filter: saturate(1.05) contrast(1.02);
    }}
    .hero-overlay {{
      position: absolute; inset: 0;
      background: linear-gradient(90deg, rgba(0,0,0,.55) 0%, rgba(0,0,0,.35) 45%, rgba(0,0,0,.15) 75%, transparent 100%);
    }}
    .hero-content {{
      position: absolute; inset: 0;
      display: grid; grid-template-columns: 1.2fr .8fr; gap: 16px;
      padding: 24px;
    }}
    .hero-left {{ display:flex; flex-direction:column; justify-content:center; gap: 10px; }}
    .hero-right {{ display:flex; align-items:flex-end; justify-content:flex-end; }}
    .hero-portrait {{
      width: clamp(220px, 28vw, 340px);
      aspect-ratio: 3/4;
      border: 1px solid {PALETTE["steel"]}; border-radius: 14px; overflow: hidden;
      box-shadow: 0 12px 28px rgba(0,0,0,.45);
      background: rgba(0,0,0,.2);
    }}
    .hero-portrait img {{ width:100%; height:100%; object-fit: cover; display:block; }}
    .hero-title {{ font-family: 'Anton', system-ui, sans-serif; font-size: clamp(38px, 6vw, 60px); line-height:1.02; letter-spacing:.5px; }}
    .hero-actions {{ display:flex; gap: 10px; flex-wrap: wrap; margin-top: 8px; }}
    @media (max-width: 820px) {{
      .hero-content {{ grid-template-columns: 1fr; }}
      .hero-right {{ justify-content:flex-start; }}
    }}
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


def _data_uri(path: str, fallback_mime="image/png") -> str | None:
    if not (path and Path(path).exists()):
        return None
    mime, _ = mimetypes.guess_type(path)
    mime = mime or fallback_mime
    b64 = base64.b64encode(Path(path).read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def show_placeholder(label: str):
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


def show_hero():
    """Renderiza o hero como banner (fundo cover + retrato) ou como imagem simples (fallback)."""
    mode = PRESSKIT.get("hero_mode", "banner")
    bg_uri = _data_uri(PRESSKIT.get("hero_bg_path", "")) or _data_uri(
        PRESSKIT.get("hero_path", "")
    )
    fg_uri = _data_uri(PRESSKIT.get("hero_fg_path", ""))

    if mode == "banner" and bg_uri:
        st.markdown(
            f"""
            <div class="hero-banner">
              <div class="hero-bg" style="background-image:url('{bg_uri}');"></div>
              <div class="hero-overlay"></div>
              <div class="hero-content">
                <div class="hero-left">
                  <div class="hero-title">{PRESSKIT['titulo']}</div>
                  <div><span class="chip">Arcade Fighting</span> <span class="chip">Brasil</span> <span class="chip">2D</span></div>
                  <div style="opacity:.9;margin-top:4px;">{PRESSKIT['tagline']}</div>
                  <div style="opacity:.8;">{PRESSKIT['descricao_curta']}</div>
                  <div class="hero-actions">
                    <a class="cta" href="{PRESSKIT['site_url']}" target="_blank">Presskit Online</a>
                  </div>
                </div>
                <div class="hero-right">
                  {(f'<div class="hero-portrait"><img src="{fg_uri}" alt="Personagem"></div>' if fg_uri else '')}
                </div>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        # fallback: cartão simples (tamanho controlado)
        img_uri = bg_uri or _data_uri(PRESSKIT.get("hero_path", ""))
        if img_uri:
            st.markdown(
                f"""
                <div class="hero-banner">
                  <div class="hero-bg" style="background-image:url('{img_uri}');"></div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            show_placeholder("Imagem hero — 1920×1080")


def play_trailer():
    """Toca MP4 local se existir; senão, usa YouTube como fallback."""
    mp4 = PRESSKIT.get("trailer_mp4", "")
    yt = PRESSKIT.get("trailer_youtube", "")
    if mp4 and Path(mp4).exists():
        data = file_bytes(mp4)
        st.video(data)  # toca arquivo local
    elif yt:
        st.video(yt)  # fallback
    else:
        st.warning(
            "Nenhum trailer configurado ainda (defina 'trailer_mp4' ou 'trailer_youtube')."
        )


# ---------------- HERO ----------------
show_hero()
st.session_state.setdefault("show_trailer", False)
c1, c2, c3 = st.columns([1, 1, 6])
with c1:
    if st.button("🎬 Ver trailer"):
        st.session_state["show_trailer"] = True

if st.session_state.get("show_trailer"):
    with st.expander("Trailer (fechar)", expanded=True):
        play_trailer()

st.markdown('<div class="separator"></div>', unsafe_allow_html=True)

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
        "Círculo de Fogo é um arcade de luta **2D** com ênfase em *footsies*, "
        "punishes cirúrgicos e o **Sistema de Ritual** — uma barra que habilita counters, ímpeto "
        "e estados especiais. A primeira versão jogável traz **1 lutador** e **1 arena** "
        "inspirada no Brasil, com hazards leves e ritmo agressivo."
    )
    st.markdown(
        "- **Elenco atual:** 1 lutador (movelist básico e Ritual).\n"
        "- **Cenário:** 1 arena jogável (hazards leves).\n"
        "- **Modos:** Local VS e Treino (em construção). Arcade em estudo.\n"
        "- **Próximos passos:** adicionar 1–2 lutadores, refinar hitstop/hitstun e polir a arena."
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

    # Personagem
    st.write("Personagem")
    char_path = PRESSKIT.get("character_image", "")
    if char_path and Path(char_path).exists():
        st.image(char_path, width=360)  # retrato controlado
    else:
        st.info("Adicione a imagem do personagem em assets/zemar.png")

    st.divider()

    # Trailer
    st.write("Trailer do jogo")
    play_trailer()

    st.divider()

    # Screenshots (arena)
    st.write("Screenshots")
    gcols = st.columns(2)
    for i, path in enumerate(PRESSKIT["screens"]):
        with gcols[i % 2]:
            if path and Path(path).exists():
                st.image(path, use_container_width=True)
            else:
                st.markdown(
                    f"""
                    <div class="ph-outer ph-16x9">
                      <div class="ph-inner">
                        <div>
                          <div>Screenshot {i+1} — 1920×1080</div>
                          <div class="ph-caption">.jpg ou .png • 16:9 • ~200–300 KB (web)</div>
                        </div>
                      </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

with tabs[4]:
    st.subheader("Downloads (press)")
    st.write(
        "Material para jornalistas, criadores e parceiros. Uso editorial permitido com crédito."
    )
    for title, desc, path, size in PRESSKIT["downloads"]:
        b = file_bytes(path)
        col_a, col_b = st.columns([0.75, 0.25])
        with col_a:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.write(f"**{title}**")
            st.caption(desc)
            st.markdown("</div>", unsafe_allow_html=True)
        with col_b:
            if b is None:
                st.markdown('<div class="card">', unsafe_allow_html=True)
                st.warning("Arquivo não encontrado (adicione depois)")
                st.markdown("</div>", unsafe_allow_html=True)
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
    team = [
        {
            "name": "João Mota",
            "role": "Game Designer / Programação",
            "avatar": "",  # ex: assets/presskit/team/joao.jpg
            "links": [
                ("GitHub", "https://github.com/"),
                ("LinkedIn", "https://www.linkedin.com/"),
            ],
        },
    ]
    for i, m in enumerate(team):
        with cols[i % 3]:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            if m.get("avatar") and Path(m["avatar"]).exists():
                st.image(m["avatar"], width=96)
            else:
                st.markdown(
                    "<div style='width:96px;height:96px;border:2px dashed #3b4049;border-radius:999px;display:grid;place-items:center;color:#a1a1aa;font-size:12px;'>avatar</div>",
                    unsafe_allow_html=True,
                )
            st.write(f"**{m['name']}**")
            st.caption(m["role"])
            for label, href in m["links"]:
                st.page_link(href, label=label, icon="↗")
            st.markdown("</div>", unsafe_allow_html=True)

with tabs[6]:
    st.subheader("Contato")
    st.write(f"E-mail: **{PRESSKIT['contato_geral']}**")
    st.info("Use este presskit livremente com crédito. © 2025 Círculo de Fogo")
