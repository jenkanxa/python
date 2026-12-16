[{"hi": "sanjeev"}, {"rollno": "1", "name": "kunal ", "age": "23"}, {"rollno": "25", "name": "mohit", "age": "22"}, {"rollno": "1", "name": "dfsd", "age": "34"}]

import json

def fetch():
    file = open('db.bat','r+')
    data =  json.load(file)
    file.close()
    if data:
        return data
    else:
        return []
    
def store(record):
    data = fetch()
    file = open('db.bat','w+')
    # print(record)
    # print(data,type(data))
    data.append(record)
    json.dump(data,file)
    file.close() 