import pandas as pd
import matplotlib.pyplot as plt
import os

# Dummy user database (replace with a real database in production)
users = {"user1": "pass123"}

# File to store expenses
EXPENSE_FILE = "expenses.xlsx"

def register():
    username = input("Enter a username: ")
    if username in users:
        print("Username already exists!")
        return False
    password = input("Enter a password: ")
    users[username] = password
    print("Registration successful!")
    return username

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username in users and users[username] == password:
        print("Login successful!")
        return username
    else:
        print("Invalid credentials!")
        return None

def load_expenses(username):
    if os.path.exists(EXPENSE_FILE):
        df = pd.read_excel(EXPENSE_FILE)
        return df[df["User"] == username]
    else:
        return pd.DataFrame(columns=["User", "Date", "Category", "Amount", "Payment Method", "Notes"])

def save_expenses(df):
    df.to_excel(EXPENSE_FILE, index=False)

def update_expenses(username, df):
    date = input("Enter date (e.g., YYYY-MM-DD): ")
    category = input("Enter category (e.g., Food, Transport): ")
    amount = float(input("Enter amount: "))
    payment_method = input("Enter payment method (e.g., Cash, Card): ")
    notes = input("Enter notes (optional): ") or "N/A"
    
    new_entry = pd.DataFrame({
        "User": [username],
        "Date": [date],
        "Category": [category],
        "Amount": [amount],
        "Payment Method": [payment_method],
        "Notes": [notes]
    })
    return pd.concat([df, new_entry], ignore_index=True)

def show_pie_chart(df):
    if df.empty:
        print("No expenses recorded yet!")
        return
    summary = df.groupby("Category")["Amount"].sum()
    plt.pie(summary, labels=summary.index, autopct="%1.1f%%")
    plt.title("Spending Patterns")
    plt.show()

def show_budget(df):
    if df.empty:
        print("No expenses recorded yet!")
        return
    total_spent = df["Amount"].sum()
    print(f"Total Spent: ${total_spent:.2f}")
    show_pie_chart(df)

def main():
    while True:
        choice = input("1. Login\n2. Signup\nChoose an option: ")
        if choice == "1":
            username = login()
        elif choice == "2":
            username = register()
        else:
            print("Invalid choice!")
            continue
        
        if not username:
            continue

        df = load_expenses(username)
        
        while True:
            update = input("Do you want to update your expenses? (yes/no): ").lower()
            if update == "yes":
                df = update_expenses(username, df)
                save_expenses(df)
                
                check_budget = input("Do you want to check your budget? (yes/no): ").lower()
                if check_budget == "yes":
                    show_budget(df)
                else:
                    print("Here’s your summary:")
                    show_pie_chart(df)
            else:
                check_budget = input("Do you want to check your budget? (yes/no): ").lower()
                if check_budget == "yes":
                    show_budget(df)
                else:
                    print("Here’s your summary:")
                    show_pie_chart(df)
            
            exit_choice = input("Do you want to exit? (yes/no): ").lower()
            if exit_choice == "yes":
                print("Goodbye!")
                return
            else:
                print("Returning to main menu...")

if __name__ == "__main__":
    main()