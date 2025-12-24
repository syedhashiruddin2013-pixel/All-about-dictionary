test_dict={"codingal":2,"is":2,"best":2,"for":2,"coding":1}
k=2
result=0
for key in test_dict:
    if test_dict[key]==k:
        result=result+1
print("frequency of 2 is", result)