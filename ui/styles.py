"""All CSS and the video HTML snippets live here (no CSS anywhere else)."""
import streamlit as st

# Sky blue is primary, amber is the accent, and the remaining colors support
# contrast, surfaces, focus states, and existing semantic status badges.
PALETTE = {
    "primary": "#0A5EB0",
    "primary_dark": "#06397A",
    "primary_darkest": "#042A5C",
    "primary_hover": "#084C8F",
    "primary_rgb": "10, 94, 176",
    "primary_dark_rgb": "6, 57, 122",
    "primary_darkest_rgb": "4, 42, 92",
    "accent": "#FFB703",
    "accent_hover": "#E6A400",
    "accent_text": "#B26A00",
    "accent_rgb": "255, 183, 3",
    "bg": "#F4F8FC",
    "card": "#FFFFFF",
    "tint": "#E6F0FA",
    "border": "#D6E4F2",
    "text": "#0B1F3A",
    "muted": "#5B6B7F",
    "success_bg": "#E3F1E4",
    "success_text": "#1E6B2E",
    "danger_bg": "#FBE0E0",
    "danger_text": "#9B1C1C",
}
PALETTE_VARIABLES = "\n".join(
    f"  --{name.replace('_', '-')}: {value};" for name, value in PALETTE.items()
)
PALETTE_ROOT = f":root {{\n{PALETTE_VARIABLES}\n}}\n"

