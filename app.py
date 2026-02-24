import streamlit as st
import os
from pathlib import Path

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------
st.set_page_config(
    page_title="Happy Birthday Spoorthi 🎉",
    page_icon="🎂",
    layout="centered"
)

# ---------------------------------------------------
# LOAD CSS
# ---------------------------------------------------
def load_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');

    /* BACKGROUND */
    .stApp {
        background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
        color: white;
    }

    html, body, [class*="css"] { font-family: 'Poppins', sans-serif; }

    .block-container {
        padding-top: 3rem;  /* top padding fixed */
        padding-bottom: 0.5rem;
        max-width: 600px;
    }

    /* HERO */
    .hero {
        background: linear-gradient(135deg, #8E2DE2, #FF6FD8);
        padding: 35px 15px;
        border-radius: 18px;
        text-align: center;
        margin-bottom: 10px;
        box-shadow: 0px 10px 30px rgba(0,0,0,0.4);
    }
    .hero h1 { font-size: 28px; margin: 0; }
    .hero h3 { font-size: 13px; margin-top: 6px; }

    /* CARDS */
    .card {
        background: rgba(255,255,255,0.08);
        padding: 20px;
        border-radius: 16px;
        margin-top: 15px;
        box-shadow: 0 6px 25px rgba(0,0,0,0.35);
        font-size: 14px;
        line-height: 1.6;
    }

    /* AI SURPRISE */
    .ai-glow {
        background: linear-gradient(135deg, #00F5A0, #00D9F5);
        padding: 22px;
        border-radius: 16px;
        color: #001f29;
        font-weight: 600;
        font-size: 14px;
        box-shadow: 0 0 35px rgba(0, 217, 245, 0.7);
    }

    /* HEADINGS */
    h3 { margin-top: 15px; margin-bottom: 8px; font-weight: 600; }

    /* FOOTER */
    .footer {
        text-align: center;
        padding: 15px;
        color: #94a3b8;
        font-size: 12px;
        margin-top: 25px;
    }

    /* BUTTONS & CHECKBOX */
    .stButton>button {
        color: #0f172a !important;
        background-color: #facc15 !important;
        border-radius: 8px;
        border: none;
        padding: 6px 12px;
        font-weight: 600;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #fde047 !important;
        color: #0f172a !important;
    }
    .stCheckbox label { color: #fbbf24 !important; font-weight: 500; }
    .stImage + div button {
        color: #0f172a !important;
        background-color: #fcd34d !important;
        font-weight: 600;
        border-radius: 6px;
    }
    </style>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# MUSIC AUTOPLAY
# ---------------------------------------------------
def play_music():
    music_file = Path("assets/music.mp3")
    if music_file.exists():
        st.audio(str(music_file), format="audio/mp3", start_time=0)

# ---------------------------------------------------
# HERO
# ---------------------------------------------------
def hero_section():
    st.markdown("""
    <div class="hero">
        <h1>Happy Birthday Spoorthi 🎉</h1>
        <h3>Built with Love by Bindu | 24th Feb 2026</h3>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# PERSONAL MESSAGE
# ---------------------------------------------------
def message_section():
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 💌 How Did We Even Become This Close? 😂")

    st.markdown("""
    Not sure when.  
    Not sure how.  
    Not sure why.

    But somehow we met…  
    and ended up sharing something genuinely special.

    From random conversations  
    to serious career talks,  
    from lunch together  
    to moments that quietly became memories —

    Thank you for the advice.  
    Thank you for the clarity.  
    Thank you for being real.

    Great to have met you.  
    Some bonds don’t need explanation — they just exist. 💛
    """)
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------------------------------------------
# NAME POEM (Natural & Cool)
# ---------------------------------------------------
def poem_section():
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### ✨ SPOORTHI — But Make It Poetry")

    st.markdown("""
    **S** – Soft in heart, yet strong when it truly matters.  

    **P** – Persistent with dreams, even when the road feels uncertain.  

    **O** – Open to growth, change, and everything life teaches.  

    **O** – One of a kind — not loud, but unforgettable.  

    **R** – Radiating warmth in the simplest ways.  

    **T** – Thoughtful with words, powerful in presence.  

    **H** – Holding grace even during chaos.  

    **I** – Infinite light, quietly building a beautiful future.
    """)
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------------------------------------------
# PHOTOS
# ---------------------------------------------------
def slideshow_section():
    st.markdown("### 📸 Snapshots of Fun Times 😎")

    image_folder = "images"
    if not os.path.exists(image_folder):
        st.warning("Images folder not found.")
        return

    images = [os.path.join(image_folder, img)
              for img in os.listdir(image_folder)
              if img.lower().endswith(('.png', '.jpg', '.jpeg'))]

    if not images:
        st.info("Add photos inside /images folder")
        return

    if "slide_index" not in st.session_state:
        st.session_state.slide_index = 0

    st.image(images[st.session_state.slide_index], width=300)

    col1, col2, col3 = st.columns([1,1,1])
    with col1:
        if st.button("⬅"):
            st.session_state.slide_index = (st.session_state.slide_index - 1) % len(images)
    with col3:
        if st.button("➡"):
            st.session_state.slide_index = (st.session_state.slide_index + 1) % len(images)

# ---------------------------------------------------
# DRAMATIC AI SURPRISE
# ---------------------------------------------------
# def surprise_section():
#     st.markdown("### 🚀 A Special Message for Spoorthi’s Next Adventure!")

#     if "ai_surprise" not in st.session_state:
#         st.session_state.ai_surprise = False
#     if "balloons_done" not in st.session_state:
#         st.session_state.balloons_done = False

#     if not st.session_state.ai_surprise:
#         if st.button("🎁 Reveal Your Surprise Message"):
#             st.session_state.ai_surprise = True
#             st.rerun()
#     else:
#         if not st.session_state.balloons_done:
#             st.balloons()
#             st.session_state.balloons_done = True

#         st.success("🎉 Congratulations, Spoorthi! 🎉")
#         st.markdown("""
#         <div class="ai-glow">
#         🌟 **Dear Spoorthi,**  

#         Today is not just your birthday — it’s a celebration of the amazing journey ahead.  
#         As you step into the world of AI Engineering, imagine each challenge as a **new model to train**, every experience as a **data point**, and each lesson as a **feature that strengthens your neural network of life**.  

#         💡 Your curiosity is your **learning rate**, your persistence is your **optimizer**, and your creativity is the **RAG pipeline** that will generate endless joy and solutions.  
#         🚀 Tackle every task like a multi-agent system: collaborate, experiment, iterate, and deploy your brilliance at maximum capacity.  
#         🌈 Each insight you discover, every experiment you run, and every “aha” moment is a **successful inference in your personal growth network**.  

#         🥳 May this year bring you **fun adventures, inspiring projects, and epic memories**,  
#         and may your career as an AI Engineer be as **legendary and limitless as your potential**!  
        
#         🤖 Mini AI Analysis of Spoorthi (Beta v1.0):
#         <table style="width:100%; border-collapse: collapse; margin-top:8px; color:#fff;">
#           <tr style="border-bottom:1px solid rgba(255,255,255,0.2);">
#             <th style="padding:6px 12px; text-align:left; color:#ffd36b;">Metric</th>
#             <th style="padding:6px 12px; text-align:left; color:#9ad1ff;">Score</th>
#             <th style="padding:6px 12px; text-align:left; color:#ff7ab6;">Fun Insight</th>
#           </tr>
#           <tr>
#             <td style="padding:6px 12px;">Kindness</td>
#             <td style="padding:6px 12px;">98%</td>
#             <td style="padding:6px 12px;">Powers every interaction like an empathetic neural net</td>
#           </tr>
#           <tr>
#             <td style="padding:6px 12px;">Positivity</td>
#             <td style="padding:6px 12px;">99%</td>
#             <td style="padding:6px 12px;">Biases the world towards joy and laughter</td>
#           </tr>
#           <tr>
#             <td style="padding:6px 12px;">Creativity</td>
#             <td style="padding:6px 12px;">97%</td>
#             <td style="padding:6px 12px;">Generates innovative solutions faster than SGD</td>
#           </tr>
#           <tr>
#             <td style="padding:6px 12px;">Curiosity</td>
#             <td style="padding:6px 12px;">100%</td>
#             <td style="padding:6px 12px;">Max learning rate — always exploring new datasets of life</td>
#           </tr>
#         </table><br>

#         💛 **Here’s to friendship, growth, and a pipeline full of happiness. Happy Birthday, Spoorthi!**
#         </div>
#         """, unsafe_allow_html=True)

def surprise_section():
    st.markdown("### 🚀 A Special Message for Spoorthi’s Next Adventure!")

    if "ai_surprise" not in st.session_state:
        st.session_state.ai_surprise = False
    if "balloons_done" not in st.session_state:
        st.session_state.balloons_done = False

    if not st.session_state.ai_surprise:
        if st.button("🎁 Reveal Your Surprise Message"):
            st.session_state.ai_surprise = True
            st.rerun()
    else:
        if not st.session_state.balloons_done:
            st.balloons()
            st.session_state.balloons_done = True

        st.success("🎉 Congratulations, Spoorthi! 🎉")
        st.markdown("""
        <div class="ai-glow" style="padding:16px; border-radius:14px; background:rgba(255,255,255,0.03); color:#fff; font-family:'Montserrat',sans-serif;">
        🌟 <b>Dear Spoorthi,</b><br><br>

        Today is not just your birthday — it’s a celebration of the amazing journey ahead.<br>
        As you step into the world of AI Engineering, imagine each challenge as a <b>new model to train</b>, every experience as a <b>data point</b>, and each lesson as a <b>feature that strengthens your neural network of life</b>.<br><br>

        💡 Your curiosity is your <b>learning rate</b>, your persistence is your <b>optimizer</b>, and your creativity is the <b>RAG pipeline</b> that will generate endless joy and solutions.<br>
        🚀 Tackle every task like a multi-agent system: collaborate, experiment, iterate, and deploy your brilliance at maximum capacity.<br>
        🌈 Each insight you discover, every experiment you run, and every “aha” moment is a <b>successful inference in your personal growth network</b>.<br><br>

        🥳 May this year bring you <b>fun adventures, inspiring projects, and epic memories</b>,<br>
        and may your career as an AI Engineer be as <b>legendary and limitless as your potential</b>!<br><br>

        <b>🤖 Mini AI Analysis of Spoorthi (Beta v1.0)</b>
        <table style="width:100%; border-collapse: collapse; margin-top:8px; color:#fff;">
          <tr style="border-bottom:1px solid rgba(255,255,255,0.2);">
            <th style="padding:6px 12px; text-align:left; color:#ffd36b;">Metric</th>
            <th style="padding:6px 12px; text-align:left; color:#9ad1ff;">Score</th>
            <th style="padding:6px 12px; text-align:left; color:#ff7ab6;">Fun Insight</th>
          </tr>
          <tr>
            <td style="padding:6px 12px;">Kindness</td>
            <td style="padding:6px 12px;">98%</td>
            <td style="padding:6px 12px;">Powers every interaction like an empathetic neural net</td>
          </tr>
          <tr>
            <td style="padding:6px 12px;">Positivity</td>
            <td style="padding:6px 12px;">99%</td>
            <td style="padding:6px 12px;">Biases the world towards joy and laughter</td>
          </tr>
          <tr>
            <td style="padding:6px 12px;">Creativity</td>
            <td style="padding:6px 12px;">97%</td>
            <td style="padding:6px 12px;">Generates innovative solutions faster than SGD</td>
          </tr>
          <tr>
            <td style="padding:6px 12px;">Curiosity</td>
            <td style="padding:6px 12px;">100%</td>
            <td style="padding:6px 12px;">Max learning rate — always exploring new datasets of life</td>
          </tr>
        </table><br>

        💛 <b>Here’s to friendship, growth, and a pipeline full of happiness. Happy Birthday, Spoorthi!</b>
        </div>
        """, unsafe_allow_html=True)
# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------
def footer():
    st.markdown('<div class="footer">Made with ❤️ by Bindu | 2026</div>', unsafe_allow_html=True)

# ---------------------------------------------------
# MAIN
# ---------------------------------------------------
def main():
    load_css()
    play_music()           # 🎵 feel-good background music
    hero_section()
    message_section()
    poem_section()
    slideshow_section()
    surprise_section()
    footer()

if __name__ == "__main__":
    main()


