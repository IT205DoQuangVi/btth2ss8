list_discount_code = []
description = ""
shop_name = ""
product_name = ""
category = ""
keyword_list = ""

while True:
    print("=== HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPEE ===")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")

    match choice:
        case "1":
            shop_name = input("Nhập tên shop: ")

            if shop_name.strip() == "":
                print("Tên shop không được bỏ trống")
                continue

            product_name = input("Nhập tên sản phẩm: ")

            description = input("Nhập mô tả sản phẩm: ")

            if description.strip() == "":
                print("Mô tả sản phẩm không được rỗng")
                continue

            category = input("Nhập danh mục sản phẩm: ")

            keyword_list = input(
                "Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): "
            )

            print(f"Tên shop: {shop_name.strip()}")
            print(f"Tên sản phẩm: {product_name.strip().title()}")
            print(f"Mô tả sản phẩm: {description.strip()}")
            print(f"Độ dài mô tả: {len(description.strip())}")

            category = " ".join(category.split()).lower()
            print(f"Danh mục sản phẩm: {category}")

            temp_keyword = keyword_list.split(",")

            new_keyword_list = []

            for keyword in temp_keyword:
                new_keyword_list.append(keyword.strip())

            print(f"Danh sách từ khóa: {new_keyword_list}")
            print(f"Số lượng từ khóa: {len(new_keyword_list)}")

            print(f"Mô tả chữ thường: {description.lower()}")
            print(f"Mô tả chữ hoa: {description.upper()}")

        case "2":
            shop_name = input("Nhập tên shop: ")

            if shop_name.strip() == "":
                print("Tên shop không được bỏ trống")
            else:
                print(f"Tên shop ban đầu: {shop_name}")

                shop_name = shop_name.strip().lower()
                shop_name = "-".join(shop_name.split())

                if not shop_name.startswith("shop-"):
                    shop_name = "shop-" + shop_name

                print(f"Tên shop sau chuẩn hóa: {shop_name}")

        case "3":
            discount_code = input("Nhập mã giảm giá: ")

            if len(discount_code) == 0:
                print("Mã giảm giá không được rỗng")

            elif " " in discount_code:
                print("Mã giảm giá không được chứa khoảng trắng")

            elif len(discount_code) < 6 or len(discount_code) > 12:
                print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")

            elif not discount_code.isupper():
                print("Mã giảm giá phải được viết hoa toàn bộ")

            elif not discount_code.isalnum():
                print("Mã giảm giá chỉ được chứa chữ cái và chữ số")

            elif not discount_code.startswith("SALE"):
                print("Mã giảm giá phải bắt đầu bằng SALE")

            else:
                print("Mã giảm giá hợp lệ")

                list_discount_code.append(discount_code)

                print("Danh sách mã giảm giá hiện tại:")
                print(list_discount_code)

        case "4":
            if description.strip() == "":
                print("Chưa có mô tả sản phẩm để xử lý")
                continue

            find_keyword = input("Nhập từ khóa cần tìm: ")
            replace_keyword = input("Nhập từ khóa thay thế: ")

            count_keyword = description.count(find_keyword)

            if count_keyword > 0:
                description = description.replace(
                    find_keyword,
                    replace_keyword
                )

                print(f"Số lần xuất hiện của từ khóa: {count_keyword}")
                print("Mô tả sau khi thay thế:")
                print(description)

            else:
                print("Không tìm thấy từ khóa trong mô tả sản phẩm")

        case "5":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ!")