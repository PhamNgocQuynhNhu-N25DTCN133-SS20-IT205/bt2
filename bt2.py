# Chào bạn, mình đã nhận diện chính xác bài tập hiện tại
#  trên màn hình của bạn: "Vận dụng cơ bản - Lỗi Hệ Thống
#  Tính Điểm Thưởng Cuối Mùa (End-of-Season Bonus)".Dưới 
# đây là toàn bộ lời giải chi tiết gồm cả phần (1) Phân 
# tích lỗi (Code Review) và (2) Mã nguồn đã sửa đổi (Refactoring)
#  hoàn chỉnh, đúng chuẩn Clean Code để bạn copy nộp bài lên
#  hệ thống Rikkei Education nhé!PART 1: PHÂN TÍCH LỖI (CODE REVIEW)
# 1. Giải thích lỗi IndexError: tuple index out of range tại 
# dòng r = p[2]Đối với "Levi": Bản ghi dữ liệu đầu vào là ("Levi", 120, 2500).
#  Đây là một Tuple có đầy đủ 3 phần tử, tương ứng với các 
# chỉ số vị trí (index) là 0, 1, và 2. Do đó, lệnh r = p[2]
#  trích xuất được giá trị 2500 bình thường.Đối với "SofM":
#  Do API bị lỗi mạng nên dữ liệu trả về chỉ còn ("SofM", 150).
#  Tuple này chỉ có 2 phần tử (chỉ số 0 và 1). Khi chương trình 
# chạy lệnh r = p[2] để cố lấy phần tử ở vị trí thứ 3 (vốn không tồn tại),
#  Python sẽ lập tức ném ra lỗi vượt quá phạm vi index (IndexError) và làm 
# sập hệ thống.2. Nếu sửa dữ liệu SofM, chương trình sẽ sập ở dòng nào khi
#  gặp "Optimus"? Tên lỗi là gì?Dòng bị sập: Chương trình sẽ 
# sập tại dòng: b = (m * 10) + (int(r) * 0.5)Tên lỗi (Exception): ValueError
# (Cụ thể console sẽ báo: ValueError: invalid literal for int() 
# with base 10: 'N/A').Vì sao: Điểm MMR của Optimus đang bị ghi 
# nhận dưới dạng một chuỗi chữ "N/A". Hàm int() của Python chỉ 
# có thể chuyển đổi các chuỗi chứa ký tự số (ví dụ: "2500") thành
#  số nguyên, chứ không thể ép kiểu cho một chuỗi chữ cái thường,
#  dẫn đến lỗi sai giá trị định dạng.3. Kỹ năng Debug: Lợi ích của 
# việc chèn lệnh print("Đang xử lý:", p)Lệnh print này hoạt động như 
# một công cụ truy vết (Trace log). Khi chương trình bị sập giữa chừng,
#  thông tin cuối cùng được in ra trên màn hình Console chính là bản ghi 
# dữ liệu đang bị lỗi.Nhìn vào dòng log cuối cùng đó, lập trình viên sẽ 
# biết ngay lập tức chương trình đang bị "kẹt" ở tuyển thủ nào (SofM hay Optimus),
#  từ đó khoanh vùng và tìm ra nguyên nhân dữ liệu bẩn nhanh chóng mà không cần 
# phải đoán mò.4. Đánh giá đặt tên biến và đề xuất thay đổi theo chuẩn Clean 
# CodeĐánh giá: Cách đặt tên biến cũ (ds, p, t, m, r, b) quá ngắn gọn, 
# viết tắt tùy tiện và không thể hiện được ý nghĩa nghiệp vụ. Điều này 
# khiến mã nguồn cực kỳ tối nghĩa, gây khó khăn cho việc đọc hiểu và bảo 
# trì.Đề xuất thay đổi (Rõ nghĩa - Tự giải thích):ds $\rightarrow$ 
# player_records (Danh sách hồ sơ tuyển thủ)p $\rightarrow$ record 
# (Bản ghi của từng tuyển thủ)t $\rightarrow$ player_name (Tên tuyển thủ)m
#  $\rightarrow$ matches_played (Số trận đã chơi)r $\rightarrow$ mmr_score 
# (Điểm MMR)b $\rightarrow$ bonus_rp (Tiền thưởng RP)

# code đã sửa:
# Dữ liệu từ API: (Tên tuyển thủ, Số trận đã chơi, Điểm MMR)
player_records = [
    ("Levi", 120, 2500),      # Dữ liệu chuẩn
    ("SofM", 150),            # Lỗi API: Bị thiếu mất trường MMR (Tuple chỉ có 2 phần tử)
    ("Optimus", 100, "N/A")   # Lỗi dữ liệu: Điểm MMR bị ghi chữ "N/A"
]

def calculate_bonus(matches_played: int, mmr_score: int) -> float:
    """
    Hàm chuyên biệt để tính toán số tiền thưởng RP dựa trên số trận và điểm MMR.
    Áp dụng nguyên tắc DRY (Don't Repeat Yourself).
    """
    return (matches_played * 10) + (mmr_score * 0.5)

def process_end_of_season_bonus(records_list):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for record in records_list:
        # Kỹ năng Debug cơ bản với print để theo dõi tiến trình xử lý
        # print(f"Đang xử lý hồ sơ: {record}")
        
        try:
            player_name = record[0]
            matches_played = record[1]
            
            # Khởi chạy bẫy lỗi IndexError tại đây nếu không thể lấy index [2]
            raw_mmr = record[2] 
            
            # Khởi chạy bẫy lỗi ValueError tại đây nếu không thể ép kiểu int
            mmr_score = int(raw_mmr)
            
            # Gọi hàm xử lý tính toán điểm thưởng
            bonus_rp = calculate_bonus(matches_played, mmr_score)
            print(f"Tuyển thủ {player_name} nhận được {bonus_rp:.1f} RP")
            
        except IndexError:
            # Bẫy lỗi khi Tuple bị thiếu phần tử dữ liệu
            # Vì thiếu phần tử nên phải lấy tạm name ở record[0] nếu có, hoặc báo chung
            current_name = record[0] if len(record) > 0 else "Ẩn danh"
            print(f"[{current_name}]: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue  # Bỏ qua và chạy tiếp vòng lặp cho tuyển thủ sau
            
        except ValueError:
            # Bẫy lỗi khi điểm MMR không phải là định dạng số hợp lệ
            print(f"[{player_name}]: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue  # Bỏ qua và chạy tiếp vòng lặp cho tuyển thủ sau

# Khởi chạy hệ thống trao thưởng cuối mùa
process_end_of_season_bonus(player_records)














