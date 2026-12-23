"""Home page: the full Skyward Airways landing page (one long scroll)."""
from datetime import date, timedelta

import streamlit as st
import streamlit.components.v1 as components

from ui.helpers import (ORIGINS, DESTINATIONS, TRAVEL_CLASSES, DISCLAIMER,
                        show_html, go_to, airport_label, format_price,
                        render_card_media)
from ui.styles import TRAVEL_VIDEO_HTML, FALLBACK_VIDEO_HTML, CARD_HOVER_SCRIPT

# Keep every local image path together so replacing assets is straightforward.
IMAGES = {
    "lisbon": "/app/static/images/lisbon.jpg",
    "tokyo": "/app/static/images/tokyo.jpg",
    "capetown": "/app/static/images/capetown.jpg",
    "newyork": "/app/static/images/newyork.jpg",
    "bangkok": "/app/static/images/bangkok.jpg",
    "london": "/app/static/images/london.jpg",
    "offer_saver": "/app/static/images/offer_saver.jpg",
    "offer_family": "/app/static/images/offer_family.jpg",
    "offer_student": "/app/static/images/offer_student.jpg",
    "offer_weekend": "/app/static/images/offer_weekend.jpg",
    "class_economy": "/app/static/images/class_economy.jpg",
    "class_premium": "/app/static/images/class_premium.jpg",
    "class_business": "/app/static/images/class_business.jpg",
    "class_first": "/app/static/images/class_first.jpg",
    "onboard_meals": "/app/static/images/onboard_meals.jpg",
    "onboard_screens": "/app/static/images/onboard_screens.jpg",
    "onboard_connect": "/app/static/images/onboard_connect.jpg",
    "onboard_comfort": "/app/static/images/onboard_comfort.jpg",
    "baggage_cabin": "/app/static/images/baggage_cabin.jpg",
    "baggage_checked": "/app/static/images/baggage_checked.jpg",
    "baggage_special": "/app/static/images/baggage_special.jpg",
    "airport_checkin": "/app/static/images/airport_checkin.jpg",
    "airport_lounge": "/app/static/images/airport_lounge.jpg",
    "airport_priority": "/app/static/images/airport_priority.jpg",
    "airport_assist": "/app/static/images/airport_assist.jpg",
    "tier_blue": "/app/static/images/tier_blue.jpg",
    "tier_silver": "/app/static/images/tier_silver.jpg",
    "tier_gold": "/app/static/images/tier_gold.jpg",
    "tier_platinum": "/app/static/images/tier_platinum.jpg",
}

# Keep card video paths together so local clips can be added without changing
# the card content below.
VIDEOS = {
    "lisbon": "/app/static/videos/lisbon.mp4",
    "tokyo": "/app/static/videos/tokyo.mp4",
    "capetown": "/app/static/videos/capetown.mp4",
    "newyork": "/app/static/videos/newyork.mp4",
    "bangkok": "/app/static/videos/bangkok.mp4",
    "london": "/app/static/videos/london.mp4",
    "offer_saver": "/app/static/videos/offer_saver.mp4",
    "offer_family": "/app/static/videos/offer_family.mp4",
    "offer_student": "/app/static/videos/offer_student.mp4",
    "offer_weekend": "/app/static/videos/offer_weekend.mp4",
    "class_economy": "/app/static/videos/class_economy.mp4",
    "class_premium": "/app/static/videos/class_premium.mp4",
    "class_business": "/app/static/videos/class_business.mp4",
    "class_first": "/app/static/videos/class_first.mp4",
    "onboard_meals": "/app/static/videos/onboard_meals.mp4",
    "onboard_screens": "/app/static/videos/onboard_screens.mp4",
    "onboard_connect": "/app/static/videos/onboard_connect.mp4",
    "onboard_comfort": "/app/static/videos/onboard_comfort.mp4",
    "baggage_cabin": "/app/static/videos/baggage_cabin.mp4",
    "baggage_checked": "/app/static/videos/baggage_checked.mp4",
    "baggage_special": "/app/static/videos/baggage_special.mp4",
    "airport_checkin": "/app/static/videos/airport_checkin.mp4",
    "airport_lounge": "/app/static/videos/airport_lounge.mp4",
    "airport_priority": "/app/static/videos/airport_priority.mp4",
    "airport_assist": "/app/static/videos/airport_assist.mp4",
    "tier_blue": "/app/static/videos/tier_blue.mp4",
    "tier_silver": "/app/static/videos/tier_silver.mp4",
    "tier_gold": "/app/static/videos/tier_gold.mp4",
    "tier_platinum": "/app/static/videos/tier_platinum.mp4",
}

