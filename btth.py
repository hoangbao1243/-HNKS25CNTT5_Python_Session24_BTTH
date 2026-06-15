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


def find_drink(code):
    for drink in menu:
        if drink.code == code:
            return drink
    return None


while True:
    print(""" 
                    1. Xem danh sách đồ uống")
                    2. Thêm đồ uống mới")
                    3. Cập nhật trạng thái kinh doanh")
                    4. Thoát chương trình

          """)

    choice = input("Chọn chức năng  ")
    match choice:

        case "1":
            print("Mã | Tên | Giá | Trạng thái")
            for drink in menu:
                status = "Đang bán" if drink.is_available else "Ngừng bán"
                print(drink.code,"|",drink.name,"|",drink.price,"|",status)

        case "2":
            code = input("Nhập mã món: ")
            if find_drink(code):
                print("Mã món đã tồn tại ")
                continue
            name = input("Nhập tên món: ")
            try:
                price = int(input("Nhập giá bán: "))
                if price <= 0:
                    print("Giá bán ko hợp lệ")
                    continue
            except:
                print("Giá bán ko hợp lệ")
                continue

            menu.append(Drink(code, name, price))
            print(" Đã thêm món", name, "vào thực đơn")
        case "3":
            code = input("Nhập mã món cần cập nhật: ")
            drink = find_drink(code)
            if not drink:
                print("Không tìm thấy món có mã này")
                continue
            drink.toggle_available()
            status = "Đang bán" if drink.is_available else "Ngừng bán"
            print("Đã cập nhật trạng thái món", code)
            print("Trạng thái hiện tại:", status)

        case "4":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
            break
        case _:
            print("Lựa chọn ko hợp lệ")