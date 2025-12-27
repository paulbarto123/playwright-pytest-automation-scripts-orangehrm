# Function to read test data from a CSV file
def get_csv_data():
    import csv
    data = []
    with open("./test_data/data.csv", newline='') as file:
        reader = csv.reader(file)
        for row in reader:
            data.append(row)  # add each row to the list
    return data  # return all CSV data as a list

# Function to read test data from a JSON file
def get_json_data() -> list:
    import json
    with open("./test_data/data2.json") as file:
        json_data = json.load(file)  # load JSON into a Python list
    return[ (item["username"], item["password"]) for item in json_data ]  # return list of tuples