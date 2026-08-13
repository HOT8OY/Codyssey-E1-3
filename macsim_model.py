class MacSimModel:
    def mode_one():
        print("""\n#----------------------------------------
# [1] 필터 입력
#---------------------------------------""")
        print("필터 A (각 줄에 3개의 숫자를 공백으로 구분해 입력하세요.)")
        filter_a = []
        for i in range(1,4):
            filter_a.append(MacSimModel.to_list(i))
        print("\n")
        for i in range(0, len(filter_a)):
            print(filter_a[i])

        print("\n필터 B (각 줄에 3개의 숫자를 공백으로 구분해 입력하세요.)")
        filter_b = []
        for i in range(1,4):
            filter_b.append(MacSimModel.to_list(i))
        print("\n")
        for i in range(0, len(filter_b)):
            print(filter_b[i])

        print("""\n#---------------------------------------
# [2] 패턴 입력
#---------------------------------------
패턴 (각 줄에 3개의 숫자를 공백으로 구분해 입력하세요.)""")
        pattern = []
        for i in range(1,4):
            pattern.append(MacSimModel.to_list(i))
        print("\n")
        for i in range(0, len(pattern)):
            print(pattern[i])




        
    
# ================================ 도구 ================================
    @staticmethod
    def to_list(row):
        while True:
            a_str = input("\n")
            a_str = a_str.split(" ")
            del a_str[4:]   # 4개 이상은 삭제
            # 입력 검증
            if len(a_str) == 3:
                try:
                    a_int = []
                    for i in a_str: # list에서 하나씩 빼서 인트로 변환 후 다른 list에 넣기
                        j = int(i)
                        a_int.append(j)
                    print(f"{row}열 : {a_int} 입력됨.")
                    return a_int
                except ValueError:
                    print("⚠️ 숫자만 넣어주세요.")
                    continue
            else:
                print("⚠️ '공백'을 구분자로 사용하여 숫자 3개만 넣어주세요.")
                continue

        
        


        
