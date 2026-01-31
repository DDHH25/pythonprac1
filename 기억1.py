#print("hello")
#a=1.23
#print(type(a))
#b='I\'m hungry'
#print(b[:1])
#print(b[2:])
#number = 4.7777
#c= "I ate {0} apples, she ate {1} bananas" .format(number, 6)
#print(c)

#for z in [1,2,3]:
 #   print(z)
#nums = [1,2,3,4,5,6] for a in nums: if a% 2==0: print (f'{a}의 제곱은 {a**2}입니다.')
                    
data = "  Abcd:EFgH:  ijKL :mn  "

# 1. 양쪽 공백 제거
clean = data.strip()

# 2. ':' 기준으로 split
parts = clean.split(':')

# 3. 각 조각 공백 제거 + 소문자
result = []
for p in parts:
    result.append(p.strip().lower())

# 4. '-' 로 join
joined = "-".join(result)
print(joined)

# 5. 'efgh' 위치 find
print(joined.find('efgh'))

# 6. 'zz' 위치 find (없으므로 -1 나와야 함)
print(joined.find('zz'))

# 7. startswith 검사
print(joined.startswith('abcd'))

# 8. endswith 검사
print(joined.endswith('mn'))

# 9. replace 실행
print(joined.replace('ijkl', 'python'))

# 10. 'mn'의 위치 index
print(joined.index('mn'))


    





