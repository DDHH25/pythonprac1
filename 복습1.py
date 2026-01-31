name = "홍길동"
age = 30
d = {"name": "홍길동", "age": 30}
apples = 3
days = "two"

line1 = "I eat %d apples." % apples
line2 = "I ate {0} apples. So I was sick for {1} days.".format(apples, days)
line3 = f'나의 이름은 {d["name"]}입니다. 나이는 {d["age"]}입니다.'
line4 = "I eat %d%% apples." % apples

print(line1 + "\n" + line2 + "\n" + line3 + "\n" + line4)


