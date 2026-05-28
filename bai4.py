import sys  


room_count = int(input("Nhập số lượng phòng học: "))


if room_count <= 0:
    print("Số lượng phòng học không hợp lệ. Chương trình kết thúc.")
    sys.exit()  


for room in range(1, room_count + 1):
    print(f"\n--- Kiểm tra Phòng số {room} ---")
    
    rows = int(input("Nhập số hàng ghế: "))
    seats = int(input("Nhập số ghế mỗi hàng: "))

    if rows > 10 or seats > 10:
        print("Phòng quá lớn. Dừng nhập dữ liệu và kết thúc.")
        break  

    if rows <= 0 or seats <= 0:
        print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này.")
        continue  

    print(f"Sơ đồ chỗ ngồi của Phòng {room}:")
    for r in range(rows):         
        for s in range(seats):    
            print("*", end=" ")   
        print()