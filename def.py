try:
        f  = open("efe.txt", "x")
except:
    print('you have already .....')
    for i in range(20):
        with open("efe.txt", "a",encoding='utf-8') as f:
            f.write("ırmak"+'\n')

f = open("efe.txt", 'r', encoding='utf8')
print(f.read())
ary=[]
str='ırmak hamza hamza hamza hamza hamza hamza hamza hamza hamza hamza hamza hamza hamza hamza hamza hamza hamza hamza hamzaırmak ırmak ırmak ırmak ırmak ırmak ırmak'

newstr=str.split(' ')
for i in newstr:
    print(i.split('m'))

import re