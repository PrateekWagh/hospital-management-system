from Hospital_System import HospitalManagementSystem
   # import your HMS class

# Initialize Hospital System
hms = HospitalManagementSystem()

# 1. Admit Patients
print("\n--- Adding Patients ---")
hms.add_patient(110, "Stephan", 35, "Bleeding", "high")
hms.add_patient(101, "Prateek", 26, "Fever", "medium")
hms.add_patient(102, "Alex", 23, "Headache", "low")
hms.add_patient(103, "Bob", 30, "Nerve Damage", "high")
hms.add_patient(104, "Claire", 40, "Heart Attack", "medium")

print(hms.patients_in_queue())


print("\nCurrent Waiting Queue (by urgency):")
for item in hms.patients_in_queue():
    print(f"Name: {item['Patient Name']}\nUrgency: {item['urgency']}\n")
#
# 2. Show Next & Last Patient in Queue
print("\nNext Patient in Queue:")
print(hms.next_patient_in_queue())

print("\nLast Patient in Queue:")
print(hms.last_patient_in_queue())
#
# 3. Discharge a Patient
print("\n--- Discharging First Patient ---")
hms.patient_discharge()
#
print("\nQueue After Discharge:")
print(hms.patients_in_queue())
#
# 4. Search a Patient (even if discharged)
print("\n--- Searching for Patient by Name ---")
print(hms.search_patient("Stephan"))  # discharged but still in records
print(hms.search_patient("Prateek"))  # still in queue
#
# 5. Update Patient Record
print("\n--- Updating Patient Record ---")
hms.update_patient_record(pid=104, pname="Claire", p_age=41, p_issue="Recovered from Heart Attack")
print(hms.patients_in_queue())
#
print("\nAll Patient Records (Permanent):")
print(hms.print_patients_record())

# 6. Count Patients Still Waiting
print("\nNumber of Patients Still in Queue:")
print(hms.patients_in_waiting_area.count_patients())
