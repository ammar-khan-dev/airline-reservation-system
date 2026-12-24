# Skyward Airways — Flight Reservation System

A full flight booking web app built with **Python, Streamlit and Object-Oriented Programming**. Passengers can search flights, pick seats on a visual seat map, pay through simulated payment methods and download a PDF e-ticket, while admins manage flights and view revenue reports with charts.

> University OOP lab project by **Muhammad Ammar Khan** — [github.com/ammar-khan-dev](https://github.com/ammar-khan-dev)


https://github.com/user-attachments/assets/ff8da8f0-a502-40fb-b38c-c46e6fb6888a


## Features

- **Home page** with hero/travel videos, quick flight search, destinations, offers and FAQs
- **Flight search** by origin, destination and date across seeded routes
- **4-step booking flow**: seat selection → passenger details → payment → e-ticket
- **Visual seat map** with available / selected / taken states and per-seat pricing
- **Simulated payments**: Card, Easypaisa, JazzCash and Cash
- **PDF e-tickets** generated with ReportLab
- **My Bookings**: view and cancel bookings (seats are released, payment refunded)
- **Authentication** with registration, login and hashed passwords
- **Admin panel**: dashboard stats, add/edit/delete flights, flight status control
- **Reports** with Pandas + Plotly charts (revenue by flight/day, bookings by status)

## OOP Design

- `models/` — `User` (abstract) with `Passenger` and `Admin` subclasses (inheritance, abstraction, polymorphism via `dashboard_options()`), plus `Flight`, `Booking` and `Payment`
- `services/` — `AuthService`, `FlightService`, `BookingService`, `PaymentService`, `ReportService` and JSON `storage`
- `ui/` — one Streamlit page module per screen (home, search, booking, my bookings, admin, reports)
- `utils/` — PDF ticket generator and input validators
- `data/` — JSON file storage (flights, users, bookings, payments)

## Tech Stack

Python · Streamlit · OOP · JSON · Pandas · Plotly · ReportLab

## Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Run from this folder so `data/` and `static/` paths resolve. Optional backend check:

```bash
python tests/quick_check.py
```

The home page plays videos from `static/videos/` (`hero-airplane.mp4`, `scroll-travel.mp4`); if a video file is missing the page still works without it.

## Demo Accounts

| Role | Email | Password |
| --- | --- | --- |
| Admin | admin@skyward.com | admin123 |
| Passenger | demo@example.com | demo1234 |

All data in this repository is demo/sample data. Payments are simulated — no real money moves.

## Screenshots

<!-- Add screenshots here: home, search, seat map, admin dashboard -->
**Home**

![Home](assets/screenshots/01-home.png)

**Flight search**

![Flight search](assets/screenshots/03-search.png)

**Search results**

![Search results](assets/screenshots/04-search-results.png)

**Seat selection**

![Seat selection](assets/screenshots/06-seat-map.png)

**My bookings**

![My bookings](assets/screenshots/08-my-bookings.png)

**Admin dashboard**

![Admin dashboard](assets/screenshots/09-admin-dashboard.png)
