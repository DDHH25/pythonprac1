names = ['민수', '지연', '현우']
math = [70, 85, 90]
english = [75, 60, 95]

for i, (n,m,e) in enumerate(zip(names, math, english),1):
    print(f"{i}번 {n}: 수학 {m}점, 영어 {e}점")
else: print("모든 학생의 점수를 출력했습니다.")    