POPULAR = [
    {"city": "Lisbon", "code": "LIS", "country": "Portugal", "price": 185000,
     "text": "Tiled streets, yellow trams and custard tarts by the river.",
     "image": "lisbon"},
    {"city": "Tokyo", "code": "NRT", "country": "Japan", "price": 210000,
     "text": "Neon nights, quiet shrines and the best ramen of your life.",
     "image": "tokyo"},
    {"city": "Cape Town", "code": "CPT", "country": "South Africa", "price": 195000,
     "text": "Table Mountain views, wine valleys and wild coastlines.",
     "image": "capetown"},
    {"city": "New York", "code": "JFK", "country": "United States", "price": 230000,
     "text": "Skyline walks, Broadway lights and a bagel on every corner.",
     "image": "newyork"},
    {"city": "Bangkok", "code": "BKK", "country": "Thailand", "price": 78000,
     "text": "Street food, golden temples and river boats at sunset.",
     "image": "bangkok"},
    {"city": "London", "code": "LHR", "country": "United Kingdom", "price": 165000,
     "text": "Royal parks, grand museums and cosy pubs in every lane.",
     "image": "london"},
]

OFFERS = {
    "title": "Offers", "subtitle": "Demo offers to make your fictional trip even better.", "columns": 4,
    "cards": [
        ("Save 15%", "Early Bird Saver", "Book 45 days ahead and save on selected fares. Demo code SKY15."),
        ("Family", "Family Getaway", "Kids under 12 fly at half price when two adults travel together."),
        ("Students", "Student Fares", "Extra baggage and flexible changes with a valid student ID."),
        ("Weekend", "Weekend Escapes", "Short-haul deals from Lahore, Karachi and Islamabad every Friday."),
    ],
    "images": ["offer_saver", "offer_family", "offer_student", "offer_weekend"],
}

CLASS_CARDS = {
    "title": "Travel classes", "subtitle": "Choose the comfort that suits your journey.", "columns": 4,
    "cards": [
        ("Class 1", "Economy", "Comfortable seat<br>Complimentary snack<br>Personal entertainment screen"),
        ("Class 2", "Premium Economy", "Extra legroom<br>Priority boarding<br>Upgraded meal service"),
        ("Class 3", "Business", "Wide seat, rows 1-2<br>Lounge access<br>Three-course dining"),
        ("Class 4", "First", "Private suite feel<br>Chauffeur transfer<br>Chef-designed menu"),
    ],
    "images": ["class_economy", "class_premium", "class_business", "class_first"],
}

ONBOARD = {
    "title": "Onboard experience", "subtitle": "Little details that make the hours fly by.", "columns": 4,
    "cards": [
        ("Dining", "Fresh Meals", "Regional menus prepared with fresh ingredients, including halal and vegetarian options."),
        ("Entertainment", "Skyward Screens", "Movies, music and live flight maps on every seat."),
        ("Connect", "Stay Connected", "Optional demo Wi-Fi so you can message loved ones from the clouds."),
        ("Comfort", "Rest Easy", "Blankets, pillows and eye masks on long-haul journeys."),
    ],
    "images": ["onboard_meals", "onboard_screens", "onboard_connect", "onboard_comfort"],
}

