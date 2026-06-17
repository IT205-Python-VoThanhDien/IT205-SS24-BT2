# Hệ thống Thẻ thành viên Rikkei Coffee (Đã Refactor)
class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        # Gán thông qua property (gọi hàm setter) thay vì tạo trực tiếp 
        # để đảm bảo điểm khởi tạo cũng được kiểm duyệt
        self.points = points  

    # YÊU CẦU 1 & 2: Name Mangling và @property để đọc điểm
    @property
    def points(self):
        return self.__points

    # YÊU CẦU 3: @points.setter để kiểm duyệt dữ liệu (Data Validation)
    @points.setter
    def points(self, value):
        # Kiểm tra value phải là số nguyên (int) và >= 0
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Lỗi: Dữ liệu điểm không hợp lệ! Vui lòng nhập số nguyên dương.")

    def add_points(self, amount):
        if amount > 0:
            # Cộng điểm thông qua setter để đảm bảo an toàn
            self.points += amount 

    # YÊU CẦU 4: Dùng @staticmethod cho hàm tiện ích không dính dáng đến self hay cls
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000


# --- YÊU CẦU 5: KỊCH BẢN THAO TÁC KIỂM CHỨNG ---

print("--- KHỞI TẠO THẺ ---")
card1 = MemberCard("Le Van C", 100)
print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}\n")

print("--- KIỂM TRA BỘ LỌC DỮ LIỆU ---")
# 1. Thu ngân gõ nhầm, gán điểm thành số âm hoặc chuỗi (Hệ thống từ chối)
card1.points = -50
card1.points = "một trăm"
print(f"Điểm của khách sau khi cố tình gán sai: {card1.points} (Vẫn được bảo toàn)\n")

print("--- KIỂM TRA HÀM STATIC METHOD ---")
# 2. Thu ngân gọi thẳng hàm kiểm tra Voucher từ tên Class MemberCard cho khách vãng lai
bill_to_check = 250000
result = MemberCard.is_eligible_for_voucher(bill_to_check)

print(f"Hóa đơn {bill_to_check} VNĐ có được tặng Voucher không? {'Có' if result else 'Không'}")