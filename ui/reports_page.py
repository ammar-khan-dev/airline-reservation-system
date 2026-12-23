"""Reports page: Pandas tables and Plotly revenue charts."""
import streamlit as st

from services.report_service import ReportService
from ui.helpers import page_title, draw_chart


def show_bookings_tab(df):
    if df.empty:
        st.info("No bookings yet.")
        return
    if "status" in df.columns:
        choice = st.selectbox("Filter by status", ["All"] + sorted(df["status"].unique()))
        if choice != "All":
            df = df[df["status"] == choice]
    st.dataframe(df)
    st.download_button("Download CSV", df.to_csv(index=False), "bookings_report.csv", "text/csv")


def show_revenue_tab(df, title, kind):
    draw_chart(df, title, kind)
    if not df.empty:
        st.dataframe(df)


def render():
    page_title("Reports", "Tables and charts built with Pandas and Plotly.")
    try:
        bookings = ReportService.bookings_dataframe()
        by_flight = ReportService.revenue_by_flight()
        by_day = ReportService.revenue_by_day()
    except ValueError as error:
        st.error(str(error))
        return
    tab1, tab2, tab3 = st.tabs(["All bookings", "Revenue by flight", "Revenue by day"])
    with tab1:
        show_bookings_tab(bookings)
    with tab2:
        show_revenue_tab(by_flight, "Revenue by flight", "bar")
    with tab3:
        show_revenue_tab(by_day, "Revenue by day", "line")
