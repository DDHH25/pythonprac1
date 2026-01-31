a = [1, 2, 3, ['x', 'y', 'z']]
print(a[3][1])
print(a[:1])
a = [10, 20, 30]
a[2]=40
print(a)

a = [5, 10, 15, 20]
del a[1]
a.append(25)
print(a)

a = [3, 1, 4, 1, 5]
a.sort()
a.reverse()
a.count(1)
a.index(4)

a = [1, 4]
a.extend([7,8])
a.insert(1,3)
a.remove(7)
print(a.pop())
print(a)

a = [10, 20, 30, ['x', 'y', 'z']]
print(a[3][1])
print(a[:1])

a = [1, 3, 5, 7]

a[2]=4
del(a[1])
print(a)

a = [4, 1, 3, 1, 2]
a.sort()
a.reverse()
print(a.count(1))
print(a.index(3))
print(a.append(5))
print(a)

t1 = (10, 20, 30)
t2=1, 2, 3
print(t1[1])
print(t1[1:])

t1 = (1, 2, 3)
t2 = (4, 5)
t3=t1+t2
print(t3)
print(len(t3))

d = {1: "a", 2: "b", 3: "c"}

d[4]="d"
del d[1]
print(d)

info = {"name": "pey", "phone": "010-1111-2222"}
print(info.keys())
print(info.values())
print(info.items())
info.clear()
print(info)

student = {"name": "Dongha", "age": 17}

print("name" in student)
print("grade" in student)
print(student.get("grade", "No grade"))
print(student.get("age"))

c = {1: "i"}
c[2]="b"
c[3]="c"
del c[1]
print(c)

student = {"name": "Dongha", "age": 17}
print("name" in student)
print("grade" in student)
print(student.get("grade", "No grade"))
print(student.get("age"))
print(student.get("school","Unknown"))

s1= {1,2,3}
l1=list(s1)
print(l1.index(1))
t1=tuple(s1)
print(t1[0])

s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6}

print(s1&s2)
print(s1.intersection(s2))
print(s1.union(s2))
print(s1.difference(s2))

s = {1, 2, 3}
s.add(4)
s.update([5,6])
s.remove(2)
s.discard(10)

count_add=0
count_del=0
count_list=0



메뉴="""
1. Add
2. Del 
3. List
4. Quit

Enter number: """
number=0
while number!=4:
                 print(메뉴)
                 number = int(input())
                 if(number==1): 
                         print("Add 실행")
                         count_add+=1
                 elif(number==2):
                         print("Del 실행")
                         count_del+=1
                 elif(number==3):
                          print("List 실행")
                          count_list+=1
                 elif(number==4):
                            print("Add: %d번, Del: %d번, List: %d번"%(count_add,count_del,count_list))
                            print("프로그램 종료")
                 else:
                         print("잘못된 입력")
                         continue
                        
#coffee = 5 커피 1잔 가격은 300원 메뉴는 반복된다: 사용자가 돈을 입력한다 (money = int(input())) 입력이 0이면 "판매 종료" 출력하고 종료

coffee=5


메뉴="""
커피 하나 가격은 300원
Enter money: """

while(coffee!=0):
                print(메뉴)
                money=int(input())
                if money>=300:
                        coffee-=1
                        print("돈을 받았으니 커피 하나를 줍니다.")
                        print("남은 커피는 %d개입니다." %coffee)
                else: 
                        print("돈이 부족합니다.")
                        continue
                if coffee==0:
                        print("커피가 다 떨어졌습니다. 판매를 중지합니다.")
                        break







