# 🎬 Movie Ticket Booking Website

A simple movie ticket booking website made with Python and Streamlit.
I built this project to practise Python basics.

## Features

- Select a movie, day and show time
- See the free seats for each show
- Book one or more seats
- Stops double booking of the same seat
- Checks name, age, mobile number and seat numbers
- Age check for 18+ movies
- Extra charge of Rs 50 per seat on weekends
- Coupon `MOVIE10`: 10% off on 2 or more seats
- Shows the ticket with the full bill

## Screenshots

### Booking Form

![Booking form](booking-form.png)

### Booked Ticket

![Booked ticket with bill](ticket.png)

## Python Concepts Used

| Concept | Where it is used |
|---|---|
| Variables and data types | Site name, weekend charge, booking fee |
| Input and typecasting | Form values, `int(age_text)` |
| Operators | Bill calculation |
| String functions | `strip()`, `title()`, `upper()`, `split()`, `join()` |
| Dictionary | Movie details |
| Set | Booked seats and free seats |
| Tuple | Days and show times |
| List | Seats selected by the user |
| if-elif-else and nested if | Form checks, age check, coupon check |

## How to Run

1. Download the project:

   ```bash
   git clone https://github.com/yashdeshpandee/Movie-ticket.git
   cd Movie-ticket
   ```

2. Install Streamlit:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Start the website:

   ```bash
   python -m streamlit run app.py
   ```

4. Open `http://localhost:8501` in your browser.

## Example Bill

2 seats at Rs 150 each, on Sunday, with coupon `MOVIE10`:

| Item | Amount |
|---|---|
| Tickets: (150 + 50) x 2 | Rs 400.00 |
| Discount: 10% | - Rs 40.00 |
| Booking fee: 2.5% | + Rs 9.00 |
| **Total** | **Rs 369.00** |

## Limitations

- Bookings are lost when the page is refreshed
- No real payment

## Future Improvements

- Save bookings in a database
- Senior citizen discount
- Select seats by clicking on them

## Author

**Yash Deshpande**
GitHub: [yashdeshpandee](https://github.com/yashdeshpandee)