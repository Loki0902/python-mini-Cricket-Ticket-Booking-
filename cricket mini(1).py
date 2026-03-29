
import pywhatkit as pk
print("=========== CRICKET BOOKING SYSTEM ===========")

# ------------------ SIGNUP ------------------
name = input("Create user id: ")
password = input("Create password: ")

# ------------------ LOGIN ------------------
def login():
    while True:
        user = input("Username: ")
        pw = input("Password: ")
        if user == name and pw == password:
            print("✅ Login Successful\n")
            break
        else:
            print("❌ Invalid login. Try again\n")

login()

# ------------------ NEWS ------------------
def cricket_news():
    print("\n📰 LATEST CRICKET NEWS\n")
    news = [
        "1. IPL 2026 started with grand opening 🔥",
        "2. RCB looking strong this season 💪",
        "3. MS Dhoni may retire after IPL 😢",
        "4. Virat Kohli in top form 🏏",
        "5. Young players shining in IPL 🌟"
    ]
    for n in news:
        print(n)

# ------------------ PLAYER LIST ------------------
def player_list():
    print("\n👥 PLAYER LIST\n")
    teams = {
        "RCB": ["Virat Kohli", "Faf du Plessis", "Maxwell"],
        "CSK": ["MS Dhoni", "Ruturaj", "Jadeja"],
        "MI": ["Rohit Sharma", "Hardik Pandya", "Surya"],
        "SRH": ["Cummins", "Abhishek Sharma", "Markram"]
    }
    for team, players in teams.items():
        print(f"\n{team} Players:")
        for p in players:
            print("-", p)

# ------------------ MATCH LIST ------------------
def show_matches():
    print("\n🏏 Available Matches:")
    print("1. RCB vs SRH")
    print("2. MI vs KKR")
    print("3. CSK vs RR")

    choice = int(input("Select match: "))

    if choice == 1:
        return "RCB vs SRH", "Chinnaswamy Stadium", "7:30 PM"
    elif choice == 2:
        return "MI vs KKR", "Wankhede Stadium", "7:30 PM"
    elif choice == 3:
        return "CSK vs RR", "Chepauk Stadium", "7:30 PM"
    else:
        print("Invalid choice")
        return show_matches()

# ------------------ SEAT DATA ------------------
vip_seats = ["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10"]
premium_seats = ["B1","B2","B3","B4","B5","B6","B7","B8","B9","B10"]
standard_seats = ["C1","C2","C3","C4","C5","C6","C7","C8","C9","C10"]

# ------------------ SEAT BOOKING ------------------
def select_seats():
    global vip_seats, premium_seats, standard_seats

    print("\n🎟 Seat Categories:")
    print("1. VIP (₹2000)")
    print("2. Premium (₹1000)")
    print("3. Standard (₹500)")

    choice = int(input("Select category: "))

    if choice == 1:
        seats = vip_seats
        price = 2000
        seat_type = "VIP"
    elif choice == 2:
        seats = premium_seats
        price = 1000
        seat_type = "Premium"
    elif choice == 3:
        seats = standard_seats
        price = 500
        seat_type = "Standard"
    else:
        print("❌ Invalid choice")
        return select_seats()

    # Step 1: enter number of seats
    qty = int(input("\nEnter total number of seats: "))

    if qty > len(seats):
        print(f"❌ Only {len(seats)} seats available!")
        return select_seats()

# Step 2: show seats
    print(f"\nAvailable {seat_type} seats:", seats)

# Step 3: select seats
    selected = input(f"Select {qty} seats (comma separated): ").upper().split(",")

    if len(selected) != qty:
        print("❌ Select correct number of seats!")
        return select_seats()

    for s in selected:
        if s not in seats:
            print(f"❌ Seat {s} not available!")
            return select_seats()

# remove booked seats
    for s in selected:
        seats.remove(s)

    total = price * qty

    print("\n✅ Seats Booked:", selected)
    print("💰 Total Amount:", total)

    return seat_type, selected, total

# ------------------ USER DETAILS ------------------
def user_details():
    print("\nEnter Details:")
    name = input("Full Name: ")
    mobile = input("Mobile Number: ")
    city = input("City: ")
    return name, mobile, city

# ------------------ WHATSAPP ------------------
def send_ticket(name, mobile, match, stadium, time, seat_type, seats, total):
    msg = f"""
🎫 CRICKET TICKET CONFIRMED

Name: {name}
Match: {match}
Stadium: {stadium}
Time: {time}

Seat Type: {seat_type}
Seats: {seats}

Amount Paid: ₹{total}

Enjoy the match 🏏🔥
"""
    try:
        pk.sendwhatmsg_instantly("+91" + mobile, msg)
        print("📲 Ticket sent via WhatsApp")
    except:
        print("⚠ WhatsApp sending failed")

# ------------------ PAYMENT ------------------
def payment(total, name, mobile, match, stadium, time, seat_type, seats):
    print("\n💳 Payment Methods:")
    print("1. GPay")
    print("2. Cash on Delivery")

    choice = int(input("Select payment: "))

    if choice == 1:
        amt = int(input("Enter amount: "))
        if amt == total:
            print("✅ Payment Successful")
            send_ticket(name, mobile, match, stadium, time, seat_type, seats, total)
        else:
            print("❌ Wrong amount")

    elif choice == 2:
        print(" pay your Amount at Stadium And Receive your Tickets ")
        print("Total:", total)
        print("✅ Booking Confirmed")

    else:
        print("Invalid option")

# ------------------ MAIN MENU ------------------
def menu():
    while True:
        print("\n========== MAIN MENU ==========")
        print("1. View Cricket News")
        print("2. View Player List")
        print("3. Book Ticket")
        print("4. Exit")

        choice = int(input("Enter choice: "))

        if choice == 1:
            cricket_news()

        elif choice == 2:
            player_list()

        elif choice == 3:
            match, stadium, time_match = show_matches()
            seat_type, seats, total = select_seats()
            name1, mobile1, city = user_details()
            payment(total, name1, mobile1, match, stadium, time_match, seat_type, seats)

        elif choice == 4:
            print("👋 Thank you for using Cricket Booking System")
            break

        else:
            print("Invalid choice")

# ------------------ START ------------------
menu()
