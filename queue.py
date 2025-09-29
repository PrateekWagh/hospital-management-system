from collections import deque

urgency_table = {"high": 3, "medium": 2, "low": 1}

# Creating a Queue class to store temporary records of patients coming in and going out.
class Queue:
    def __init__(self):
        self.dq = deque()

    def is_empty(self):
        return len(self.dq) == 0

    def insert_patient_record(self, p_id, p_name, p_age, p_issue, p_urgency):
        if not self.dq:
            self.dq.append({"ID": p_id,"Patient Name": p_name, "Age": p_age, "Issue" : p_issue, "urgency": p_urgency})
            return
        for i, already_patient in enumerate(self.dq):
                if urgency_table[already_patient['urgency']] < urgency_table[p_urgency]:
                    self.dq.insert(i, {"ID": p_id,"Patient Name": p_name, "Age": p_age, "Issue" : p_issue, "urgency": p_urgency})
                    return
        self.dq.append({"ID": p_id,"Patient Name": p_name, "Age": p_age, "Issue" : p_issue, "urgency": p_urgency})

    def delete_patient_record(self):
        if not self.is_empty():
            temp = self.dq[0]
            self.dq.popleft()
            print(f"Deleted record: {temp}")
        else:
            print("Nothing to delete!")
    def count_patients(self):
        return len(self.dq)

    def next_patient(self):
        if not self.is_empty():
            return self.dq[0]
        else:
            return "No patients left!"
    def last_patient(self):
        if not self.is_empty():
            return self.dq[-1]
        else:
            return "No patients left!"

    def print_record(self):
        if not self.is_empty():
            return self.dq
        else:
            return "No records found!"