BAGGAGE = {
    "title": "Baggage", "subtitle": "Know before you pack.", "columns": 3,
    "cards": [
        ("Cabin", "Hand Baggage", "One cabin bag up to 7 kg plus a small personal item."),
        ("Checked", "Checked Baggage", "Economy 23 kg, Business 32 kg. Extra bags can be added at the airport."),
        ("Special", "Special Items", "Sports gear, musical instruments and mobility aids are welcome. Please tell us early."),
    ],
    "images": ["baggage_cabin", "baggage_checked", "baggage_special"],
}

AIRPORT_SERVICES = {
    "title": "Airport services", "subtitle": "Smooth journeys start on the ground.", "columns": 4,
    "cards": [
        ("Check-in", "Online Check-in", "Check in from home and skip the queue."),
        ("Lounge", "Skyward Lounges", "Quiet rooms, fresh food and fast Wi-Fi for Business and First guests."),
        ("Fast track", "Priority Lanes", "Quick security and boarding for eligible passengers."),
        ("Assistance", "Meet and Assist", "Friendly help for families, seniors and first-time flyers."),
    ],
    "images": ["airport_checkin", "airport_lounge", "airport_priority", "airport_assist"],
}

TIERS = {
    "title": "Skyward Privilege", "subtitle": "Our demo loyalty programme. Fly more, enjoy more.", "columns": 4,
    "cards": [
        ("Tier 1", "Blue", "Earn miles on every flight<br>Member-only offers"),
        ("Tier 2", "Silver", "Priority check-in<br>Extra 10 kg baggage"),
        ("Tier 3", "Gold", "Lounge access<br>Free seat selection"),
        ("Tier 4", "Platinum", "Guaranteed seat<br>Chauffeur transfer<br>Annual upgrade vouchers"),
    ],
    "images": ["tier_blue", "tier_silver", "tier_gold", "tier_platinum"],
}

FAQ = [
    ("Is Skyward Airways a real airline?",
     "No. This is an unofficial educational project. All flights, fares and offers are fictional demo data."),
    ("Do I pay real money?",
     "Never. Payments are simulated, so no card is charged and no real details are needed."),
    ("How do I book a flight?",
     "Search a route, press Book, pick your seats, enter passenger details, pay (demo) and download your e-ticket."),
    ("Can I cancel a booking?",
     "Yes. Open My Bookings and press Cancel. Seats are released and any demo payment is refunded."),
    ("Where can I try the admin side?",
     "Log in with the demo admin account shown on the Login page to see the dashboard, flights and reports."),
]


def card_html(tag, title, text, image_key):
    media = render_card_media(image_key, IMAGES[image_key], VIDEOS[image_key])
    return (f'<div class="sw-card">{media}'
            f'<div class="card-tag">{tag}</div>'
            f'<div class="card-title">{title}</div><div class="card-text">{text}</div></div>')


def section_header(title, subtitle="", anchor=""):
    anchor_html = f'<div id="{anchor}"></div>' if anchor else ""
    show_html(f'{anchor_html}<div class="section-title">{title}</div>'
              f'<div class="gold-line"></div><div class="section-sub">{subtitle}</div>')


def render_card_section(section):
    section_header(section["title"], section["subtitle"])
    cards = "".join(
        card_html(tag, title, text, image_key)
        for (tag, title, text), image_key in zip(section["cards"], section["images"])
    )
    show_html(f'<div class="sw-grid cols-{section["columns"]}">{cards}</div>')


def render_announcement():
    show_html(f'<div class="announce">✈ {DISCLAIMER}</div>')


def render_hero():
    # Video 1: plain HTML video, served from /app/static/ (enableStaticServing)
    show_html("""
    <div class="hero">
      <video autoplay muted loop playsinline src="/app/static/videos/hero-airplane.mp4"></video>
      <div class="hero-overlay"></div>
      <div class="hero-content">
        <div class="hero-kicker">SKYWARD AIRWAYS</div>
        <div class="hero-title">Journey beyond the ordinary</div>
        <div class="hero-text">Search the timetable, choose your seat and get your e-ticket in minutes on our fictional demo airline.</div>
        <div class="hero-actions">
          <a class="btn btn-gold" href="#quick-search">Book a Flight</a>
          <a class="btn btn-outline" href="#destinations">Explore Destinations</a>
        </div>
      </div>
    </div>
    """)


