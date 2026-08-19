import time
import json

class MacSimModel:
    # ================================ MODE 1 3x3 ================================
    @staticmethod
    def mode_one():
        print("""\n#---------------------------------------
# [1] 필터 입력
#---------------------------------------""")
        print("필터 A (각 줄에 3개의 숫자를 공백으로 구분해 입력하세요.)")
        filter_a = []
        for i in range(1,4):
            filter_a.append(MacSimModel.to_2d_list(i,3))
        print("\n")
        for i in range(0, len(filter_a)):
            print(filter_a[i])

        print("\n필터 B (각 줄에 3개의 숫자를 공백으로 구분해 입력하세요.)")
        filter_b = []
        for i in range(1,4):
            filter_b.append(MacSimModel.to_2d_list(i,3))
        print("\n")
        for i in range(0, len(filter_b)):
            print(filter_b[i])

        print("""\n#---------------------------------------
# [2] 패턴 입력
#---------------------------------------
패턴 (각 줄에 3개의 숫자를 공백으로 구분해 입력하세요.)""")
        pattern = []
        for i in range(1,4):
            pattern.append(MacSimModel.to_2d_list(i,3))
        print("\n")
        for i in range(0, len(pattern)):
            print(pattern[i])

        print("""\n#---------------------------------------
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

    # ================================ MODE 1 N x N (사용자 입력) ================================
    @staticmethod
    def mode_one_custom():
        print("""\n#---------------------------------------
# [1] 필터 사이즈 입력
#---------------------------------------""")
        print("사이즈를 입력해주세요.\n사이즈는 정수, 홀수, 양수, 3 이상만 가능합니다.")
        print("(ex : '5' 입력 => [5 x 5] 필터 자동 생성.)")
        while True:
            selected_size = input("\n사이즈 입력 : ").strip()
            try :
                selected_size = abs(int(selected_size))
            except :
                print("숫자(정수)만 입력 가능합니다.")
                continue
            if selected_size < 3:
                print("3이상의 홀수를 입력해주세요.")
            elif selected_size % 2 == 0:
                print("0이나 짝수가 아닌 홀수를 입력해주세요.")
            elif selected_size % 2 == 1:
                print(f"\n{selected_size} x {selected_size} 크기의 필터를 자동 생성합니다.")
                break
            else : print("숫자(정수)를 입력해주세요.")
        # 필터 생성
        filter_cross = MacSimModel.generate_filter(selected_size, "Cross")
        filter_x = MacSimModel.generate_filter(selected_size, "X")

        print(f"""\n#---------------------------------------
# [2] 패턴 입력
#---------------------------------------
패턴 (각 줄에 {selected_size}개의 숫자를 공백으로 구분해 입력하세요.)""")
        pattern = []
        # 패턴 직접 입력
        for i in range(1,selected_size + 1):
            pattern.append(MacSimModel.to_2d_list(i,selected_size))
        print("\n")
        # 입력된 패턴 출력
        for i in range(0, len(pattern)):
            print(pattern[i])

        print("""\n#---------------------------------------
# [3] MAC 결과
#---------------------------------------""")
        # MAC 연산
        result = {}
        result = MacSimModel.mac_result(filter_cross, filter_x, pattern, 10)
        print(f"Cross 점수: {result['point_a']}")
        print(f"X 점수: {result['point_b']}")
        print(f"연산 시간(평균/10회): {result['mac_time_avg']:.3f} ms")
        print(f"mac 연산 횟수: {result['mac_cycle']}회")

        if result['evaluation'] == 'UNDECIDED':
            print("판정: 판정 불가 (|Cross - X| < 1e-9)")
        elif result['evaluation'] == 'A':
            print("판정 : Cross")
        elif result['evaluation'] == 'B':
            print("판정 : X")
        input("\n메뉴로 돌아가시려면 Enter를 눌러주세요.")


    # ================================ MODE 2 ================================
    @staticmethod
    def mode_two():
        with open("data/data.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        print("""\n#---------------------------------------
# [1] 필터 로드
#---------------------------------------""")
        # 의미없는 필터 로드 완료 출력문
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
            
            # '[4] 결과 요약'을 위한 결과 저장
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
            [2D 기본 연산]
-------------------------------------
크기       평균 시간(ms)    연산 횟수
-------------------------------------""")

        # ====== 기존 2D 리스트 형식 성능분석 ======
        visited_sizes = set() # 이미 측정한 크기를 담을 집합
        perf_2d = {}  # 2D 시간 저장용 딕셔너리
        for pattern_size, pattern_data in data["patterns"].items():
            filter_name_temp = pattern_size.rsplit("_", 1)[0] # 오른쪽부터 1번째 '_'에서 분리

            # 이미 출력한 크기라면 건너뜀
            if filter_name_temp in visited_sizes:
                continue
            visited_sizes.add(filter_name_temp)

            result_2d = {}
            result_2d = MacSimModel.mac_result(
                data['filters'][f"{filter_name_temp}"]['cross'],
                data['filters'][f"{filter_name_temp}"]['x'],
                pattern_data["input"],
                10 # 10 회 돌려서 평균시간 받기
                )
            size = len(pattern_data["input"])
            perf_2d[size] = result_2d["mac_time_avg"] # 시간 저장

            print(f"{size} x {size}\t\t{result_2d["mac_time_avg"]:.3f} \t\t {result_2d["mac_cycle"]}")
        
        # ====== 1D 변환 리스트 형식 성능분석 ======
        print("""
           [1D 최적화 연산]
-------------------------------------
크기       평균 시간(ms)    연산 횟수
-------------------------------------""")
        visited_sizes.clear()
        perf_1d = {}  # 1D 시간 저장용 딕셔너리
        for pattern_size, pattern_data in data["patterns"].items():
            filter_name_temp = pattern_size.rsplit("_", 1)[0] # 오른쪽부터 1번째 '_'에서 분리

            # 이미 출력한 크기라면 건너뜀
            if filter_name_temp in visited_sizes:
                continue
            visited_sizes.add(filter_name_temp)
            # 기존의 2d리스트를 1d 리스트로 변환
            filter_a_1d = MacSimModel.to_1d_list(data['filters'][f"{filter_name_temp}"]['cross'])
            filter_b_1d = MacSimModel.to_1d_list(data['filters'][f"{filter_name_temp}"]['x'])
            pattern_1d = MacSimModel.to_1d_list(pattern_data["input"])

            result_1d = {}
            result_1d = MacSimModel.mac_result_1d(
                filter_a_1d,
                filter_b_1d,
                pattern_1d,
                10 # 10 회 돌려서 평균시간 받기
                )
            size = len(pattern_data["input"])
            perf_1d[size] = result_1d["mac_time_avg"] # 시간 저장

            print(f"{size} x {size}\t\t{result_1d["mac_time_avg"]:.3f} \t\t {result_1d["mac_cycle"]}")

        input("\n최적화 성능 비교를 보시려면 Enter를 눌러주세요.")
        
        # ====== 2D vs 1D 성능 비교 요약 ======
        print("""\n\t\t[2D vs 1D 최적화 성능 비교]
----------------------------------------------------------
크기       2D 시간        1D 시간        성능 개선율(단축)
----------------------------------------------------------""")
        for size in perf_2d:
            t_2d = perf_2d[size]
            t_1d = perf_1d[size]
            improvement = ((t_2d - t_1d) / t_2d) * 100 if t_2d > 0 else 0
            print(f"{size} x {size}\t  {t_2d:.3f} ms\t {t_1d:.3f} ms\t{improvement:+.1f}% 속도 개선")

        input("\n결과 요약을 보시려면 Enter를 눌러주세요.")

        print("""\n#---------------------------------------
# [4] 결과 요약
#---------------------------------------""")
        # ====== PASS FAIL 결과 요약 ======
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



    # =====================================================================
    # ================================ 도구 ================================
    @staticmethod
    def to_2d_list(row, selected_size = 3):
        while True:
            a_str = input("\n")
            a_str = a_str.split(" ")
            del a_str[selected_size + 1:]   # 설정된 크기 이상은 삭제
            # 입력 검증
            if len(a_str) == selected_size:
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
                print(f"⚠️ '공백'을 구분자로 사용하여 숫자 {selected_size}개만 넣어주세요.")
                continue

    @staticmethod
    def to_1d_list(matrix_2d):
        # 2차원 리스트를 1차원 리스트로 반환
        result = []
        for row in matrix_2d:
            for value in row:
                result.append(value)
        return result


    @staticmethod
    def generate_filter(N, filter_type):
        #  X 패턴 생성:
        # 주 대각선: row == col (왼쪽 위 $\rightarrow$ 오른쪽 아래)
        # 반대 대각선: row + col == N - 1 (오른쪽 위 $\rightarrow$ 왼쪽 아래)
        # 위 두 위치에 1.0을 채움
        if filter_type.upper() == "X":
            filter_data = []
            for row in range(N):
                current_row = []
                for col in range(N):
                    if (row == col) or (row + col == N -1) :
                        current_row.append(1.0)
                    else :
                        current_row.append(0.0)
                filter_data.append(current_row)
            return filter_data          
        
        # 십자가(Cross) 패턴 생성:
        # 가운데 행: row == N // 2
        # 가운데 열: col == N // 2
        # 위 두 위치에 1.0을 채움 (예: $N=3$이면 1번 인덱스가 중심)
        elif filter_type == "Cross":
            filter_data = []
            for row in range(N):
                current_row = []
                for col in range(N):
                    if (row == N // 2) or (col == N // 2):
                        current_row.append(1.0)
                    else :
                        current_row.append(0.0)
                filter_data.append(current_row)
            return filter_data

    @staticmethod
    def mac_result(fil_a,fil_b, pat, target_cycle=1):
        cycle = 1 # mac 연산 평균을 위한 target_cycle 만큼 계산
        total_time = 0
        while cycle <= target_cycle:
            start_time = time.perf_counter() # 측정 시작
            # 필터 A 점수 계산
            point_a = 0.0
            for i in range(0,len(fil_a)):
                for j in range(0,len(fil_a[i])):
                    point_a += fil_a[i][j] * pat[i][j]

            # 필터 B 점수 계산
            point_b = 0.0
            for i in range(0,len(fil_b)):
                for j in range(0,len(fil_b[i])):
                    point_b += fil_b[i][j] * pat[i][j]
            end_time = time.perf_counter() # 측정 끝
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
        
        return result

    @staticmethod
    def mac_result_1d(fil_a_1d, fil_b_1d, pat_1d, target_cycle=1):
        cycle = 1 # mac 연산 평균을 위한 target_cycle 만큼 계산
        total_time = 0
        length = len(fil_a_1d)
        while cycle <= target_cycle:
            start_time = time.perf_counter() # 측정 시작
            # 필터 A 점수 계산
            point_a = 0.0
            for i in range(length):
                point_a += fil_a_1d[i] * pat_1d[i]

            # 필터 B 점수 계산
            point_b = 0.0
            for i in range(length):
                point_b += fil_b_1d[i] * pat_1d[i]

            end_time = time.perf_counter()
            total_time += end_time - start_time
            cycle += 1
        
        # 연산 횟수
        mac_cycle = length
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
        
        return result
    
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
        


        
