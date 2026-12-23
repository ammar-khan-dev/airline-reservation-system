"""Admin Dashboard: key numbers and charts."""
import streamlit as st

from services.report_service import ReportService
from ui.helpers import page_title, format_price, draw_chart


def show_metrics(stats):
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total flights", stats["total_flights"])
    col2.metric("Total passengers", stats["total_passengers"])
    col3.metric("Total bookings", stats["total_bookings"])
    col4.metric("Total revenue", format_price(stats["total_revenue"]))


def render():
    page_title("Admin Dashboard", "A quick look at how Skyward Airways is doing.")
    try:
        stats = ReportService.dashboard_stats()
        by_flight = ReportService.revenue_by_flight()
        by_day = ReportService.revenue_by_day()
        by_status = ReportService.bookings_by_status()
    except ValueError as error:
        st.error(str(error))
        return
    show_metrics(stats)
    left, right = st.columns(2)
    with left:
        draw_chart(by_flight, "Revenue by flight", "bar")
    with right:
        draw_chart(by_status, "Bookings by status", "pie")
    draw_chart(by_day, "Revenue by day", "line")
