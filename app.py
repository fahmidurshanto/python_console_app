# app.py

def main():
    print("Welcome to my Python Console App!")
    
    # Get user input (input() returns a string)
    name = input("What is your name? ")
    age_str = input("How old are you? ")
    future_age_str = input("How old will you be in how many years? ")
    
    # Convert age input to an integer (good practice for numbers)
    try:
        age = int(age_str)
        future_age = int(future_age_str)
        print(f"\nHello, {name}!")
        print(f"You are {age} years old.")
        print(f"In another {future_age} years, you will be {age + future_age} years old!")
    except ValueError:
        print(f"\nError: Invalid input for age. Please enter a number.")

# This ensures the main function runs when you execute the script
if __name__ == "__main__":
    main()
