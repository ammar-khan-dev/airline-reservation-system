from io import BytesIO

from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

MAROON = HexColor("#5E0B33")
GOLD = HexColor("#B8975A")
PAGE_WIDTH, PAGE_HEIGHT = A4


def get_class_name(seat):
    row = int(seat[:-1])
    if row <= 2:
        return "Business"
    return "Economy"


def draw_header(pdf, booking):
    pdf.setFillColor(MAROON)
    pdf.rect(0, PAGE_HEIGHT - 100, PAGE_WIDTH, 100, fill=1, stroke=0)
    pdf.setFillColor(white)
    pdf.setFont("Times-Bold", 28)
    pdf.drawString(40, PAGE_HEIGHT - 55, "SKYWARD AIRWAYS")
    pdf.setFillColor(GOLD)
    pdf.setFont("Helvetica", 12)
    pdf.drawString(40, PAGE_HEIGHT - 78, "E-TICKET / BOARDING CONFIRMATION")
    pdf.setFillColor(white)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawRightString(PAGE_WIDTH - 40, PAGE_HEIGHT - 55, "Booking: " + booking.booking_id)
    pdf.drawRightString(PAGE_WIDTH - 40, PAGE_HEIGHT - 78, "Status: " + booking.status)


def draw_row(pdf, label, value, y):
    pdf.setFillColor(GOLD)
    pdf.setFont("Helvetica-Bold", 11)
    pdf.drawString(40, y, label)
    pdf.setFillColor(black)
    pdf.setFont("Helvetica", 11)
    pdf.drawString(150, y, value)


def draw_flight_info(pdf, flight):
    y = PAGE_HEIGHT - 150
    pdf.setFillColor(MAROON)
    pdf.setFont("Times-Bold", 30)
    pdf.drawString(40, y, flight.origin + "  to  " + flight.destination)
    pdf.setFont("Times-Roman", 14)
    pdf.drawString(40, y - 22, flight.origin_city + " to " + flight.destination_city)

    y = y - 60
    draw_row(pdf, "Flight", flight.flight_id, y)
    draw_row(pdf, "Departure", flight.departure, y - 22)
    draw_row(pdf, "Arrival", flight.arrival, y - 44)
    draw_row(pdf, "Flight status", flight.status, y - 66)
    return y - 110


def draw_passengers(pdf, booking, flight, y):
    pdf.setFillColor(MAROON)
    pdf.setFont("Times-Bold", 16)
    pdf.drawString(40, y, "Passengers")
    y = y - 25

    # Table heading
    pdf.setFont("Helvetica-Bold", 10)
    pdf.drawString(40, y, "NAME")
    pdf.drawString(230, y, "AGE")
    pdf.drawString(280, y, "GENDER")
    pdf.drawString(350, y, "SEAT")
    pdf.drawString(400, y, "CLASS")
    pdf.drawRightString(PAGE_WIDTH - 40, y, "PRICE (PKR)")
    pdf.setStrokeColor(GOLD)
    pdf.line(40, y - 5, PAGE_WIDTH - 40, y - 5)
    y = y - 25

    pdf.setFillColor(black)
    pdf.setFont("Helvetica", 10)
    for p in booking.passengers:
        if y < 120:                    # start a new page if the page is full
            pdf.showPage()
            y = PAGE_HEIGHT - 60
            pdf.setFillColor(black)
            pdf.setFont("Helvetica", 10)
        pdf.drawString(40, y, p["name"])
        pdf.drawString(230, y, str(p["age"]))
        pdf.drawString(280, y, p["gender"])
        pdf.drawString(350, y, p["seat"])
        pdf.drawString(400, y, get_class_name(p["seat"]))
        price = flight.seat_price(p["seat"])
        pdf.drawRightString(PAGE_WIDTH - 40, y, "{:,.0f}".format(price))
        y = y - 20
    return y


def draw_total_and_footer(pdf, booking, y):
    pdf.setStrokeColor(GOLD)
    pdf.line(40, y, PAGE_WIDTH - 40, y)
    pdf.setFillColor(MAROON)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawRightString(PAGE_WIDTH - 40, y - 22, "Total: PKR {:,.0f}".format(booking.total_price))
    pdf.setFillColor(GOLD)
    pdf.setFont("Helvetica-Oblique", 9)
    pdf.drawCentredString(PAGE_WIDTH / 2, 40,
                          "Fictional airline. Simulated ticket for a university project.")


def generate_ticket_pdf(booking, flight):
    # Draw the ticket in memory and return the PDF as bytes
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    draw_header(pdf, booking)
    y = draw_flight_info(pdf, flight)
    y = draw_passengers(pdf, booking, flight, y)
    draw_total_and_footer(pdf, booking, y)
    pdf.save()
    return buffer.getvalue()
