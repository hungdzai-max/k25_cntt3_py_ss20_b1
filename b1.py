"""
MODULE TÍNH TOÁN CHỈ SỐ KDA - RIKKEI ESPORTS
-----------------------------------------------------------
PHẦN PHÂN TÍCH LỖI & THIẾT KẾ (CODE REVIEW & ARCHITECTURE):

1. Tại sao mã nguồn cũ bị lỗi 'ZeroDivisionError: division by zero'?
   - Trong toán học và lập trình, không thể chia một số cho 0.
   - Khi xử lý tuyển thủ "ShowMaker", biến 'deaths' nhận giá trị "0". Khi ép kiểu 
     về int và thực hiện phép tính (Kills + Assists) / Deaths, hệ thống sẽ chia cho 0 
     và ném ra lỗi ZeroDivisionError, gây sập chương trình.

2. Ngoại lệ phát sinh tại tuyển thủ "Chovy" nếu xóa "ShowMaker"?
   - Hệ thống sẽ ném ra lỗi 'ValueError'.
   - Lý do: Hàm int() chỉ có thể chuyển đổi chuỗi ký tự dạng số (như "12", "5") 
     sang số nguyên. Chuỗi "ba" là ký tự chữ nên hàm int("ba") không thể xử lý.

3. Đánh giá cách đặt tên biến (Clean Code):
   - Mã nguồn cũ vi phạm nguyên tắc viết mã sạch (Clean Code) do đặt tên biến viết tắt, 
     tối nghĩa (ds, x, n, k, d, a).
   - Đổi tên thành: player_data_list, player_record, player_name, kills, deaths, assists 
     để code đạt chuẩn "Self-documenting" (Tự giải thích ý nghĩa).

4. Lợi ích của việc tách hàm 'calculate_kda' (Nguyên tắc DRY):
   - Tái sử dụng (Reusability): Dùng lại được ở các module khác (bảng xếp hạng, profile).
   - Dễ bảo trì (Maintainability): Khi thay đổi công thức, chỉ cần sửa ở 1 nơi duy nhất.
   - Dễ viết kiểm thử (Unit Testing): Có thể test độc lập hàm tính toán với các tham số khác nhau.
-----------------------------------------------------------
"""

# Dữ liệu thống kê từ API giải đấu
player_data_list = [
    ("Faker", "10", "2", "8"),       # Dữ liệu chuẩn -> KDA = 9.0
    ("ShowMaker", "15", "0", "10"),  # Deaths = 0 -> Gây lỗi ZeroDivisionError ở code cũ
    ("Chovy", "12", "ba", "5"),      # Deaths = "ba" -> Gây lỗi ValueError ở code cũ
    ("Gumayusi", "8", "1", "12")     # Tuyển thủ phía sau (Vẫn chạy tốt nhờ try-except)
]

def calculate_kda(kills: int, deaths: int, assists: int) -> float:
    """
    Hàm chuyên biệt đảm nhận duy nhất nhiệm vụ tính toán chỉ số KDA.
    Áp dụng nguyên tắc Single Responsibility (Đơn nhiệm) và DRY.
    """
    if deaths == 0:
        # Chủ động ném ra ngoại lệ chia cho 0 để hàm gọi nó xử lý logic hiển thị
        raise ZeroDivisionError()
    return (kills + assists) / deaths

def process_and_display_leaderboard(data_list):
    """
    Hàm chính điều hướng luồng dữ liệu, duyệt mảng, ép kiểu và bẫy lỗi (Exception Handling).
    Đảm bảo một lỗi của tuyển thủ này không làm sập toàn bộ hệ thống giải đấu.
    """
    print("--- BẢNG XẾP HẠNG KDA ---")
    
    for player_record in data_list:
        player_name = player_record[0]
        
        try:
            # Ép kiểu dữ liệu từ chuỗi sang số nguyên
            kills = int(player_record[1])
            deaths = int(player_record[2])
            assists = int(player_record[3])
            
            # Thực hiện tính toán thông qua hàm dùng chung
            kda_score = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {player_name} có chỉ số KDA là: {kda_score:.1f}")
            
        except ZeroDivisionError:
            # Bẫy lỗi chia cho 0 khi tuyển thủ không bị hạ gục mạng nào
            print(f"{player_name}: KDA Hoàn hảo (Perfect Game)!")
            
        except ValueError:
            # Bẫy lỗi định dạng dữ liệu khi API trả về chữ thay vì số
            print(f"{player_name}: Lỗi dữ liệu không hợp lệ!")
            
        # Vòng lặp vẫn tiếp tục (không bị sập) nhờ các ngoại lệ đã được bắt trọn vẹn

# Khởi chạy hệ thống tính toán
if __name__ == "__main__":
    process_and_display_leaderboard(player_data_list)
