cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]

while True:
    print("=" * 50)
    print(f"{'SHOPEE CART MANAGEMENT SYSTEM':^50}")
    print("=" * 50)
    print("[1] Xem chi tiêt giỏ hàng & Tính tổng tiên")
    print("[2] Thêm sản phẩm mới / Cộng dôn sô Lượng")
    print("[3] Cập nhật sô lượng của một sản phẩm")
    print("[4] Xóa sản phẩm khỏi giỏ hàng")
    print("[5] Thoát chương trình")
    
    choice = input("Nhập vào lựa chọn của bạn (1-5): ")
    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Vui lòng nhập lựa chọn hợp lệ!")
        continue
    match choice:
        case 1:
            if len(cart_items) == 0:
                print("Giỏ hàng trống\n\n")

            
            
            print("\n\n--- Danh sách sản phẩm ---")

            stt_header = 'STT'
            id_header = 'Mã SP'
            name_header = 'Tên sản phẩm'
            price_header = 'Đơn giá'    
            quantity_header = 'SL'
            money_header = 'Thành tiền'

            max_length_stt = len(stt_header)
            max_length_id = len(id_header)
            max_length_name = len(name_header)
            max_length_price = len(price_header)
            max_length_quantity = len(quantity_header)
            max_length_money = len(money_header)

            for item in cart_items:
                if max_length_id < len(item["id"]):
                    max_length_id = len(item["id"])

                if max_length_name < len(item["name"]):
                    max_length_name = len(item["name"])

                if max_length_price < len(f"{item["price"]:,}"):
                    max_length_price = len(f"{item["price"]:,}")
                
                if max_length_money < len(f"{item["price"]*item["number"]:,}"):
                    max_length_money = len(f"{item["price"]*item["number"]:,}")

            header = f"{stt_header:<{max_length_stt}} | {id_header:<{max_length_id}} | {name_header:<{max_length_name}} | {quantity_header:<{max_length_quantity}} | {price_header:<{max_length_price}} | {money_header:<{max_length_money}}"
            
            print(header)
            print("-" * len(header))

            for item in cart_items:
                i = 1
                i = str(i)
                print(f"{i:<{max_length_stt}} | {item['id']:<{max_length_id}} | {item['name']:<{max_length_name}} | {item['number']:<{max_length_quantity}} | {item['price']:<{max_length_price},} | {item['price']*item['number']:<{max_length_money},}")
            print("\n\n")

        case 2:
            product_id = input("Nhập mã sản phẩm: ")
            product_name = input("Nhập tên sản phẩm: ")
            product_number = int(input("Nhập số lượng: "))
            product_price = float(input("Nhập giá sản phẩm: "))

            if product_number <= 0 or product_price < 0:
                print("Lỗi: Số lượng phải > 0 và đơn giá không được âm.")
            else:
                found = False

                for item in cart_items:
                    if item["id"] == product_id:
                        item["number"] += product_number
                        found = True
                        print("Đã cộng dồn số lượng cho sản phẩm hiện có.")
                        break

                if not found:
                    cart_items.append({
                        "id": product_id,
                        "name": product_name,
                        "number": product_number,
                        "price": product_price
                    })
                    print("Đã thêm sản phẩm mới vào giỏ hàng.")
        
        case 3:
            product_id = input("Nhập mã sản phẩm cần cập nhật: ")
            new_number = int(input("Nhập số lượng mới: "))
            if new_number <= 0:
                print("Lỗi: Số lượng phải > 0.\n")
            else:
                found = False

                for item in cart_items:
                    if item["id"] == product_id:
                        item["number"] = new_number
                        found = True
                        print("Cập nhật số lượng thành công.\n")
                        break

                if not found:
                    print("Không tìm thấy sản phẩm.\n")
        
        case 4: 
            product_id = input("Nhập mã sản phẩm cần xóa: ")

            found = False

            for item in cart_items:
                if item["id"] == product_id:
                    cart_items.remove(item)
                    found = True
                    print("Xóa sản phẩm thành công.\n")
                    break

            if not found:
                print("Không tìm thấy sản phẩm.\n")
        case 5:
            print("Thoát chương trình thành công\n")
            break

