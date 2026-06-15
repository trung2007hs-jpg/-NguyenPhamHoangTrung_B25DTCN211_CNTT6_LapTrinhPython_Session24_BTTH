class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True

    @property
    def price(self):
        return self.__price

    def toggle_available(self):
        self.is_available = not self.is_available

menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]

def find_drink(menu, code):
    for drink in menu:
        if drink.code == code:
            return drink
    return

def display_drinks(menu):
    print("\n--- DANH SÁCH ĐỒ UỐNG ---")
    print(f"{'Mã món':<8} | {'Tên món':<20} | {'Giá bán':<10} | {'Trạng thái'}")
    print("-" * 60)
    for drink in menu:
        status = "Đang bán" if drink.is_available else "Ngừng bán"
        print(f"{drink.code:<8} | {drink.name:<20} | {drink.price:<10} | {status}")

def add_drink(menu):
    code = input("Nhập mã món: ").strip().upper()
    if find_drink(menu, code):
        print("Mã món đã tồn tại trong hệ thống!")
        return
    name = input("Nhập tên món: ").strip()
    if not name:
        print('Tên đồ uống không để trống')
        return
    try:
        price = int(input("Nhập giá bán: "))
        if price <= 0:
            print("Giá bán không hợp lệ!")
            return
    except ValueError:
        print("Giá bán không hợp lệ!")
        return
    menu.append(Drink(code, name, price))
    print(f"Thành công: Đã thêm món {name} vào thực đơn!")


def update_status(menu):
    code = input("Nhập mã món cần cập nhật: ").strip().upper()
    drink = find_drink(menu, code)
    if drink is None:
        print("Không tìm thấy món có mã này!")
        return
    drink.toggle_available()
    print(f"Đã cập nhật trạng thái món {code}.")
    status = "Đang bán" if drink.is_available else "Ngừng bán"
    print(f"Trạng thái hiện tại: {status}")

def main():
    while True:
        choice = input("""
=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===
1. Xem danh sách đồ uống
2. Thêm đồ uống mới
3. Cập nhật trạng thái kinh doanh
4. Thoát chương trình
==============================================
Chọn chức năng (1-4): """)
        match choice:
            case "1":
                display_drinks(menu)
            case "2":
                add_drink(menu)
            case "3":
                update_status(menu)
            case "4":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()