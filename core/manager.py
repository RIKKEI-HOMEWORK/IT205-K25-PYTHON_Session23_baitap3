from datetime import datetime


def check_duplicate_id(flight_id, flight_list):
    flight_id = flight_id.strip().upper()

    for flight in flight_list:
        if flight["flight_id"] == flight_id:
            return True

    return False


def add_new_flight(flight_list):

    print("\n----- TIẾP NHẬN CHUYẾN BAY MỚI -----")

    flight_id = input("Nhập mã chuyến bay: ").strip().upper()

    if check_duplicate_id(flight_id, flight_list):
        print("Lỗi: Mã chuyến bay đã tồn tại!")
        return

    passengers = int(input("Nhập số lượng hành khách: "))

    while True:

        departure = input(
            "Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): "
        )

        try:
            datetime.strptime(
                departure,
                "%Y-%m-%d %H:%M:%S"
            )
            break

        except ValueError:
            print(
                "Sai định dạng thời gian! "
                "Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS"
            )

    duration = int(input("Nhập số phút bay: "))

    flight_list.append(
        {
            "flight_id": flight_id,
            "passengers": passengers,
            "depart_time": departure,
            "duration_min": duration,
        }
    )

    print(f">> Thêm chuyến bay {flight_id} thành công!")