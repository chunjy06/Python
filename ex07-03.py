def display_dvds():
    print("\n===== DVD 목록 =====")
    idx=1
    for title, status in dvds.items():
        print(idx, '.',title,'-',status)
        idx +=1
    print("==========================")

def borrow_dvd():
    dvd_name = input("대여할 DVD 이름을 입력하세요. ")
    if dvd_name in dvds:
        if dvds[dvd_name] == "대여 가능":
            dvds[dvd_name] = "대여 중"
            print("[" + dvd_name + "]이 대여 되었습니다.")
        else:
            print("[" + dvd_name + "]는 이미 대여중입니다.")
    else:
        print("해당 dvd는 목록에 없습니다.")


def return_dvd():
    dvd_name = input("반납할 DVD 이름을 입력하세요. ")
    if dvd_name in dvds:
        if dvds[dvd_name] == "대여 중":
            dvds[dvd_name] = "대여 가능"
            print("[" + dvd_name + "]이 반납 되었습니다.")
        else:
            print("[" + dvd_name + "]는 대여되지 않은 상태입니다.")
    else:
        print("해당 dvd는 목록에 없습니다.")


dvds = {
    "쇼생크 탈출": "대여 가능",
    "라스트 모히칸": "대여 가능",
    "반지의 제왕": "대여 가능",
    "아바타": "대여 가능",
    "배트맨": "대여 가능"
}

while True:
    print("\n[1] DVD 대여")
    print("\n[2] DVD 반납")
    print("\n[3] DVD 목록보기")
    print("\n[4] 종료")

    choice = input("메뉴를 선택하세요. ")

    if choice == "1":
        borrow_dvd()
    elif choice == "2":
        return_dvd()
    elif choice == "3":
        display_dvds()
    elif choice == "4":
        print("프로그램을 종료합니다.")
        break
    else:
        print("올바른 번호를 입력하세요.")
