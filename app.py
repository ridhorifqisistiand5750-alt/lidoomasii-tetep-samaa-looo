import base64
import html
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Theater of Memories",
    page_icon="🎞️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');
.stApp { background: radial-gradient(ellipse at top, #321017 0%, #10090c 58%, #070609 100%); color: #f8e9d6; }
h1, h2, h3, p, label { color: #f8e9d6; }
[data-testid="stSidebar"] { background: #1b0b10; }
.hero-title { text-align:center; font-family:'Playfair Display',serif; color:#f6d9a8; letter-spacing:3px; }
.hero-sub { text-align:center; color:#d8bda5; font-family:'Cormorant Garamond',serif; font-size:21px; }
.stButton>button { background:#8e1c2c; color:#fff4e8; border:1px solid #d6a56c; border-radius:24px; padding: .55rem 1.3rem; }
.stButton>button:hover { background:#b02a3d; border-color:#f4d29e; color:white; }
div[data-testid="stFileUploader"] { color:#f8e9d6; }
</style>
""", unsafe_allow_html=True)

st.markdown("<h1 class='hero-title'>THEATER OF MEMORIES</h1>", unsafe_allow_html=True)
st.markdown("<p class='hero-sub'>A little cinema filled with moments worth keeping</p>", unsafe_allow_html=True)

with st.sidebar:
    st.header("🎞️ Pengaturan Kenangan")
    st.write("Masukkan tepat 10 foto untuk mengisi rol film.")
    photos = st.file_uploader(
        "Upload 10 foto",
        type=["jpg", "jpeg", "png", "webp"],
        accept_multiple_files=True,
        help="Pilih maksimal 10 foto. Urutan foto mengikuti urutan file yang dipilih."
    )
    if photos and len(photos) > 10:
        st.error("Maksimal 10 foto. Silakan pilih kembali.")
        photos = photos[:10]

    st.divider()
    st.subheader("💌 Kata-kata untuk setiap foto")
    captions = []
    for i in range(10):
        captions.append(st.text_input(
            f"Pesan foto {i+1}",
            value=[
                "A moment I never want to forget.",
                "Some memories feel like home.",
                "The little things become the biggest stories.",
                "A beautiful chapter in our story.",
                "Time passes, but this stays.",
                "A day worth remembering.",
                "Happiness lives in simple moments.",
                "One picture, a thousand feelings.",
                "May this memory always feel warm.",
                "And the story goes on..."
            ][i],
            key=f"caption_{i}"
        ))

    st.divider()
    music = st.file_uploader(
        "Upload musik instrumental",
        type=["mp3", "wav", "ogg", "m4a"],
        help="Gunakan musik yang kamu miliki atau boleh digunakan."
    )
    autoplay = st.checkbox("Putar musik otomatis saat tombol mulai ditekan", value=False)
    speed = st.slider("Kecepatan rol film", min_value=15, max_value=70, value=32, step=1)
    st.caption("Catatan: browser biasanya memerlukan interaksi pengguna sebelum audio dapat diputar.")

if not photos:
    st.info("Mulai dengan mengunggah foto-fotomu melalui panel di sebelah kiri. Untuk hasil terbaik, unggah 10 foto.")
elif len(photos) < 10:
    st.warning(f"Kamu baru mengunggah {len(photos)} foto. Tambahkan {10-len(photos)} foto lagi untuk melengkapi rol film.")
else:
    st.success("10 foto siap diputar. Tekan tombol MULAI PERTUNJUKAN di bawah.")

if photos:
    photo_items = []
    for i, file in enumerate(photos[:10]):
        raw = file.getvalue()
        mime = file.type or "image/jpeg"
        encoded = base64.b64encode(raw).decode("ascii")
        caption = html.escape(captions[i] if i < len(captions) else "")
        photo_items.append(
            f'<div class="frame"><img src="data:{mime};base64,{encoded}" alt="Kenangan {i+1}">'
            f'<div class="caption">{caption}</div><span class="frame-number">{i+1:02d}</span></div>'
        )

    # Duplicate the strip so the animation loops without a visible jump.
    strip = "".join(photo_items)
    audio_html = ""
    if music:
        audio_mime = music.type or "audio/mpeg"
        audio_b64 = base64.b64encode(music.getvalue()).decode("ascii")
        audio_html = f'<audio id="memoryAudio" loop preload="auto"><source src="data:{audio_mime};base64,{audio_b64}"></audio>'

    duration = max(15, int(speed))
    page = f"""
    <!DOCTYPE html><html><head><meta charset="utf-8">
    <style>
      * {{ box-sizing:border-box; }}
      body {{ margin:0; background:transparent; color:#fff2df; font-family:Georgia,serif; }}
      .theater {{ position:relative; padding:25px 18px 28px; overflow:hidden; background:
        radial-gradient(ellipse at 50% 30%, rgba(255,190,110,.16), transparent 55%),
        linear-gradient(180deg,#17090d,#090609 80%); border:1px solid rgba(214,165,108,.35);
        border-radius:18px; box-shadow:0 18px 50px rgba(0,0,0,.55); }}
      .curtain-top {{ height:43px; margin:-25px -18px 18px; position:relative; overflow:hidden;
        background:repeating-linear-gradient(90deg,#5d0715 0 22px,#8c1426 22px 42px,#4b0612 42px 60px);
        border-bottom:4px solid #c18a4e; box-shadow:0 8px 18px #0008; border-radius:18px 18px 0 0; }}
      .curtain-top:after {{ content:""; position:absolute; inset:0; background:linear-gradient(90deg,#24040b66,transparent 20%,#e14a4a22 50%,transparent 80%,#24040b66); }}
      .stage {{ position:relative; padding:13px; background:#050407; border:7px solid #6f492d;
        border-radius:9px; box-shadow:0 0 0 2px #d1a36b, 0 0 35px rgba(255,190,120,.23); }}
      .screen {{ position:relative; overflow:hidden; min-height:290px; display:flex; align-items:center;
        background:radial-gradient(ellipse at center,#25202a,#09080c 75%); border:1px solid #b58a58; }}
      .film-track {{ display:flex; align-items:center; width:max-content; animation:travel {duration}s linear infinite; }}
      .film-track.paused {{ animation-play-state:paused; }}
      .frame {{ width:clamp(210px,28vw,330px); height:230px; flex:0 0 auto; position:relative;
        margin:0 12px; padding:10px 10px 34px; background:#111; border:2px solid #39343a;
        box-shadow:0 5px 18px #000b; }}
      .frame:before,.frame:after {{ content:""; position:absolute; left:0; right:0; height:7px;
        background:repeating-linear-gradient(90deg,#d8d0c4 0 12px,transparent 12px 22px); opacity:.8; }}
      .frame:before {{ top:2px; }} .frame:after {{ bottom:2px; }}
      .frame img {{ width:100%; height:166px; object-fit:cover; display:block; background:#292329; }}
      .caption {{ height:28px; padding-top:7px; color:#f3d7ae; text-align:center; font-size:14px;
        white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }}
      .frame-number {{ position:absolute; right:12px; bottom:9px; color:#9f9a95; font:10px monospace; }}
      @keyframes travel {{ from {{ transform:translateX(0); }} to {{ transform:translateX(-50%); }} }}
      .curtain-left,.curtain-right {{ position:absolute; top:75px; bottom:35px; width:8%; z-index:3; pointer-events:none;
        background:repeating-linear-gradient(90deg,#4c0712 0 12px,#8b1425 12px 25px,#5b0917 25px 38px);
        box-shadow:inset -12px 0 18px #19030888, 8px 0 15px #0008; }}
      .curtain-left {{ left:0; border-radius:0 55% 55% 0; }}
      .curtain-right {{ right:0; transform:scaleX(-1); border-radius:0 55% 55% 0; }}
      .stage-label {{ text-align:center; color:#d7b58c; letter-spacing:4px; font-size:11px; margin:15px 0 0; }}
      .controls {{ display:flex; justify-content:center; gap:12px; flex-wrap:wrap; margin-top:18px; }}
      button {{ border:1px solid #d6ad79; background:linear-gradient(#9d2434,#5c0b18); color:#fff2df;
        padding:10px 23px; border-radius:30px; font-weight:bold; letter-spacing:1px; cursor:pointer; }}
      button:hover {{ filter:brightness(1.2); }}
      .hint {{ text-align:center; color:#bba58f; font:12px Arial,sans-serif; margin-top:12px; }}
      @media(max-width:600px) {{ .screen {{ min-height:245px; }} .frame {{ width:230px; height:205px; }}
        .frame img {{ height:140px; }} .curtain-left,.curtain-right {{ width:5%; }} }}
    </style></head><body>
      <div class="theater">
        <div class="curtain-top"></div>
        <div class="stage">
          <div class="screen">
            <div class="curtain-left"></div><div class="curtain-right"></div>
            <div class="film-track" id="filmTrack">{strip}{strip}</div>
          </div>
        </div>
        <div class="stage-label">★ &nbsp; THE PRIVATE SCREENING &nbsp; ★</div>
        <div class="controls">
          <button onclick="startShow()">▶ MULAI PERTUNJUKAN</button>
          <button onclick="togglePause()">Ⅱ JEDA / LANJUT</button>
          <button onclick="toggleMusic()">♫ MUSIK ON / OFF</button>
        </div>
        <div class="hint">Biarkan setiap bingkai membawa kembali sebuah cerita.</div>
        {audio_html}
      </div>
      <script>
        const track = document.getElementById('filmTrack');
        const audio = document.getElementById('memoryAudio');
        let paused = false;
        async function startShow() {{
          track.classList.remove('paused'); paused = false;
          if (audio) {{ try {{ await audio.play(); }} catch(e) {{ }} }}
        }}
        function togglePause() {{
          paused = !paused;
          track.classList.toggle('paused', paused);
          if (audio) {{ if(paused) audio.pause(); else audio.play().catch(()=>{{}}); }}
        }}
        function toggleMusic() {{
          if (!audio) {{ alert('Upload file musik terlebih dahulu melalui panel kiri.'); return; }}
          if (audio.paused) audio.play().catch(()=>{{}}); else audio.pause();
        }}
      </script>
    </body></html>
    """
    components.html(page, height=590, scrolling=False)
else:
    st.markdown("""
    <div style="text-align:center;padding:25px;color:#c9a77f;font-family:Georgia,serif">
      <div style="font-size:48px">🎞️</div>
      <div style="font-size:20px;letter-spacing:2px">YOUR MEMORIES ARE WAITING</div>
      <p style="color:#bba58f">Unggah foto untuk menyalakan layar teater.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<p style='text-align:center;color:#927b69;font-size:12px;margin-top:28px'>Made of moments · Theater of Memories</p>", unsafe_allow_html=True)
