class PriorityQueue:
    def __init__(self):
        self.patients = []

    def add_patient(self):
        name = input("Enter Patient Name: ")
        priority = int(input("Enter Priority (1 = Highest): "))
        self.patients.append((priority, name))
        self.patients.sort()

        print("Patient added successfully.")

    def serve_patient(self):
        if len(self.patients) == 0:
            print("No patients available.")
        else:
            patient = self.patients.pop(0)
            print(f"Serving Patient: {patient[1]}")

    def search_patient(self):
        name = input("Enter Patient Name: ")

        for priority, patient in self.patients:
            if patient.lower() == name.lower():
                print("Patient Found")
                print("Name:", patient)
                print("Priority:", priority)
                return

        print("Patient not found.")

    def display_patients(self):
        if len(self.patients) == 0:
            print("No patients in queue.")
        else:
            print("\nWaiting Patients")
            for priority, patient in self.patients:
                print(f"Priority {priority} - {patient}")


hospital = PriorityQueue()

while True:
    print("\n===== Hospital Emergency Management =====")
    print("1. Add Patient")
    print("2. Serve Patient")
    print("3. Search Patient")
    print("4. Display Patients")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        hospital.add_patient()

    elif choice == "2":
        hospital.serve_patient()

    elif choice == "3":
        hospital.search_patient()

    elif choice == "4":
        hospital.display_patients()

    elif choice == "5":
        print("Program Closed.")
        break

    else:
        print("Invalid Choice.")