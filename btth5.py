count = 1
total_amount = 0
big_amount = 0

while True:

    amount = int(input(f'Khách hàng {count} - Nhập giá trị hóa đơn: '))

    total_amount += amount

    if amount >= 1000000:
        big_amount += 1

    choice = input('Có muốn nhập tiếp không? (C/K): ')

    if choice.upper() == 'K':
        break

    count += 1

print('--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---')
print(f'Tổng số hóa đơn đã xử lý: {count} hóa đơn')
print(f'Tổng doanh thu ngày hôm nay: {total_amount} VND')
print(f'Số hóa đơn lớn (>= 1000000 VND): {big_amount} hóa đơn')
print(f'Tỷ lệ hóa đơn lớn đạt: {round((big_amount / count) * 100, 1)}% trên tổng số đơn hàng') 