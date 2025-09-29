from linkedlist import PatientsRecordList
class HospitalHashTable:
    def __init__(self):
        self.hospital_table = {}
        self.patient_list = PatientsRecordList()
        self.search_result = []
    def add_patient(self, pid, pname, p_age, p_issue, p_urgency):
        self.patient_list.add_patient(pid, pname, p_age, p_issue, p_urgency)
        self.hospital_table[pid] = self.patient_list.last


    def search_patient_record(self, name):
        if not self.patient_list.is_empty():
            for pid in self.hospital_table:
                if self.hospital_table[pid].name == name:
                    self.search_result.append({"Name": self.hospital_table[pid].name, "Age": self.hospital_table[pid].
                                              age, "Issue": self.hospital_table[pid].issue})

            if len(self.search_result) == 0:
                return "No record for the name found"
            else:
                return self.search_result
        else:
            return "The record is empty!"

    def update_record(self, pid, pname, page, p_issue):
        return self.patient_list.update_record(pid, pname, page, p_issue)


    def print_all_record(self):
        return self.patient_list.print_record()