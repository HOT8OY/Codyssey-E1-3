from macsim_manager import MacSimManager

app = MacSimManager()

if __name__ == "__main__" :
    try:
        app.run()
    except KeyboardInterrupt:
        print("KeyboardInterrupt Exception이 감지되었습니다.\n프로그램을 종료합니다.")