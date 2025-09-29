from queue import Queue
from hash_table import HospitalHashTable



class HospitalManagementSystem:
    def __init__(self):
        self.patients_in_waiting_area = Queue()
        self.patients_records = HospitalHashTable()
        self._next_id = 1


    def add_patient(self, p_id, p_name, p_age, p_issue, p_urgency):
        # Storing the record of incoming and outgoing patients in the hospital
        self.patients_in_waiting_area.insert_patient_record(p_id, p_name, p_age, p_issue, p_urgency)

        # Storing the records of all the patients ever visited
        self.patients_records.add_patient(p_id, p_name, p_age, p_issue, p_urgency)

    def next_patient_in_queue(self):
        return self.patients_in_waiting_area.next_patient()

    def last_patient_in_queue(self):
        return self.patients_in_waiting_area.last_patient()

    def patient_discharge(self):
        return self.patients_in_waiting_area.delete_patient_record()
    def patients_in_queue(self):                           # <-- All patients waiting in queue
        return self.patients_in_waiting_area.print_record()

    def search_patient(self, name):
        return self.patients_records.search_patient_record(name)


    def update_patient_record(self, pid=None, pname=None, p_age=None, p_issue=None):
        if pid not in self.patients_records.hospital_table:
            print("No such patient exist!")
        else:
            return self.patients_records.update_record(pid, pname, p_age, p_issue)
    def print_patients_record(self):                       # <-- All patients record stored in Linked List
        return self.patients_records.print_all_record()


