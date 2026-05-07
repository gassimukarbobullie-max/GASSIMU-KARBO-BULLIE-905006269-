# Clinic Queue Management System

# Function 1: To add a patient to the list
def register_patient(queue):
    name = input("Enter patient name: ")
    queue.append(name)
    print(f"Success! {name} added to the queue.")

# Function 2: To serve (remove) the next patient in line
def serve_patient(queue):
    if len(queue) > 1:
        # Removes the first person in the list (FIFO)
        served = queue.pop(0)
        print(f"--- NOW SERVING: {served} ---")
    else:
        print("The queue is empty! No patients to serve.")


# Main Program Loop
def main():
    patient_queue = []

    while True:
        print("\n---Clinic Queue Management System ---")
        print("1. Register New Patient")
        print("2. Serve Next Patient")
        print("3. View Current Queue")
        print("4. Exit")

        choice = input("Select an option (1-4): ")

        if choice == '1':
            register_patient(patient_queue)
        elif choice == '2':
            serve_patient(patient_queue)
        elif choice == '3':
            print(f"Current Queue: {patient_queue}")
            print(f"Total Waiting: {len(patient_queue)}")
        elif choice == '4':
            print("Closing system. Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

# Run the program
main()