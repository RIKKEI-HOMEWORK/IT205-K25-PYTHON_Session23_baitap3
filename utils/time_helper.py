from datetime import datetime, timedelta


def calculate_eta(flight_list):

    print("\n----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")

    flight_id = input(
        "Nhập mã chuyến bay cần tính: "
    ).strip().upper()

    for flight in flight_list:

        if flight["flight_id"] == flight_id:

            departure = datetime.strptime(
                flight["depart_time"],
                "%Y-%m-%d %H:%M:%S"
            )

            eta = departure + timedelta(
                minutes=flight["duration_min"]
            )

            print(
                f"-> Chuyến bay {flight_id} cất cánh lúc:"
            )
            print(flight["depart_time"])

            print(
                f"-> Thời gian hạ cánh dự kiến (ETA): {eta}"
            )

            return

    print("Không tìm thấy chuyến bay!")