class PatientDetailsNode:
    def __init__(self, p_id=None, p_name=None, p_age=None, p_issue=None, urgency=None, next_ref=None):
        self.id = p_id
        self.name = p_name
        self.age = p_age
        self.issue = p_issue
        self.urgency = urgency
        self.next = next_ref


class PatientsRecordList:
    def __init__(self, start=None):
        self.start =  start
        self.last = self.start
        self.count = 0
    def is_empty(self):
        return self.start is None

    def add_patient(self, p_id, name, age, issue, urgency):
        n = PatientDetailsNode(p_id, name, age, issue, urgency)
        if not self.is_empty():
            self.last.next = n
            self.last = self.last.next

        else:
            self.start = n
            self.last = n
        self.count += 1


    def update_record(self, pid, pname, page, p_issue):
        if not self.is_empty():
            temp = self.start
            while temp:
                if temp.id == pid:
                    if pname:
                        temp.name = pname
                    if page:
                        temp.age = page
                    if p_issue:
                        temp.issue = p_issue
                    break
                temp = temp.next
            print("Record not found")
            return


    def print_record(self):
        if not self.is_empty():
            temp = self.start
            while temp:
                print(f"Patient ID: {temp.id}\nPatient Name: {temp.name}\nPatient Age: {temp.age}\nPatient Issue: "
                      f"{temp.issue}\n")
                temp = temp.next
        else:
            print("No records found!")