CSS = """
<style>
""" + PALETTE_ROOT + """
.stApp{background:var(--bg);}
.block-container{max-width:1200px;padding-top:1rem;padding-bottom:3rem;}
h1,h2,h3{font-family:Georgia,'Times New Roman',serif;color:var(--primary-dark);}
.stButton>button,.stDownloadButton>button,.stFormSubmitButton>button{border-radius:999px;font-weight:600;}
.stButton>button[kind="primary"],.stFormSubmitButton>button[kind="primary"],.stFormSubmitButton>button[kind="primaryFormSubmit"]{background:var(--accent)!important;border-color:var(--accent)!important;color:var(--text)!important;}
.stButton>button[kind="primary"]:hover,.stFormSubmitButton>button[kind="primary"]:hover,.stFormSubmitButton>button[kind="primaryFormSubmit"]:hover{background:var(--accent-hover)!important;border-color:var(--accent-hover)!important;}
[data-testid="stMain"] .stButton>button:not([kind="primary"]):not([kind="primaryFormSubmit"]),[data-testid="stMain"] .stDownloadButton>button,[data-testid="stMain"] .stFormSubmitButton>button:not([kind="primary"]):not([kind="primaryFormSubmit"]){background:transparent!important;border-color:var(--primary)!important;color:var(--primary)!important;}
.stButton>button:not([kind="primary"]):not([kind="primaryFormSubmit"]):hover,.stDownloadButton>button:hover,.stFormSubmitButton>button:not([kind="primary"]):not([kind="primaryFormSubmit"]):hover{background:var(--primary-hover)!important;border-color:var(--primary-hover)!important;color:var(--card)!important;}
.stButton>button:not([kind="primary"]):not([kind="primaryFormSubmit"]):active,.stDownloadButton>button:active,.stFormSubmitButton>button:not([kind="primary"]):not([kind="primaryFormSubmit"]):active{background:var(--primary-hover)!important;border-color:var(--primary-hover)!important;color:var(--card)!important;}
:focus-visible{outline-color:var(--accent);}
a{color:var(--primary);}
a:hover{color:var(--primary-hover);}
.stTabs [data-baseweb="tab"][aria-selected="true"]{color:var(--primary);}
.stTabs [data-baseweb="tab-highlight"]{background-color:var(--primary);}

/* Sidebar */
[data-testid="stSidebar"]{background:linear-gradient(180deg,var(--primary),var(--primary-dark),var(--primary-darkest));}
[data-testid="stSidebar"] *{color:var(--bg);}
[data-testid="stSidebar"] .stButton>button{width:100%;justify-content:flex-start;background:transparent;border:1px solid rgba(var(--accent-rgb),.55);}
[data-testid="stSidebar"] .stButton>button:hover{background:var(--accent)!important;border-color:var(--accent)!important;}
[data-testid="stSidebar"] .stButton>button:hover *{color:var(--text)!important;}
.side-brand{font-family:Georgia,serif;font-size:1.5rem;color:var(--accent);margin:6px 0 14px;}

/* Page headings */
.page-title{font-family:Georgia,serif;font-size:2.1rem;color:var(--text);}
.page-sub{color:var(--muted);margin-bottom:16px;}
.section-title{font-family:Georgia,serif;font-size:2rem;color:var(--text);margin-top:46px;}
.section-sub{color:var(--muted);margin-bottom:12px;}
.gold-line{width:60px;height:3px;background:var(--accent);border-radius:2px;margin:6px 0 10px;}
.btn-spacer{height:1.7rem;}

/* Announcement bar and hero */
.announce{background:var(--primary-darkest);color:var(--accent);text-align:center;padding:8px 12px;border-radius:10px;font-size:.85rem;margin-bottom:10px;}
.hero{position:relative;width:100%;height:100vh;min-height:750px;overflow:hidden;border-radius:18px;color:var(--card);background:linear-gradient(135deg,var(--primary),var(--primary-darkest));}
.hero video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:0;}
.hero-overlay{position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(var(--primary-dark-rgb),.18),rgba(var(--primary-darkest-rgb),.58));}
.hero-content{position:relative;z-index:2;height:100%;display:flex;flex-direction:column;justify-content:center;gap:12px;padding:0 6%;}
.hero-kicker{letter-spacing:4px;color:var(--accent);font-size:.85rem;margin-bottom:2px;text-shadow:0 2px 8px rgba(0,0,0,.7);}
.hero-title{font-family:Georgia,serif;font-size:3.8rem;line-height:1.1;max-width:720px;color:var(--card);text-shadow:0 3px 14px rgba(0,0,0,.75);}
.hero-text{max-width:560px;margin:8px 0 12px;font-size:1.1rem;color:var(--bg);text-shadow:0 2px 8px rgba(0,0,0,.8);}
.hero-actions{display:flex;flex-wrap:wrap;gap:12px;margin-top:8px;}
.hero .btn{display:inline-block;padding:12px 26px;border-radius:999px;font-weight:700;text-decoration:none !important;}
.hero .btn-gold{background:var(--accent);color:var(--text) !important;}
.hero .btn-gold:hover{background:var(--accent-hover);}
.hero .btn-outline{border:2px solid var(--primary);background:var(--bg);color:var(--primary) !important;}
.hero .btn-outline:hover{background:var(--primary-hover);border-color:var(--primary-hover);color:var(--card) !important;}

/* Cards and grids */
.sw-grid{display:grid;gap:18px;margin:12px 0 24px;}
.cols-2{grid-template-columns:repeat(2,1fr);}
.cols-3{grid-template-columns:repeat(3,1fr);}
.cols-4{grid-template-columns:repeat(4,1fr);}
@media(max-width:900px){.sw-grid{grid-template-columns:repeat(2,1fr) !important;}}
@media(max-width:600px){.sw-grid{grid-template-columns:1fr !important;}}
.sw-card{background:var(--card);border:1px solid var(--border);border-radius:16px;padding:20px;margin-bottom:8px;box-shadow:0 2px 8px rgba(var(--primary-rgb),.06);}
/* Keep every card video evenly cropped and preserve its poster when a clip is missing. */
.card-media{display:block;width:100%;height:145px;object-fit:cover;border-radius:12px;margin:0 0 14px;background:var(--primary);}
.card-tag{color:var(--accent-text);font-weight:700;font-size:.75rem;letter-spacing:1px;text-transform:uppercase;}
.card-title{font-family:Georgia,serif;font-size:1.25rem;color:var(--text);margin:4px 0 6px;}
.card-text{color:var(--text);font-size:.95rem;line-height:1.5;}
.card-price{color:var(--primary);font-weight:700;margin-top:8px;}
.dest-banner{position:relative;height:145px;overflow:hidden;border-radius:12px;margin-bottom:12px;background:var(--primary);}
.dest-banner .card-media{height:100%;margin:0;border-radius:12px;}
.dest-code{position:absolute;top:10px;left:10px;padding:5px 10px;border:1px solid rgba(var(--accent-rgb),.7);border-radius:999px;background:rgba(var(--primary-darkest-rgb),.88);color:var(--card);font-size:.75rem;font-weight:700;letter-spacing:1px;pointer-events:none;}

/* Badges, flight cards, steps, tickets */
.badge{display:inline-block;padding:2px 10px;border-radius:999px;font-size:.75rem;font-weight:700;}
.badge-ok{background:var(--success-bg);color:var(--success-text);}
.badge-warn{background:var(--accent);color:var(--text);}
.badge-bad{background:var(--danger-bg);color:var(--danger-text);}
.flight-card{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;background:var(--card);border:1px solid var(--border);border-left:6px solid var(--primary);border-radius:14px;padding:16px 20px;margin-top:12px;}
.fc-route{font-family:Georgia,serif;font-size:1.2rem;color:var(--primary-dark);}
.fc-time{font-family:Georgia,serif;font-size:1.6rem;color:var(--primary-dark);}
.steps{display:flex;gap:8px;margin:10px 0 20px;}
.step{flex:1;text-align:center;padding:8px;border-radius:10px;background:var(--tint);color:var(--muted);font-weight:600;font-size:.85rem;}
.step.active{background:var(--primary);color:var(--card);}
.step.done{background:var(--accent);color:var(--text);}
.seat-legend{color:var(--muted);font-size:.9rem;margin-bottom:8px;}

/* Footer and video fallback */
.footer{background:var(--primary-darkest);color:var(--bg);border-radius:18px;padding:30px;margin-top:46px;}
.footer-brand{font-family:Georgia,serif;font-size:1.6rem;color:var(--accent);}
.footer-note{border-top:1px solid rgba(var(--accent-rgb),.3);margin-top:18px;padding-top:12px;font-size:.85rem;}
.travel-fallback{position:relative;height:500px;border-radius:18px;overflow:hidden;background:linear-gradient(135deg,var(--primary),var(--accent));}
.travel-fallback video{width:100%;height:100%;object-fit:cover;}
</style>
"""

