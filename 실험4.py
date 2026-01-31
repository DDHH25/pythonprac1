a = 0

odd_count = 0 

while True:
                a+=1
                if a%2==0:
                        continue
                else: 
                        print(a)
                        odd_count +=1
                if odd_count ==5:
                        print("홀수 5개 출력")
                        break
                if(a==9):
                        print("\n9에 도달") 
                
                