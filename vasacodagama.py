dict={"name":"akineni","name1":"arjun",'name3':'buvana'}
dict['name4']='swetha'
dict.update({"name1":"arjun"})
dict.clear()
print (dict)
dict1={"name":"akineni","name1":"arjun",'name3':'buvana'}
dict1['name4']='swetha'
a=dict1.copy()
print(a)
a.pop('name')
a.popitem()
a.keys()
print(a)
a.values()
print(a)
a.items()
print(a)
a.get('name2')
print(a)
for i in a :
    print(i)
for i in a:
    print(a[i])
for i,j in a.items():
    print(i,j)
