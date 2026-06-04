while True:

    print("+=======================================================+")
    print("|        HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPEE      |")
    print("+=======================================================+")
    print("| 1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê      |")
    print("| 2. Chuẩn hóa tên shop                                 |")
    print("| 3. Kiểm tra mã giảm giá hợp lệ                        |")
    print("| 4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm  |")
    print("| 5. Thoát chương trình                                 |")
    print("+=======================================================+")

    user_choice = input("> Mời bạn chọn chức năng (1-5): ")

    # Bẫy 4
    if not user_choice.isdigit():
        print("Lựa chọn không hợp lệ!")
        continue

    if user_choice == "5":
        print("Đã thoát chương trình...")
        break

    # Bẫy 3
    if int(user_choice) < 1 or int(user_choice) > 5:
        print("Lựa chọn không hợp lệ!")
        continue

    if user_choice == "1":

        shop_name = input("Nhập tên cửa hàng: ")
        product_name = input("Nhập tên sản phẩm: ")
        product_description = input("Nhập mô tả sản phẩm: ")
        product_catalog = input("Nhập danh mục sản phẩm: ")
        search_keyword = input("Nhập từ khóa cần tìm: ")

        # Bẫy 1
        if shop_name.strip() == "":
            print("Tên shop không được bỏ trống")
            continue

        # Bẫy 2
        if product_description.strip() == "":
            print("Mô tả sản phẩm không được rỗng")
            continue

        #Tên shop sau khi loại bỏ khoảng trắng đầu và cuối
        shop_name = shop_name.strip()

        #Tên sản phẩm sau khi loại bỏ khoảng trắng đầu và cuối, viết hoa chữ cái đầu mỗi từ
        product_name = product_name.strip().title()

        #Mô tả sản phẩm sau khi loại bỏ khoảng trắng đầu và cuối
        product_description = product_description.strip()

        #Độ dài mô tả sản phẩm
        product_descriptions = len(product_description)

        #Danh mục sản phẩm sau khi chuẩn hóa khoảng trắng, chuyển hoá thành chữ thường
        product_catalog = product_catalog.strip().lower()

        #Danh sách từ khóa sau khi chuẩn hóa khoảng trắng
        search_keyword = search_keyword.strip().split(",")

        #Số lượng từ khóa tìm kiếm
        num_searchkey = len(search_keyword)

        #Mô tả sản phẩm được chuyển toàn bộ sang chữ thường
        product_description_lower = product_description.lower()

        #Mô tả sản phẩm được chuyển toàn bộ sang chữ hoa
        product_description_upper = product_description.upper()

        print("Tên shop:", shop_name)
        print("Tên sản phẩm:", product_name)
        print("Mô tả sản phẩm:", product_description)
        print("Độ dài mô tả sản phẩm:", product_descriptions)
        print("Danh mục sản phẩm:", product_catalog)
        print("Danh sách từ khóa:", search_keyword)
        print("Số lượng từ khóa:", num_searchkey)
        print("Mô tả chữ thường:", product_description_lower)
        print("Mô tả chữ hoa:", product_description_upper)

    elif user_choice == "2":
       shop_name_new = shop_name.strip().lower()
       shop_name_new = shop_name_new.replace(" ","-")
       if not shop_name_new.startswith("shop-"):
           shop_name_new = "shop-" + shop_name_new

    elif user_choice == "3":
        discount_code = input("Nhập mã giảm giá: ")
        if discount_code == "":
            print("Mã giảm không được rỗng!")
        elif " " in discount_code:
            print("Mã giảm giá không được chứa khoảng trắng")
        elif len(discount_code) < 6 or len(discount_code) > 12:
            print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")
        elif not discount_code.upper():
            print("Mã giảm giá phải được viết hoa toàn bộ")
        elif not discount_code.isalnum:
            print("Mã giảm giá chỉ được chứa chữ cái và chữ số")
        elif not discount_code.startswith("SALE"):
            print("Mã giảm giá phải bắt đầu bằng chuỗi SALE")
        else:
            print("Mã giảm hợp lệ!")


    elif user_choice == "4":
        find_keyword = input("Nhập từ khóa cần tìm: ")
        replace_keyword = input("Nhập từ cần thay thế: ")

        if find_keyword in product_description:
            
            count_keyword = product_description.count(find_keyword)
            new_description = product_description.replace(find_keyword,replace_keyword)
            print("Mô tả sản phẩm hiện tại: ",product_description)
            print("Số lần xuất hiện của từ khóa: ",count_keyword)
            print("Mô tả sau khi thay thế: ",new_description)

        else:
            print("Không tìm thấy từ khóa trong mô tả sản phẩm!")

    else:
        print("Nhập không hợp lệ. Vui lòng nhập lại!")