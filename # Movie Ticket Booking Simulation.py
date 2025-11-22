# Movie Ticket Booking Simulation

# Nested dictionary: movie → showtimes → price
movies = {
    "ጥቁር አደይ": {"1:00 PM": 150, "4:00 PM": 200, "7:00 PM": 250},
    "ሎሌ": {"12:30 PM": 120, "5:00 PM": 180},
    "400 ፍቅር": {"2:00 PM": 100, "6:00 PM": 150},
    "ዘማች": {"4:00 PM": 100, "8:00 PM": 150}
}

total_bookings = 0
total_cost = 0

print("Welcome to the Movie Ticket Booking System!\n")

while True:
    # Show available movies
    print("Available Movies:")
    for index, movie in enumerate(movies.keys(), start=1):
        print(f"{index}. {movie}")
    
    # User selects movie
    choice = int(input("\nSelect a movie by number: "))
    movie_names = list(movies.keys())
    
    if choice < 1 or choice > len(movie_names):
        print("Invalid choice. Try again.\n")
        continue
    
    selected_movie = movie_names[choice - 1]
    print(f"\n You selected: {selected_movie}")
    
    # Show showtimes for selected movie
    print("\n Available showtimes & prices:")
    showtimes = movies[selected_movie]
    for time, price in showtimes.items():
        print(f"{time} → {price} ETB")
    
    # Choose showtime
    time_choice = input("\nEnter showtime exactly as shown: ")
    if time_choice not in showtimes:
        print("Invalid showtime. Booking failed.\n")
        continue
    
    # Number of tickets
    tickets = int(input("How many tickets do you want? "))
    cost = showtimes[time_choice] * tickets
    
    total_bookings += tickets
    total_cost += cost
    
    print(f"\nPrice for {tickets} ticket(s): {cost} ETB")
    
    # Ask if user wants to book again
    another = input("\nDo you want to book another movie? (yes/no): ").lower()
    if another != "yes":
        break

# Final summary
print("\n==============================")
print("Booking Summary")
print(f"Total Tickets Booked: {total_bookings}")
print(f"Total Amount to Pay: {total_cost} ETB")
print("Thank you for using our system!")
print("==============================")
