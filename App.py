# Movie Ticket Booking Website 
# Run: python -m streamlit run app.py

import streamlit as st

# --------------- 1. VARIABLES AND DATA TYPES --------------

site_name = "My Movie Tickets"        # str
weekend_extra = 50                    # int (extra Rs per seat)
fee_percent = 2.5                    # float (booking fee)
booking_done = False                  # bool


# --------------- 2. DICTIONARY, TUPLE, SET ----------------
# Dictionary: movie nmae -> details

movies = {
    "sky Riders": {"language": "Hindi", "min_age": 0, "price": 200},
    "Sairat": {"language": "Marathi", "min_age": 0, "price": 150},
    "Avengers":{"language": "English", "min_age": 18, "price": 250}
}

# Tuple: fixed value that do not changes 
days = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
weekend = {"Saturday", "Sunday"}
show_times = ("10.00 AM", "2.00 PM", "6.00 PM", "9:30 PM")

# set: unique values
weekend = {"Saturday", "Sunday"}
all_seats = {"A1", "A2", "A3", "A4", "A5",
             "B1", "B2", "B3", "B4", "B5",
             "C1", "C2", "C3", "C4", "C5",}

# Streamlit runs this file again after every click.
# session_state rembers the booked seats between runs.
if "Booked" not in st.session_state:
    st.session_state["booked"] = {}
booked = st.session_state["booked"]

# -------------------- 3. INPUT ----------------

st.title("🎬" + site_name )

movie_name = st.selectbox("select movie", list(movies.keys()))
movie = movies[movie_name]
st.write(f"Language: {movie['language']} | Price: Rs {movie['price']} per seat")

day = st.selectbox("Select day", days)
time = st.selectbox("Select show time", show_times)


# Tuple as a dictionary key: every show has its own based seats

show = (movie_name, day, time)
booked_seats = booked.get(show, set())
seat_box = st.empty()      # free seats are shown here (see the end)

name_text = st.text_input("Your name")
age_text = st.text_input("Your age")
phone_text = st.text_input("Mobile number (10 digits)")
seat_text = st.text_input("Seats (example: A1, A2)")
coupon_text = st.text_input("Coupon code (optional, try MOVIE10)")

# ---------------- 4. STRING FUNCTIONS ----------------
name = name_text.strip().title()
age_text = age_text.strip()
phone = phone_text.strip()
coupon = coupon_text.strip().upper()

# "a1, a2" -> ["A1", "A2"]
seat_list = seat_text.upper().replace(" ", "").split(" ,")   # list
seat_set = set(seat_list)                                    # set

# ----------------- 5. CONDITIONS ----------------

if st.button("Book Ticket"):
    if name == "":
        st.error("Please enter your name.")
    elif not (age_text.isascii() and age_text.isdigit()):
        st.error("Age must be a number.")
    elif not (phone.isascii() and phone.isdigit() and len(phone) == 10):
        st.error("Mobile number must have 10 digits.")
    elif seat_text.strip() == "":
        st.error("Please enter at least one seat.")
    elif len(seat_list) != len(seat_set):
        st.error("You entered the same seat two times.")
    elif not seat_set.issubset(all_seats):
        st.error("Wrong seat number. Use A1-A5, B1-B5 or C1-C5.")
    elif seat_set & booked_seats:
        st.error("Already booked: " + ", ".join(sorted(seat_set & booked_seats)))
    else:
        age = int(age_text)

        if age < movie["min_age"]:
            st.error("This movie is only for age 18 and above.")
        else:
            seat_price = movie["price"]
            if day in weekend:
                seat_price += weekend_extra

            total = seat_price * len(seat_list)

            discount = 0
            if coupon == "MOVIE10":
                if len(seat_list) >= 2:
                    discount = total * 10 / 100
                else:
                    st.warning("MOVIE10 needs at least 2 seats.")
            elif coupon != "":
                st.warning("Invalid coupon code.")

            fee = (total - discount) * fee_percent / 100
            final_amount = total - discount + fee

            booked_seats = booked_seats | seat_set
            booked[show] = booked_seats
            booking_done = True

if booking_done:
    st.success("Ticket booked!")
    st.subheader("🎟️ Your Ticket") 
    st.write("Name:", name)
    st.write("Mobile:", "*******" + phone[-4:])
    st.write("Movie:", movie_name)
    st.write("show:", day + ", " + time)
    st.write("Seats:", ", ".join(seat_list))
    st.write(f"Ticket price: Rs {total:.2f}")
    st.write(f"Discount: RS {discount:.2f}")
    st.write(f"Booking fee: RS {fee:.2f}")
    st.write(f"### Total: Rs {final_amount:.2f}")

# ----------------- 7. FREE SEATS (Set difference) --------------

free_seats = sorted(all_seats - booked_seats)
if len(free_seats) == 0:
    seat_box.error("House full!")
else:
    seat_box.info("Free seats: " + ", ".join(free_seats))