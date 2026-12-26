import streamlit as st
import os, glob, random, html
from pathlib import Path

st.set_page_config(page_title="A Little Universe Called Naga", page_icon="💚", layout="wide")

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"
PHOTOS = sorted((ASSETS / "photos").glob("*.jpg"))
MUSIC = {
    "Vintage Piano · soft & timeless": ASSETS / "music" / "vintage_piano.wav",
    "Starlit Dream · dreamy & gentle": ASSETS / "music" / "starlit_dream.wav",
    "Memory Box · warm & nostalgic": ASSETS / "music" / "memory_box.wav",
}

PAGES = [
    "A Secret For You", "The Birthday Reveal", "A Gallery Called Naga",
    "A Few Things About You", "Songs That Feel Like You", "A Letter From Aru",
    "Little Notes, Just Because", "A Sky Full of Wishes", "A Tiny Question",
    "Make a Wish", "One Last Little Thing"
]

if "page" not in st.session_state:
    st.session_state.page = 0
if "music_choice" not in st.session_state:
    st.session_state.music_choice = list(MUSIC.keys())[0]
if "wish_open" not in st.session_state:
    st.session_state.wish_open = False
if "secret_open" not in st.session_state:
    st.session_state.secret_open = False
if "answer" not in st.session_state:
    st.session_state.answer = None

def go(n):
    st.session_state.page = max(0, min(len(PAGES)-1, n))

def safe_img(path, width=None):
    if path.exists():
        st.image(str(path), use_container_width=True)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=DM+Sans:wght@400;500;600;700&family=Great+Vibes&display=swap');
