from macsim_model import MacSimModel

class MacSimManager:
    def __init__(self):
        pass

    def run(self):
        while(True):
            print("""
  === Mini NPU Simulator ===

        [모드 선택]

    1. 사용자 입력 (3x3)
    2. data.json 분석
    9. 종료
            """)
            choice = input("선택: ")

            match choice:
                case "1":
                    # print("\n#=======================================")
                    print("\n모드 1. 사용자 입력 모드로 진입합니다.")
                    MacSimModel.mode_one()

                case "2":
                    # print("\n#=======================================")
                    print("\n모드 2. data.json 분석 모드로 진입합니다.")
                    MacSimModel.mode_two()

                case "9":
                    print("\n프로그램을 종료합니다.")
                    break
                
                case _:
                    print("\n ⚠️ 숫자 1, 2, 9만 입력해 주세요.")
                    input("\n 다시 입력하러 가려면 Enter를 누르세요.")
        

            