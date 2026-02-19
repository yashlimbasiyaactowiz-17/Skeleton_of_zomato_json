# data = {"Name": "Bhargav", "age": 25, "Hobbies": ["games", "music", 123, {"new": "code"}], "address": {"area": "paldi", "pincode": 380015, "landmarks": ['parimal garden', 'cg road']}}
import json
from datetime import datetime

input_data = input(r"Enter the file path or file name : ")
# json file path : "C:\\Users\\yash.limbasiya\\Downloads\\keyword_serach_data.json"
# file name is zomato

def load_json(input_data):
    with open(input_data,"r") as f:
        data =json.load(f)
        return data

def scaleton(raw_json):# main function
    blank_dict = dict()# new blank dict
    for k,v in raw_json.items():# cheack keys and values
        if isinstance(v, list): # check values of data list
            empty_list = list()
            for values in v: # for loop in list values
                if isinstance(values, dict):
                    empty_list.append(scaleton(values)) # apped in emty_list
                else:
                    empty_list.append(type(values).__name__)
                blank_dict[k] = empty_list # blank dict : [{key:values}]
        elif isinstance(v, dict):# check values of data list
            if isinstance(v, dict): # if dict
                blank_dict[k] = scaleton(v) # keys : values
        else:
            blank_dict[k] = type(v).__name__ #put that data type as a values
    return blank_dict

curent_time = datetime.today()

def convert_json_dump(result):# created a function to convert the extracted data into json format and save it to a file
    file_input_name = input(r"Enter the file new name that given to you: ")
    with open(f"{file_input_name}{curent_time.date()}.json", "w") as file:
        json.dump(result, file, indent=4)

raw_json = load_json(input_data)
result=scaleton(raw_json)
convert_json_dump(result)

