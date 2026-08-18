import time
import json

class MacSimModel:
    # ================================ MODE 1 ================================
    def mode_one():
        print("""\n#---------------------------------------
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

        print("""#---------------------------------------
# [3] MAC 결과
#---------------------------------------""")
        # MAC 연산
        result = {}
        result = MacSimModel.mac_result(filter_a, filter_b, pattern, 10)

        print(f"A 점수: {result['point_a']}")
        print(f"B 점수: {result['point_b']}")
        print(f"연산 시간(평균/10회): {result['mac_time_avg']:.3f} ms")
        print(f"mac 연산 횟수: {result['mac_cycle']}회")
        if result['evaluation'] == 'UNDECIDED':
            print("판정: 판정 불가 (|A-B| < 1e-9)")
        else : print(f"판정: 필터 {result['evaluation']}")
        input("\n메뉴로 돌아가시려면 Enter를 눌러주세요.")

    # ================================ MODE 2 ================================
    def mode_two():
        with open("data/data.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        print("""\n#---------------------------------------
# [1] 필터 로드
#---------------------------------------""")
        # size_5_filter = data["filters"]["size_5"]
        # print("✓ size_5  필터 로드 완료 (Cross, X)")
        # size_13_filter = data["filters"]["size_13"]
        # print("✓ size_13  필터 로드 완료 (Cross, X)")
        # size_25_filter = data["filters"]["size_25"]
        # print("✓ size_25  필터 로드 완료 (Cross, X)")
        # input("\n패턴 분석을 진행하시려면 Enter를 눌러주세요.")
        for filter_name in data["filters"]:
            print(f"✓ {filter_name}  필터 로드 완료 (Cross, X)")
        
        input("\n패턴 분석을 진행하시려면 Enter를 눌러주세요.")
        
        print("""\n#---------------------------------------
# [2] 패턴 분석 (라벨 정규화 적용)
#---------------------------------------""")

        test_count = {"Total_Count" : 0, "Pass_Count" : 0, "Fail_Count" : 0}
        fail_cases = []
        for pattern_size, pattern_data in data["patterns"].items():
            print(f"--- {pattern_size} ---")
            filter_name_temp = pattern_size.rsplit("_", 1)[0] # 오른쪽부터 1번째 '_'에서 분리
            result = {}
            result = MacSimModel.mac_result(
                data['filters'][f"{filter_name_temp}"]['cross'],
                data['filters'][f"{filter_name_temp}"]['x'],
                pattern_data["input"],
                )
            translated = MacSimModel.result_trans(result["evaluation"], pattern_data["expected"])
            print(f"Cross 점수: {result['point_a']}")
            print(f"X 점수: {result['point_b']}")
            print(f"판정: {translated['evaluation']} | expected: {translated['expectation']} | {translated['pass_fail']}")
            
            # 결과 요약을 위한 결과 저장
            test_count["Total_Count"] += 1
            if translated['pass_fail'] == "PASS":
                test_count["Pass_Count"] += 1
            elif translated['pass_fail'] == "FAIL (동점 규칙)":
                test_count["Fail_Count"] += 1
                fail_cases.append(f"- {pattern_size}: 동점(UNDECIDED) 처리 규칙에 따라 FAIL")
            else: # 혹시 다른 이유로 FAIL(오답)인 경우도 처리
                test_count["Fail_Count"] += 1
                fail_cases.append(f"- {pattern_size}: 오답으로 인해 FAIL")

        input("\n성능 분석을 진행하시려면 Enter를 눌러주세요.")

        print("""\n#---------------------------------------
# [3] 성능 분석 (평균/10회)
#---------------------------------------
크기       평균 시간(ms)    연산 횟수
-------------------------------------""")
        for pattern_size, pattern_data in data["patterns"].items():
            filter_name_temp = pattern_size.rsplit("_", 1)[0] # 오른쪽부터 1번째 '_'에서 분리
            result = {}
            result = MacSimModel.mac_result(
                data['filters'][f"{filter_name_temp}"]['cross'],
                data['filters'][f"{filter_name_temp}"]['x'],
                pattern_data["input"],
                10 # 10 회 돌려서 평균시간 받기
                )
            size = len(pattern_data["input"])

            print(f"{size} x {size}\t{result["mac_time_avg"]:.3f} \t {result["mac_cycle"]}")
        
        input("\n결과 요약을 보시려면 Enter를 눌러주세요.")

        print("""\n#---------------------------------------
# [4] 결과 요약
#---------------------------------------""")
        print(f"총 테스트 : {test_count['Total_Count']}개")
        print(f"통과 : {test_count['Pass_Count']}개")
        print(f"실패 : {test_count['Fail_Count']}개")
        if len(fail_cases) > 0:
            print("실패 케이스 :")
            for case in fail_cases:
                print(case)
        else :
            print("실패 케이스가 없습니다.")
        
        input("\ndata.json 분석이 끝났습니다.\n메뉴로 돌아가시려면 Enter를 눌러주세요.")



    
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

    @staticmethod
    def mac_result(fil_a,fil_b, pat, target_cycle=1):
        # 필터 A 점수 계산
        cycle = 1 # mac 연산 평균을 위한 target_cycle 만큼 계산
        total_time = 0
        while cycle <= target_cycle:
            start_time = time.perf_counter() # 측정 시작
            point_a = 0.0
            for i in range(0,len(fil_a)):
                for j in range(0,len(fil_a[i])):
                    point_a += fil_a[i][j] * pat[i][j]

            # 필터 B 점수 계산
            point_b = 0.0
            for i in range(0,len(fil_b)):
                for j in range(0,len(fil_b[i])):
                    point_b += fil_b[i][j] * pat[i][j]
            end_time = time.perf_counter()
            total_time += end_time - start_time
            cycle += 1
        
        # 연산 횟수
        mac_cycle = (len(fil_a) * len(fil_a[0]))
        # 시간 측정(초 단위로 측정되므로 *1000 으로 ms 단위로 변환)
        mac_time_avg = (total_time/target_cycle) * 1000
        # 판정
        if abs(point_a - point_b) < 1e-9 :
            evaluation = "UNDECIDED"
        elif point_a > point_b:
            evaluation = "A"
        else : evaluation = "B"

        # 딕셔너리 형태로 반환
        result = {
            "point_a" : point_a, "point_b" : point_b, "mac_time_avg" : mac_time_avg,
            "mac_cycle" : mac_cycle, "evaluation" : evaluation
            }
        
        return result # 나중에 연산 시간도 같이 return하게 수정할 예정
    
    @staticmethod
    def result_trans(raw_evaluation, raw_expectation):
        # 1. 판정 결과 정규화
        if  raw_evaluation == "A" :
            evaluation = "Cross"
        elif raw_evaluation == "B" :
            evaluation = "X"
        else :
            evaluation = "UNDECIDED"
        
        # 2. expected 값 정규화
        if raw_expectation == "x":
            expectation = "X"
        elif raw_expectation == "+":
            expectation = "Cross"
        else :
            expectation = raw_expectation
        
        # 3. PASS / FAIL 판정
        if evaluation == expectation:
            pass_fail = "PASS"
        elif evaluation == "UNDECIDED":
            pass_fail = "FAIL (동점 규칙)"
        else :
            pass_fail = "FAIL (오답)"

        result_trans = {"evaluation" : evaluation, "expectation" : expectation, "pass_fail" : pass_fail}
        return result_trans
        


        
