def add_time(start, duration, day_of_week=False):
    # --- 1. Parse Start Time ---
    start_time, period = start.split()
    start_hour, start_min = map(int, start_time.split(':'))
    
    # --- 2. Parse Duration ---
    dur_hour, dur_min = map(int, duration.split(':'))

    # Convert start time to 24-hour format total minutes
    if period == "PM" and start_hour != 12:
        start_hour += 12
    elif period == "AM" and start_hour == 12:
        start_hour = 0
        
    total_start_minutes = (start_hour * 60) + start_min
    total_duration_minutes = (dur_hour * 60) + dur_min
    
    # --- 3. Calculate Final Time in Minutes ---
    total_final_minutes = total_start_minutes + total_duration_minutes
    
    # Get final components
    final_min = total_final_minutes % 60
    total_final_hours = total_final_minutes // 60
    final_hour_24 = total_final_hours % 24
    days_passed = total_final_hours // 24

    # --- 4. Convert back to 12-hour format ---
    final_period = "AM"
    if final_hour_24 >= 12:
        final_period = "PM"
    
    # Adjust 24h clock to 12h clock
    final_hour_12 = final_hour_24 % 12
    if final_hour_12 == 0:
        final_hour_12 = 12

    # --- 5. Format the Result String ---
    # Minutes must be zero-padded to two digits (e.g., :02)
    new_time = f"{final_hour_12}:{final_min:02d} {final_period}"

    # Handle Day of Week
    if day_of_week:
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        # Find starting index (case-insensitive)
        start_day_index = days.index(day_of_week.capitalize())
        # Calculate new day index
        final_day_index = (start_day_index + days_passed) % 7
        new_time += f", {days[final_day_index]}"

    # Handle "n days later" label
    if days_passed == 1:
        new_time += " (next day)"
    elif days_passed > 1:
        new_time += f" ({days_passed} days later)"

    return new_time