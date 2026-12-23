"""Small helpers shared by all UI pages (so no code is repeated)."""
from html import escape
from datetime import datetime
from pathlib import Path

import plotly.express as px
import streamlit as st

from ui.styles import PALETTE

PIE_COLORS = [
    PALETTE["primary"], PALETTE["accent"], PALETTE["primary_dark"],
    PALETTE["muted"], PALETTE["primary_darkest"],
]
DATE_FORMAT = "%Y-%m-%d %H:%M"
DISCLAIMER = "Unofficial educational project, all flights and fares are fictional demo data."

AIRPORTS = {
    "LHE": "Lahore", "KHI": "Karachi", "ISB": "Islamabad", "DOH": "Doha",
    "DXB": "Dubai", "LHR": "London", "JFK": "New York", "NRT": "Tokyo",
    "BKK": "Bangkok", "LIS": "Lisbon", "CPT": "Cape Town",
}
ORIGINS = ["LHE", "KHI", "ISB", "DOH"]
DESTINATIONS = ["DXB", "LHR", "JFK", "NRT", "BKK", "LIS", "CPT", "DOH"]
TRAVEL_CLASSES = ["Economy", "Premium Economy", "Business", "First"]
STATUSES = ["On Time", "Delayed", "Cancelled"]
STATUS_STYLE = {
    "On Time": "ok", "Confirmed": "ok", "Paid": "ok",
    "Delayed": "warn", "Pending": "warn", "Refunded": "warn",
    "Cancelled": "bad",
}


def show_html(text):
    # Join the lines: Markdown breaks HTML blocks that contain blank lines
    one_line = " ".join(line.strip() for line in text.splitlines() if line.strip())
    st.markdown(one_line, unsafe_allow_html=True)


def render_card_media(key, poster, video):
    label = key.replace("_", " ")
    local_video = Path(__file__).resolve().parents[1] / "static" / "videos" / f"{key}.mp4"
    source = (
        f'<source src="{escape(video, quote=True)}" type="video/mp4">'
        if local_video.is_file() else ""
    )
    return (
        f'<video class="card-media sw-hover-video" muted loop playsinline '
        f'preload="metadata" poster="{escape(poster, quote=True)}" '
        f'aria-label="{escape(label, quote=True)}">'
        f'{source}'
        f'</video>'
    )


def init_state():
    defaults = {
        "user": None, "page": "Home", "selected_flight_id": None,
        "selected_seats": [], "booking_step": 1, "last_booking_id": None,
        "search_prefill": {},
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def go_to(page):
    st.session_state["page"] = page
    st.rerun()


def open_booking(flight_id, step=1, booking_id=None):
    # Start (or continue) the booking flow for one flight
    st.session_state["selected_flight_id"] = flight_id
    st.session_state["selected_seats"] = []
    st.session_state["booking_step"] = step
    st.session_state["last_booking_id"] = booking_id
    go_to("Book Flight")


def flash(message):
    # A message that survives one st.rerun()
    st.session_state["flash"] = message


def show_flash():
    message = st.session_state.pop("flash", None)
    if message:
        st.success(message)


def page_title(title, subtitle=""):
    show_html(f'<div class="page-title">{title}</div><div class="page-sub">{subtitle}</div>')


def format_price(amount):
    return f"PKR {amount:,.0f}"


def airport_label(code):
    return f"{code} - {AIRPORTS[code]}"


def flight_duration(departure, arrival):
    start = datetime.strptime(departure, DATE_FORMAT)
    end = datetime.strptime(arrival, DATE_FORMAT)
    minutes = int((end - start).total_seconds() // 60)
    return f"{minutes // 60}h {minutes % 60:02d}m"


def status_badge(status):
    style = STATUS_STYLE.get(status, "warn")
    return f'<span class="badge badge-{style}">{status}</span>'


def route_text(flight):
    if flight is None:
        return "Flight no longer available"
    return (f"{flight.origin_city} ({flight.origin}) → "
            f"{flight.destination_city} ({flight.destination})")


def booking_html(booking, flight):
    # Card used for bookings and e-tickets
    people = "<br>".join(
        f"{escape(p['name'])} ({p['age']}, {p['gender']}) - seat {p['seat']}"
        for p in booking.passengers)
    departure = flight.departure if flight is not None else "-"
    return (
        f'<div class="sw-card"><div class="card-tag">{booking.booking_id} '
        f'{status_badge(booking.status)}</div>'
        f'<div class="card-title">{route_text(flight)}</div>'
        f'<div class="card-text">Flight {booking.flight_id} | Departure: {departure}</div>'
        f'<div class="card-text">{people}</div>'
        f'<div class="card-price">Total: {format_price(booking.total_price)}</div></div>')


def draw_chart(df, title, kind="bar"):
    # First column = labels (x), second column = numbers (y)
    if df.empty:
        st.info(f"No data yet for: {title}")
        return
    x_col, y_col = df.columns[0], df.columns[1]
    if kind == "line":
        fig = px.line(df, x=x_col, y=y_col, title=title, markers=True,
                      color_discrete_sequence=[PALETTE["primary"]])
    elif kind == "pie":
        fig = px.pie(df, names=x_col, values=y_col, title=title,
                     color_discrete_sequence=PIE_COLORS)
    else:
        fig = px.bar(df, x=x_col, y=y_col, title=title,
                     color_discrete_sequence=[PALETTE["primary"]])
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor=PALETTE["card"])
    st.plotly_chart(fig)
