theatre_capacity = 350
tickets_sold = 0
total_bookings = 0
rejected_bookings = 0

while True:
    remaining_seats = theatre_capacity - tickets_sold
    
    # Stop if theatre is full
    if remaining_seats == 0:
        print("Theatre is full.")
        break
    
    n = int(input("Enter number of tickets (0 to exit): "))
    
    # Exit condition
    if n == 0:
        break
    
    # Validate ticket count
    if n < 1 or n > 15:
        print("BOOKING REJECTED - Invalid number of tickets")
        rejected_bookings += 1
        continue
    
    if n > remaining_seats:
        print("BOOKING REJECTED - Not enough seats")
        rejected_bookings += 1
        continue
    
    ages = []
    valid = True
    
    # Collect and check ages
    for i in range(n):
        age = int(input(f"Enter age for person {i+1}: "))
        
        if age < 12:
            valid = False
            continue  # skip checking further logic for this age
        
        ages.append(age)
    
    # Final validation
    if not valid:
        print("BOOKING REJECTED - Age restriction")
        rejected_bookings += 1
        continue
    
    # Booking successful
    tickets_sold += n
    total_bookings += 1
    print(f"BOOKING CONFIRMED - {n} tickets")

# Final report
print(f"Final Report:Total Bookings: {total_bookings}, Total Tickets Sold: {tickets_sold}, Rejected Bookings: {rejected_bookings}, Remaining Seats: {theatre_capacity - tickets_sold}")