# ATM Simulation

# Default balance
balance = 5000000

# Step 1: Ask for PIN
pin = input("Enter your 4-digit PIN: ")

# Assume the correct PIN is "1234"
if pin == "1234":
    print("PIN accepted ✅")

    # Step 2: Ask for withdrawal amount
    withdrawal = int(input("Enter withdrawal amount: "))

    if withdrawal < balance:
        print("Approved ✅ Transaction successful.")
    elif withdrawal == balance:
        print("Approved ✅ You have withdrawn your entire balance.")
    else:
        print("Declined ❌ Insufficient funds.")

else:
    print("Wrong PIN ❌ Transaction canceled.")