:root { --forest:#153f31; --leaf:#2d7655; --mint:#dcebdd; --cream:#f8f3e7; --gold:#d8b66a; --blue:#254b83; }
.stApp { background: radial-gradient(circle at 10% 8%, #e8f1e3 0, transparent 28%), radial-gradient(circle at 90% 18%, #e5ebf6 0, transparent 25%), linear-gradient(145deg,#f7f3e9,#edf3e9 55%,#e8edf5); color:#18382e; }
.block-container { max-width: 1100px; padding-top: 1.4rem; padding-bottom: 4rem; }
h1,h2,h3 { font-family:'Cormorant Garamond',serif !important; color:#174533 !important; }
p,li,label,div { font-family:'DM Sans',sans-serif; }
.hero { background:linear-gradient(135deg,rgba(17,65,47,.96),rgba(37,75,131,.94)); border:1px solid rgba(226,204,143,.65); border-radius:28px; padding:48px 34px; color:#fff8e9; text-align:center; box-shadow:0 22px 60px rgba(22,55,43,.18); position:relative; overflow:hidden; }
.hero:before { content:'✦  ✧  ·  ✦  ·  ✧  ✦'; position:absolute; top:14px; left:0; right:0; color:#f1dba2; letter-spacing:18px; opacity:.8; }
.hero h1 { color:#fff8e9 !important; font-size:clamp(2.8rem,7vw,5.3rem) !important; margin:12px 0 2px; }
.script { font-family:'Great Vibes',cursive; color:#e8d29a; font-size:2.4rem; }
.kicker { text-transform:uppercase; letter-spacing:4px; font-size:.72rem; color:#dcebdc; }
.sub { color:#f5efdf; font-size:1.04rem; line-height:1.8; max-width:700px; margin:0 auto; }
.paper { background:rgba(255,252,243,.88); border:1px solid #e4d9bd; border-radius:22px; padding:26px; box-shadow:0 12px 34px rgba(34,65,48,.07); }
.note { background:#fffaf0; border-left:4px solid #d1b36b; padding:18px 22px; border-radius:8px 18px 18px 8px; font-family:'Cormorant Garamond',serif; font-size:1.35rem; color:#294b3c; line-height:1.55; }
.smallcaps { letter-spacing:3px; text-transform:uppercase; color:#63816e; font-size:.72rem; font-weight:700; }
.pill { display:inline-block; border:1px solid #d6c89f; color:#315e49; border-radius:30px; padding:7px 13px; margin:4px; background:#fffaf0; font-size:.8rem; }
.photo-frame { background:#fffdf7; padding:12px 12px 35px; border:1px solid #e7dec9; box-shadow:0 10px 25px rgba(25,55,40,.13); border-radius:4px; transform:rotate(-1deg); }
.footer { text-align:center; color:#789080; font-size:.8rem; padding:25px 0 5px; }
div.stButton > button { border-radius:30px; border:1px solid #b9c9b4; background:linear-gradient(120deg,#194d38,#315f89); color:white; padding:.62rem 1.35rem; font-weight:600; transition:all .2s ease; }
div.stButton > button:hover { border-color:#d6bd79; color:#fff8e9; transform:translateY(-2px); }
div[data-testid="stSelectbox"] > label { color:#315b47; font-weight:600; }
hr { border-color:#dfd7c5; }
[data-testid="stSidebar"] { background:#e8efe5; }
</style>
""", unsafe_allow_html=True)

# Top brand strip and music player
st.markdown('<div style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;"><div class="smallcaps">A little universe · made with 💚 by Aru</div><div class="smallcaps">28 · 12 · 2005 ✨</div></div>', unsafe_allow_html=True)
with st.expander("🎧 Choose the soundtrack for this little world", expanded=False):
    st.session_state.music_choice = st.selectbox("Pick a mood", list(MUSIC.keys()), index=list(MUSIC.keys()).index(st.session_state.music_choice))
    st.caption("These are original, gentle instrumental loops made for this surprise. Press play whenever you feel like it.")
    music_path = MUSIC[st.session_state.music_choice]
    if music_path.exists():
        st.audio(str(music_path), format="audio/wav", loop=True)

# Progress / navigation
current = st.session_state.page
st.progress((current+1)/len(PAGES), text=f"Chapter {current+1} of {len(PAGES)}  ·  {PAGES[current]}")
nav_cols = st.columns(5)
for i, c in enumerate(nav_cols):
    with c:
        if st.button(["✦ Home","♡ Memories","♪ Songs","✉ Letter","★ Wishes"][i], key=f"nav_{i}", use_container_width=True):
            go([0,2,4,5,7][i])
            st.rerun()

def title(kicker, heading, sub=""):
    st.markdown(f'<div style="text-align:center;margin:28px 0 24px;"><div class="smallcaps">{kicker}</div><h1 style="font-size:3.1rem;margin:4px 0;">{heading}</h1><div style="color:#68816e;max-width:720px;margin:auto;line-height:1.7;">{sub}</div></div>', unsafe_allow_html=True)

def quote(text):
    st.markdown(f'<div class="note">“{text}”</div>', unsafe_allow_html=True)

def page_controls():
    st.divider()
    left, mid, right = st.columns([1,2,1])
    with left:
        if st.button("← Previous", disabled=current==0, use_container_width=True):
            go(current-1); st.rerun()
    with mid:
        st.markdown(f'<div style="text-align:center;color:#708777;padding-top:8px;">{current+1:02d} / {len(PAGES):02d} &nbsp; ✧ &nbsp; {html.escape(PAGES[current])}</div>', unsafe_allow_html=True)
    with right:
        if st.button("Next chapter →", disabled=current==len(PAGES)-1, use_container_width=True):
            go(current+1); st.rerun()

if current == 0:
    st.markdown("""
    <div class="hero">
      <div class="kicker">A little surprise has found its way to you</div>
      <div class="script">For someone unforgettable</div>
      <h1>Naga 💚</h1>
      <p class="sub">This isn't just a birthday page. It's a tiny universe of words, memories, music and wishes — collected for one very special person.</p>
      <div style="margin-top:24px;color:#ead9a9;letter-spacing:5px;">✦  ♡  ✧  ♡  ✦</div>
      <p style="margin-top:22px;color:#e4ebdf;">Made with a little extra care by <b style="color:#fff;">Aru</b> 💙</p>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    quote("Some people become special without needing a thousand memories. Sometimes, their place in your heart simply stays.")
    st.markdown("<div style='text-align:center;margin:24px 0;color:#567763;'>Psst... there are little surprises hidden in the chapters. Don't rush. 🌙</div>", unsafe_allow_html=True)
    if st.button("OPEN YOUR LITTLE UNIVERSE ✨", use_container_width=True):
        go(1); st.rerun()

elif current == 1:
    title("A date worth celebrating", "Happiest Birthday, Naga! 🎂", "28 December 2005 · A whole lot of lovely years, and so many beautiful ones still waiting.")
    st.markdown('<div class="hero"><div class="script">Today, the universe celebrates</div><h1>NAGA</h1><p class="sub">May your days be gentle, your dreams be brave, and your smile always find a reason to stay.</p><div style="font-size:2.2rem;margin-top:14px;">🎂 🥳 🌷 ✨ 💚</div></div>', unsafe_allow_html=True)
    st.write("")
    a,b,c = st.columns(3)
    a.metric("Her day", "28 December")
    b.metric("Her year", "2005")
    c.metric("Her colour", "Green 💚")
    quote("If happiness had a birthday, I hope it would look a little like you.")
    st.caption("Aru's tiny birthday note: keep shining, even on the days you don't notice your own light.")

elif current == 2:
    title("A scrapbook of her little universe", "A Gallery Called Naga 📸", "Ten solo frames, each with its own little kind of magic. Every picture deserves its own page in the world.")
    captions = [
        "A little sunshine, wherever she goes. ☀️",
        "Some smiles don't need a caption. 🌷",
        "Quietly becoming her own kind of wonderful. ✨",
        "A moment, a mirror, a thousand little stories. 🪞",
        "A face that makes ordinary days feel softer. 💚",
        "A little mischief, a lot of charm. 😄",
        "Walking her own path, beautifully. 🌿",
        "A frame full of grace and colour. 🌸",
        "The world looks different from her point of view. 🌙",
        "Just Naga being Naga — and that's enough. 💫"
    ]
    for start in range(0, len(PHOTOS), 2):
        cols = st.columns(2)
        for j, col in enumerate(cols):
            idx = start+j
            if idx < len(PHOTOS):
                with col:
                    st.markdown('<div class="paper">', unsafe_allow_html=True)
                    st.image(str(PHOTOS[idx]), use_container_width=True)
                    st.markdown(f"<div style='text-align:center;font-family:Cormorant Garamond,serif;font-size:1.35rem;color:#315b47;margin-top:8px;'>{captions[idx]}</div>", unsafe_allow_html=True)
                    st.markdown(f"<div style='text-align:center;color:#9b895e;font-size:.72rem;letter-spacing:2px;'>NAGA · LITTLE MOMENT {idx+1:02d}</div></div>", unsafe_allow_html=True)
    quote("Not every beautiful story needs a picture together. Some stories are made of the way someone remains important, even from a little distance.")

elif current == 3:
    title("A few things worth saying", "Little Things About You 🌼", "Not a checklist. Just a few observations from someone who thinks you're pretty wonderful.")
    items = [
        ("Your presence", "You don't have to be the loudest person in a room to be remembered."),
        ("Your smile", "It has a way of making a simple moment look like a favourite memory."),
        ("Your own little world", "I hope you never shrink yourself to fit into somebody else's expectations."),
        ("Your heart", "May it always receive the kindness it quietly gives."),
        ("Your dreams", "I hope you chase them without apologising for wanting something big."),
        ("Your uniqueness", "There is no second Naga. That itself is a lovely thing.")
    ]
    for i,(head,body) in enumerate(items):
        with st.expander(f"✧ {head}"):
            st.write(body)
            st.caption("A tiny reminder from Aru 💙")
    quote("Maybe I haven't collected endless moments with you. But I know this much: your place in my thoughts never needed a calendar.")

elif current == 4:
    title("A soundtrack for the unsaid", "Songs That Feel Like You 🎶", "Some songs say the things we don't always know how to put into our own words.")
    songs = [
        ("Thozhiyai En Kadhaliyai", "A song title that feels like a whole paragraph — friendship, affection, and a feeling that refuses to fit into one word.", "💚"),
        ("Unnai Andri Veru Sondham Enakku Illaye", "A title with the warmth of belonging. Some connections feel close even when life keeps people busy.", "🌙"),
        ("Aru's little old-song corner", "For the days when a melody feels like a letter, and a lyric feels like it knew your story.", "🎼")
    ]
    for name,desc,emoji in songs:
        st.markdown(f'<div class="paper" style="margin:12px 0;"><div class="smallcaps">THE VINTAGE PLAYLIST {emoji}</div><h3 style="margin:5px 0;">{name}</h3><div style="color:#536f60;line-height:1.7;">{desc}</div></div>', unsafe_allow_html=True)
    quote("“Manasodu ullatha pesu ennidam, baaram theerum...”")
    st.caption("A line you mentioned — kept here like a little note. The rest of this page uses original song-inspired words, not copied lyrics.")
    quote("If our story had a background score, I think it would be one of those old melodies that feels familiar even the first time you hear it.")
    st.markdown("**A few Aru-made lines, with an old-song feeling:**")
    for line in [
        "Sila uravugalukku daily pesanum nu avasiyam illa; ninaivula irundha podhum. 💚",
        "Un sirippu oru paattu na, adha repeat-la kekka thonum. 🎶",
        "Distance irukkalaam... aana sila peroda importance-ku distance measure illa. 🌙",
        "Some people are not a chapter you finish. They're a melody that stays."
    ]:
        st.markdown(f'<div class="pill">{line}</div>', unsafe_allow_html=True)

elif current == 5:
    title("A small letter, from the heart", "Dear Naga… 💌", "No grand explanation. Just a few things Aru wanted you to know.")
    st.markdown("""
    <div class="paper" style="max-width:820px;margin:auto;">
      <div class="script" style="font-size:2.6rem;">Dear Naga,</div>
      <p style="font-family:Cormorant Garamond,serif;font-size:1.35rem;line-height:1.85;color:#355443;">
      I don't think we have spent a huge amount of time together, and maybe that's what makes this little note a little difficult to explain. But some people don't need constant conversations to remain special.
      <br><br>
      Life gets busy. Days pass. Messages may become fewer. Still, there are people whose place doesn't really change. You're one of those people to me.
      <br><br>
      I hope this new year of your life brings you peaceful mornings, unexpected happiness, kind people, brave dreams and a thousand reasons to smile. Never doubt that you deserve good things.
      <br><br>
      And if you ever wonder whether someone is quietly wishing the best for you — well, here's your answer. 😉
      </p>
      <div class="script" style="text-align:right;font-size:2.4rem;">With lots of care,</div>
      <div style="text-align:right;color:#254b83;font-family:Cormorant Garamond,serif;font-size:1.8rem;">Aru 💙</div>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    if st.button("There's one more tiny note… 💌"):
        st.session_state.secret_open = not st.session_state.secret_open
    if st.session_state.secret_open:
        quote("I may not always have the perfect words, but I hope you never mistake my silence for a lack of affection. Some people are simply wished well, again and again.")

elif current == 6:
    title("Open one whenever you need a smile", "Little Notes, Just Because 🫶", "A small collection of confusingly sweet thoughts. No explanation required.")
    notes = [
        "You're allowed to be someone's favourite notification. Just saying. 📱",
        "If being effortlessly memorable was a subject, you'd probably top the class. 😌",
        "I was going to write something normal here. Then I remembered it's your page. Impossible. 😂",
        "Some people are sunshine. Some are moonlight. You can be both, depending on the day. 🌙☀️",
        "Reminder: drink water, eat properly, chase your dreams, and stop underestimating yourself. 💚",
        "A little mystery: why do some people stay special without even trying? Hmm. 🤭",
        "If this page made you smile, my work here is done. If it made you blush, I'll deny everything. 🙈",
        "You deserve the kind of happiness that doesn't need a reason."
    ]
    for i in range(0,len(notes),2):
        c1,c2 = st.columns(2)
        for col, note in zip((c1,c2), notes[i:i+2]):
            with col:
                st.markdown(f'<div class="paper" style="min-height:135px;margin-bottom:12px;"><div class="smallcaps">A NOTE FOR NAGA · {i+1 if col==c1 else i+2:02d}</div><div style="font-family:Cormorant Garamond,serif;font-size:1.3rem;color:#315b47;margin-top:10px;">{note}</div></div>', unsafe_allow_html=True)

elif current == 7:
    title("A sky full of good things", "Wishes I Hope Find You 🌠", "Tap the button. A little wish will find its way to you.")
    wishes = [
        "May you always find people who make you feel safe to be yourself. 💚",
        "May your hard work turn into opportunities you once only imagined. ✨",
        "May you travel to places that make your heart feel wide open. 🌍",
        "May your laughter become a frequent guest in every room you enter. 🌷",
        "May you never feel that you have to earn the right to rest. ☁️",
        "May this year surprise you in the kindest ways. 🎁",
        "May you always remember how much potential lives inside you. 🌟"
    ]
    if st.button("✨ Catch a little star"):
        st.session_state.wish_open = True
        st.session_state.wish_index = random.randrange(len(wishes))
    if st.session_state.wish_open:
        quote(wishes[st.session_state.get("wish_index",0)])
    st.markdown("<div style='text-align:center;font-size:2rem;margin:30px;'>✦ · 🌟 · ✧ · ⭐ · ✦</div>", unsafe_allow_html=True)

elif current == 8:
    title("A very important, not-so-important question", "Naga, tell me… 🤭", "No wrong answers. This is a tiny personality test made with affection.")
    st.markdown('<div class="paper">', unsafe_allow_html=True)
    st.markdown("**If you could keep one kind of magic in your pocket, what would it be?**")
    options = ["A rewind button for favourite moments ⏪", "A pause button for peaceful days ☁️", "A teleport button for dream destinations ✈️", "A tiny happiness machine ✨"]
    choice = st.radio("Choose your magic:", options, index=None)
    if st.button("Lock in my answer 💫", disabled=choice is None):
        st.session_state.answer = choice
    if st.session_state.answer:
        st.success("Answer saved in this little page: " + st.session_state.answer)
        st.caption("Aru's opinion: you deserve all four. No negotiations. 😌")
    st.markdown('</div>', unsafe_allow_html=True)
    quote("P.S. This quiz has no scientific value. Its only purpose is to make you smile.")

elif current == 9:
    title("Make a wish, birthday girl", "One Candle. A Thousand Possibilities. 🕯️", "Close your eyes for a second. Think of something beautiful you want life to bring you.")
    st.markdown('<div class="hero"><div style="font-size:4rem;">🎂</div><div class="script">Make a wish, Naga</div><h1>28 · 12 · 2005</h1><p class="sub">May the next chapter be softer, brighter, kinder and full of beautiful plot twists.</p><div style="font-size:2.4rem;">🕯️ ✨ 🎉 💚</div></div>', unsafe_allow_html=True)
    if st.button("I made my wish! 🎊", use_container_width=True):
        st.balloons()
        st.success("May it find its way to you, at exactly the right time. 💚")
    quote("And if one wish is not enough, I hope life gives you a whole sky full.")

elif current == 10:
    title("Before you go…", "One Last Little Thing 💚", "The end of this website, but definitely not the end of all the good things waiting for you.")
    st.markdown("""
    <div class="hero">
      <div class="script">For Naga, always</div>
      <h1>Stay lovely.</h1>
      <p class="sub">Thank you for being exactly who you are. Keep your green heart, your bright dreams and that one-of-a-kind Naga magic.</p>
      <div style="font-size:2.4rem;margin:22px 0;">💚 🌿 🦋 ✨ 💙</div>
      <p class="sub">Some people don't need a thousand shared photographs to be remembered fondly. Sometimes, one person's existence is already a reason to make something beautiful.</p>
      <div class="script" style="margin-top:26px;">With love & friendship,</div>
      <h2 style="color:#fff8e9 !important;font-size:2.8rem;">Aru 💙</h2>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    quote("And now you know who made this little universe. But you still don't know how many times I changed the words before getting them right. 😉")
    if st.button("Replay the surprise ↺", use_container_width=True):
        st.session_state.secret_open = False
        st.session_state.wish_open = False
        st.session_state.answer = None
        go(0); st.rerun()

page_controls()
st.markdown('<div class="footer">Made with care by Aru · For Naga · 28.12.2005 <br>Green for her 💚 · Blue for Aru 💙</div>', unsafe_allow_html=True)
