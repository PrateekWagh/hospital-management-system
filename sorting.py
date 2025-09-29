urgency_table = {"Low": 1, "Medium": 2, "High": 3, "Critical": 4}
def merged(arr1, arr2):
    i = j = 0
    output = []
    while i < len(arr1) and j < len(arr2):
        if urgency_table[arr1[i]["urgency"]] > urgency_table[arr2[j]["urgency"]]:
            output.append(arr1[i])
            i += 1
        else:
            output.append(arr2[j])
            j += 1
    while i < len(arr1):
        output.append(arr1[i])
        i+=1
    while j < len(arr2):
        output.append(arr2[j])
        j+=1
    return output

def merge_sort(patients_list):
    if len(patients_list) == 1:
        return patients_list


    mid = len(patients_list) // 2
    left = merge_sort(patients_list[:mid])
    right = merge_sort(patients_list[mid:])

    return merged(left, right)



patients = [
  {"id": 101, "name": "Prateek", "age": 26, "issue": "Fever", "urgency": "Low"},
  {"id": 102, "name": "Alex", "age": 23, "issue": "Headache", "urgency": "High"},
  {"id": 103, "name": "Bob", "age": 30, "issue": "Nerve Damage", "urgency": "Critical"},
  {"id": 104, "name": "John", "age": 28, "issue": "Migraine", "urgency": "Medium"}
]

result = merge_sort(patients)
for item in result:
    print(f"Patient ID: {item['id']}\nPatient Name: {item['name']}\nPatient Issue:{item['issue']}\nPatient Condition: {item['urgency']}\n\n")

