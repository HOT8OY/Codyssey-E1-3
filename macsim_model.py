class MacSimModel:
    def mode_one():
        print("""\n#----------------------------------------
# [1] 필터 입력
#---------------------------------------""")
        print("필터 A (3줄 입력, 공백 구분)")
        a1_int = MacSimModel.to_list(1)
        a2_int = MacSimModel.to_list(2)
        a3_int = MacSimModel.o_list(3)
        filter_a = [a1_int, a2_int, a3_int]
        print(filter_a)

        print("\n필터 B (3줄 입력, 공백 구분)")
        b1_int = MacSimModel.to_list(1)
        b2_int = MacSimModel.to_list(2)
        b3_int = MacSimModel.o_list(3)
        filter_b = [b1_int, b2_int, b3_int]
        print(filter_b)

        print("""\n#---------------------------------------
# [2] 패턴 입력
#---------------------------------------
패턴 (3줄 입력, 공백 구분)""")
        


        
    
# ================================ 도구 ================================
    @staticmethod
    def to_list(row):
        while True:
            a_str = input()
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

        
        


        
