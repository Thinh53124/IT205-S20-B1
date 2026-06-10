"""
PHÂN TÍCH LỖI (CODE REVIEW)

1. Tại sao xuất hiện lỗi ZeroDivisionError: division by zero?
- Dữ liệu của ShowMaker có deaths = "0".
- Khi thực hiện:
    (int(kills) + int(assists)) / int(deaths)
- Chương trình sẽ tính:
    (15 + 10) / 0
- Trong Python, phép chia cho 0 không hợp lệ nên phát sinh ngoại lệ:
    ZeroDivisionError: division by zero
- Vì không có khối try-except để bắt lỗi nên chương trình bị dừng ngay lập tức.

2. Nếu xóa ShowMaker thì Chovy gây ra lỗi gì?
- Dữ liệu của Chovy là:
    ("Chovy", "12", "ba", "5")
- Chương trình thực hiện:
    int("ba")
- Chuỗi "ba" không thể chuyển thành số nguyên.
- Python sẽ phát sinh:
    ValueError
- Thông báo thường gặp:
    ValueError: invalid literal for int() with base 10: 'ba'

3. Đánh giá tên biến theo chuẩn Clean Code
- ds      -> player_stats
- x       -> player_data
- n       -> name
- k       -> kills
- d       -> deaths
- a       -> assists
=> Các tên mới giúp code tự mô tả ý nghĩa (Self-documenting Code), dễ đọc, dễ review và dễ bảo trì.

4. Lợi ích của việc tách hàm calculate_kda()
- Tuân thủ nguyên tắc DRY (Don't Repeat Yourself).
- Tránh lặp lại công thức tính KDA ở nhiều nơi.
- Dễ bảo trì khi công thức thay đổi.
- Dễ kiểm thử (Unit Test).
- Dễ tái sử dụng trong các chức năng khác.
"""

# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
data = [
    ("Faker", "10", "2", "8"),      # Tuyển thủ 1: Dữ liệu bình thường
    ("ShowMaker", "15", "0", "10"), # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
    ("Chovy", "12", "ba", "5")      # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
]

def calculate_kda(kills, deaths, assists):

    return (kills + assists) / deaths


def calculate_player_kda(player_stats):
    print("--- BẢNG XẾP HẠNG KDA ---")

    for player_data in player_stats:
        name = player_data[0]
        kills = player_data[1]
        deaths = player_data[2]
        assists = player_data[3]

        try:
            kills = int(kills)
            deaths = int(deaths)
            assists = int(assists)

            kda = calculate_kda(kills, deaths, assists)

            print(f"{name}: KDA = {kda}")

        except ZeroDivisionError:
            print(f"{name}: KDA Hoàn hảo (Perfect Game)!")
            continue

        except ValueError:
            print(f"{name}: Lỗi dữ liệu không hợp lệ!")
            continue

calculate_player_kda(data)