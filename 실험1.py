
s = "Life is too short, You need Python"
print(len(s))
print(s[3])
print(s[-1])

print(s[:4])
print(s[s.find('Y'):])

apples = 5
days = "three"
print("I ate %d apples. So I was sick for %s days."%(apples, days))
print("I ate %d%% apples. So I was sick for %s days."%(apples, days))

name = "홍길동"
age = 30
d = {"name": "홍길동", "age": 30}
print("나의 이름은 {0}입니다. 나이는 {1}입니다.".format(name,age))
print(f'나의 이름은 {d["name"]}입니다. 나이는 {d["age"]}입니다.')

s = "banana bread"
print(s.find('b'))
print(s.find('z'))
print(s.index('n'))

s = "  apple:Banana:cherry:date  "
w=s.strip().lower()
t=w.split(":")
print(t)
print(w.startswith("banana"))
print(w.endswith("date"))
print(w.replace("cherry","kiwi"))

word = "abcd"
print(",".join(word))

ch1="PyThOn"
print(ch1.lower())
ch2="python"
print(ch2.upper())

data = "   Apple:Banana:Cherry:Date   "
ch3=data.strip().lower()
chart=data.split(":")
print(chart)
print(ch3.startswith("apple")), print(ch3.endswith("date"))

apples = 7
days = "five"
name = "홍길동"
age = 30
d = {"name": "홍길동", "age": 30}
print("I eat %d apples."%apples)
print("I ate {0} apples. So I was sick for {1} days.".format(apples, days))
print(f"나의 이름은 {name} 입니다. 나이는 {age} 입니다.")
print(f"나의 이름은 {d["name"]}입니다. 나이는 {d["age"]}입니다.")
print("I eat %d%% apples."%apples)

s = "  banana bread  "
t=s.strip()
print(t.find('b'))
print(t.find('z'))
print(t.index('n'))
print(t.replace("banna","apple"))
print(t.replace("banna","apple").startswith("apple"))



