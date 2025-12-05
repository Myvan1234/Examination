def kiem_tra_chan_le():
    """
    Chương trình nhập vào một số nguyên không âm và kiểm tra 
    số đó là số chẵn hay số lẻ bằng toán tử modulo (%).
    """
    
    # Bắt đầu vòng lặp để yêu cầu người dùng nhập lại nếu có lỗi
    while True:
        try:
            # 1. Yêu cầu người dùng nhập dữ liệu
            number_str = input("Vui lòng nhập một số tự nhiên (số nguyên không âm): ")
            number = int(number_str)
            
            # 2. Kiểm tra điều kiện số tự nhiên (số nguyên không âm)
            if number < 0:
                print("❌ Lỗi: Số bạn nhập phải là số tự nhiên (số nguyên không âm).")
                # Quay lại đầu vòng lặp để nhập lại
                continue
            
            # 3. Sử dụng Toán tử Modulo (%) để kiểm tra
            # Số chẵn là số chia hết cho 2 (phần dư bằng 0)
            if number % 2 == 0:
                print(f"✅ Kết quả: Số **{number}** là **số chẵn**.")
            
            # Nếu phần dư khác 0 (là 1) thì là số lẻ
            else:
                print(f"✅ Kết quả: Số **{number}** là **số lẻ**.")
            
            # Thoát vòng lặp khi nhập thành công
            break
            
        except ValueError:
            # Xử lý trường hợp người dùng nhập ký tự chữ hoặc số thập phân
            print("❌ Lỗi: Đầu vào không hợp lệ. Vui lòng chỉ nhập số nguyên.")
            # Quay lại đầu vòng lặp để nhập lại

# Gọi hàm để chạy chương trình
kiem_tra_chan_le()