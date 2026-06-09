

inventory_stock = 100
total_revenue = 0.0
menu = """
========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================
"""

def add_stock(amount):
    global inventory_stock
    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm")
    print(f"Tồn kho hiện tại: {inventory_stock}")

def process_sale(quantity):
    global inventory_stock
    if quantity < 0:
        print("Số lượng sản phẩm phải lớn hơn 0")
        return False
    if quantity > inventory_stock:
        print(f"Không đủ hàng trong kho.Tồn kho hiện tại chỉ còn {inventory_stock}")
        return False
    return True

def calculate_final_price(quantity,price):
    global inventory_stock
    global total_revenue
    discount = 0
    total_temp = quantity * price
    if total_temp > 1000:
        discount = total_temp * 0.1
    vat = (total_temp - discount) * 0.08

    final_total = total_temp - discount + vat

    inventory_stock -= quantity
    total_revenue += final_total
    bill = f"""
-> Hóa đơn chi tiết:
Số lượng: {quantity} | Đơn giá: ${price}
Tạm tính: $ {total_temp}
Giảm giá (10%): $ {discount}
Thuế VAT (8%): ${vat}
Tổng thanh toán: ${final_total}
Đã bán thành công!
    """
    print(bill)
    if quantity > inventory_stock:
        print(f"Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}")

def print_report():
    global inventory_stock
    global total_revenue
    print(f"""
--- BÁO CÁO KINH DOANH ---
Tồn kho hiện tại: {inventory_stock} sản phẩm
Tổng doanh thu: $ {total_revenue}
    """)


try:
    while True:
        print(menu)
        select = int(input("Chọn chức năng (1-4): "))
        if select == 1:
            print("Nhập hàng")
            amount = int(input("Nhập số lượng sản phẩm muốn thêm:"))
            add_stock(amount)
        elif select == 2:
            print("Bán hàng")
            quantity = int(input("Nhập số lượng sản phẩm muốn mua: "))

            price = int(input("Nhập đơn giá ($): "))
            if process_sale(quantity):
                calculate_final_price(quantity, price)

        elif select == 3:
            print("Báo cáo kinh doanh")
            print_report()
        elif select == 4:
            print("Thoát chương trình thành công")
            break
        else:
            print("Vui lòng chọn đúng chức năng từ (1-4)!")
except ValueError:
    print("Yêu cầu nhập số! Chọn chức năng(1-4): ")

