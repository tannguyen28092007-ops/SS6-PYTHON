laptop = 0
phone = 0
tablet = 0

while True:
    print("\n1. Xem tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo tồn kho thấp")
    print("5. Thoát")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        print("Laptop:", laptop)
        print("Phone:", phone)
        print("Tablet:", tablet)

    elif choice == "2":
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product = input("Chọn sản phẩm: ")
        quantity = int(input("Nhập số lượng: "))

        if quantity > 0:
            if product == "1":
                laptop += quantity
            elif product == "2":
                phone += quantity
            elif product == "3":
                tablet += quantity
            else:
                print("Sản phẩm không hợp lệ")
                continue

            print("Nhập kho thành công")
        else:
            print("Số lượng không hợp lệ")

    elif choice == "3":
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product = input("Chọn sản phẩm: ")
        quantity = int(input("Nhập số lượng: "))

        if product == "1":
            if quantity <= laptop:
                laptop -= quantity
                print("Xuất kho thành công")
            else:
                print("Không đủ hàng")

        elif product == "2":
            if quantity <= phone:
                phone -= quantity
                print("Xuất kho thành công")
            else:
                print("Không đủ hàng")

        elif product == "3":
            if quantity <= tablet:
                tablet -= quantity
                print("Xuất kho thành công")
            else:
                print("Không đủ hàng")

        else:
            print("Sản phẩm không hợp lệ")

    elif choice == "4":
        if laptop < 5:
            print("Laptop sắp hết")

        if phone < 5:
            print("Phone sắp hết")

        if tablet < 5:
            print("Tablet sắp hết")

    elif choice == "5":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")