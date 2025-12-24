details={
    "std1":{
        "name":"hashir",
        "age":12
    },
    "std2":{
        "name":"raj",
        "age":14 
    },
    "std3":{
        "name":"hashir",
        "age":12
    }
    
}
result={}
for key,value in details.items():
    if value not in result.values():
        result[key]=value