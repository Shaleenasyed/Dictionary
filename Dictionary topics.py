#example
'''d={'a':1,'b':2,(1,2):[1,2],5.5:6.5,3:'codegnan',"num":2}
print(d)


#empty dictionary
d1={}
d2=dict()
#single item dictionary
d3={"language":"python"}
print(type(d1),type(d2),type(d3))



#accessing values using keys
d={'a':1,'b':2,(1,2):[1,2],5.5:6.5,3:'codegnan',"num":2,'b':'z'}
print(d['a'])
#print(d['codegnan'])
print(d[1,2])
print(d['num'])
print(d['b']


#adding or updating the items
d={'language':'python','version':'3.13.5'}
d['language']='java'
d['level']='High level'
print(d)


#dictionary methods
1.keys()
2.values()
3.items()
4.pop(key)
5.popitem()
6.update()0
7.clear()

#keys() ,values(), items()
d={'language':'python','version':'3.13.5','level':'High level'}
keys=d.keys()
values=d.values()
items=d.items()
print(type(keys),type(values),type(items))
print(list(keys))
#print(list(keys[0]))
print(keys)
print(values)
print(items)


# pop(key), popitem()
d={'language':'python','version':'3.13.5','level':'High level'}
val=d.pop('level')
print(val)
item=d.popitem()
print(item)
print(d)'''

#update(), clear()
d1={'language':'python','version':'3.13.5'}
d2={'language':'java','level':'High level'}
d2.update(d1)
print(d1)
print(d2)




