# This runs inside its own iframe, so it needs its own small CSS.
TRAVEL_VIDEO_HTML = """
<style>
""" + PALETTE_ROOT + """
body{margin:0;font-family:Georgia,serif;}
.wrap{position:relative;height:500px;border-radius:18px;overflow:hidden;background:linear-gradient(135deg,var(--primary),var(--accent));}
video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(var(--primary-dark-rgb),.3),rgba(var(--primary-darkest-rgb),.85));}
.text{position:absolute;left:6%;bottom:14%;color:var(--card);max-width:560px;}
.text h2{font-size:2.3rem;margin:0 0 8px;}
.text p{margin:0;font-size:1.05rem;color:var(--bg);}
button{position:absolute;right:20px;bottom:20px;padding:8px 18px;border-radius:999px;cursor:pointer;border:1px solid var(--primary);background:rgba(var(--primary-dark-rgb),.85);color:var(--card);font-size:.9rem;}
button:hover{border-color:var(--primary-hover);background:var(--primary-hover);}
</style>
<div class="wrap">
  <video id="v" src="/app/static/videos/scroll-travel.mp4" muted loop playsinline preload="auto"></video>
  <div class="shade"></div>
  <div class="text">
    <h2>The world is closer than you think</h2>
    <p>From sunrise departures to late-night arrivals, every Skyward journey is designed around you.</p>
  </div>
  <button id="b">Pause</button>
</div>
<script>
var video = document.getElementById("v");
var button = document.getElementById("b");
var userPaused = false;
video.muted = true;

// Play only while at least 25% of the video is visible
var observer = new IntersectionObserver(function (entries) {
  entries.forEach(function (entry) {
    if (entry.isIntersecting && !userPaused) {
      video.play().catch(function () {});
    } else {
      video.pause();
    }
  });
}, { threshold: 0.25 });
observer.observe(video);

video.addEventListener("play", function () { button.textContent = "Pause"; });
video.addEventListener("pause", function () { button.textContent = "Play"; });

button.addEventListener("click", function () {
  if (video.paused) {
    userPaused = false;
    video.play();
  } else {
    userPaused = true;
    video.pause();
  }
});
</script>
"""

FALLBACK_VIDEO_HTML = """
<div class="travel-fallback">
<video autoplay muted loop playsinline src="/app/static/videos/scroll-travel.mp4"></video>
</div>
"""

CARD_HOVER_SCRIPT = """
<script>
var page = window.parent.document;

function cardVideoFromEvent(event) {
  return event.target.closest("video.sw-hover-video");
}

// Delegation keeps hover working when Streamlit replaces card elements.
if (!page.documentElement.dataset.cardHoverInstalled) {
  page.documentElement.dataset.cardHoverInstalled = "true";
  page.addEventListener("mouseover", function (event) {
    var video = cardVideoFromEvent(event);
    if (!video || video.contains(event.relatedTarget)) return;
    var playback = video.play();
    if (playback) playback.catch(function (error) {
      console.warn("Card video could not play:", error);
    });
  });
  page.addEventListener("mouseout", function (event) {
    var video = cardVideoFromEvent(event);
    if (!video || video.contains(event.relatedTarget)) return;
    video.pause();
    video.currentTime = 0;
  });
}
</script>
"""


def inject_css():
    st.markdown(CSS, unsafe_allow_html=True)
