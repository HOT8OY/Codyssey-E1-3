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
                    while True:
                        print("\n      [입력 방식 선택]\n")
                        print("1. 3x3 직접 수동 입력 (기본 과제)")
                        print("2. NxN 패턴 자동 생성 (보너스 과제)")
                        print("3. 메인메뉴로 돌아가기")
                        selection = input("\n선택 : ").strip()
                        match selection:
                            case "1":
                                MacSimModel.mode_one()
                                break
                            case "2":
                                MacSimModel.mode_one_custom()
                                break
                            case "3":
                                print("\n메인메뉴로 돌아갑니다.")
                                break
                            case _:
                                print("숫자 1 ~ 3만 입력 가능합니다.")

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
        

            