names = ['민수', '지연', '현우']
math = [88, 95, 72]
science = [90, 85, 80]

for i, (name, m, s) in enumerate(zip(names, math, science), 1):
    print(f"{i}번 {name}: 수학 {m}점, 과학 {s}점")




            