def start_search(origin, destination, day, passengers=1, travel_class="Economy"):
    # Save the search and open the Search Flights page
    st.session_state["search_prefill"] = {
        "origin": origin, "destination": destination, "date": str(day),
        "passengers": passengers, "class": travel_class,
    }
    go_to("Search Flights")


def render_quick_search():
    section_header("Where to next?", "Search our demo timetable.", "quick-search")
    with st.container(border=True):
        col1, col2, col3 = st.columns(3)
        origin = col1.selectbox("From", ORIGINS, format_func=airport_label, key="qs_from")
        destination = col2.selectbox("To", DESTINATIONS, format_func=airport_label, key="qs_to")
        day = col3.date_input("Date", date.today() + timedelta(days=7),
                              min_value=date.today(), key="qs_date")
        col4, col5, col6 = st.columns(3)
        passengers = col4.number_input("Passengers", 1, 6, 1, key="qs_pax")
        travel_class = col5.selectbox("Class", TRAVEL_CLASSES, key="qs_class")
        col6.markdown('<div class="btn-spacer"></div>', unsafe_allow_html=True)
        clicked = col6.button("Search flights", type="primary", key="qs_button")
    if clicked and origin == destination:
        st.error("Please choose two different airports.")
    elif clicked:
        start_search(origin, destination, day, int(passengers), travel_class)


def destination_card(place):
    return (f'<div class="sw-card"><div class="dest-banner">'
            f'{render_card_media(place["image"], IMAGES[place["image"]], VIDEOS[place["image"]])}'
            f'<span class="dest-code">{place["code"]}</span></div>'
            f'<div class="card-tag">{place["country"]}</div>'
            f'<div class="card-title">{place["city"]}</div>'
            f'<div class="card-text">{place["text"]}</div>'
            f'<div class="card-price">From {format_price(place["price"])} (demo fare)</div></div>')


def render_destinations():
    section_header("Popular destinations", "Six places our travellers love.", "destinations")
    for start in (0, 3):
        columns = st.columns(3)
        for column, place in zip(columns, POPULAR[start:start + 3]):
            with column:
                show_html(destination_card(place))
                if st.button(f"Search flights to {place['city']}", key=f"dest_{place['code']}"):
                    start_search("LHE", place["code"], date.today() + timedelta(days=7))


def render_travel_video():
    # Video 2: plays only while visible (JavaScript inside the iframe)
    section_header("Travel made beautiful", "Scroll and watch the world open up.")
    try:
        components.html(TRAVEL_VIDEO_HTML + CARD_HOVER_SCRIPT, height=520)
    except Exception:
        show_html(FALLBACK_VIDEO_HTML)  # plain autoplay video if the iframe fails


def render_faq():
    section_header("Help and FAQ", "Quick answers to common questions.")
    for question, answer in FAQ:
        with st.expander(question):
            st.write(answer)


def render_footer():
    show_html(f"""
    <div class="footer">
      <div class="footer-brand">Skyward Airways</div>
      <div class="card-text" style="color:var(--bg)">Plan | Book | Manage | Help | Privilege</div>
      <div class="footer-note">{DISCLAIMER}</div>
    </div>
    """)


def render():
    render_announcement()
    render_hero()
    render_quick_search()
    render_destinations()
    render_card_section(OFFERS)
    render_card_section(CLASS_CARDS)
    render_travel_video()
    render_card_section(ONBOARD)
    render_card_section(BAGGAGE)
    render_card_section(AIRPORT_SERVICES)
    render_card_section(TIERS)
    render_faq()
    render_footer()
