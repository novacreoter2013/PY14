def shutdown(choice):
    if choice == "Yes":
        print("Shutting down")
    elif choice == "no":
        print("Abort shut down")
    else:
        print("Sorry")

user_input = input("Do you want to shut down? (Yes/no): ")

print("Warning: Some windows are open. Are you sure that you want to shut down?")

user_input = input("Enter 'Yes' to shut down or 'no' to abort: ")

shutdown(user_input)

