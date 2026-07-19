from PIL import Image, ImageDraw, ImageFont
import pandas as pd
import os

df = pd.read_csv('danh_sach_hoi_sinh_vien.csv', encoding='utf-8',index_col=0)



# Tạo một DataFrame mới chỉ với các cột mong muốn
new_df = df[['Thành phố', 'Chi hội', 'SIVINET', 'Active']]

# Đổi tên các cột thành 'city', 'name', 'sivinet', 'active'
new_df.columns = ['city', 'name', 'sivinet', 'active']


os.makedirs('Thu_Moi_Hoan_Chinh', exist_ok=True)

# 2. Cài đặt Font chữ (Bạn cần có file định dạng .ttf, ví dụ Roboto hoặc Arial)
# Kích thước font (size) cần được điều chỉnh cho phù hợp với độ phân giải của template
font_path = "HelveticaNeueBold.otf" 
font_title = ImageFont.truetype(font_path, size=30)
font_ticket = ImageFont.truetype(font_path, size=25)

anh_thong_tin_1 = Image.open('thong_tin_su_kien_1.png').convert('RGB')
anh_thong_tin_2 = Image.open('thong_tin_su_kien_2.png').convert('RGB')

# 3. Chạy vòng lặp để tạo từng thư mời
for index, row in new_df.iterrows():
    ten_hoi = row['name']
    city = row['city']
    ticket_number = 0
    if row['active']:
        ticket_number +=1
    if row['sivinet']:
        ticket_number +=2
    
    # Mở ảnh template gốc (đã xóa chữ)
    img_template = Image.open('template_thu_moi.png')
    draw = ImageDraw.Draw(img_template)
    
    # Tọa độ (x, y) để chèn chữ (Bạn cần mở template bằng Paint hoặc QGIS/công cụ xem ảnh để đo tọa độ pixel chính xác)
    x_title, y_title = 403, 755 

    x_ticket, y_ticket = 566, 1240 
    
    # Đoạn text cần chèn
    text_to_insert_title = f"{ten_hoi}"
    text_to_insert_ticket = str(ticket_number)
    
    # Vẽ chữ lên ảnh (có thể đổi mã màu fill hex nếu cần)
    draw.text((x_title, y_title), text_to_insert_title, font=font_title, fill="#3f1658", align="center")
    draw.text((x_ticket, y_ticket), text_to_insert_ticket, font=font_ticket, fill="#3f1658")
    

    trang_1 = img_template.convert('RGB')
    
    # Làm sạch tên thành phố để tạo tên file hợp lệ
    # Thay thế các ký tự không được phép trong tên file như '/' bằng '_'
    safe_city_name = city.replace('/', '_')
    safe_city_name = safe_city_name.replace(' ', '')
    safe_city_name = safe_city_name.replace('-', '_')
    safe_city_name = safe_city_name.replace('\r', '')
    safe_city_name = safe_city_name.replace('\n', '')

    
    # Lưu file mới với tên đã được làm sạch
    file_name = f"Thu_Moi_Hoan_Chinh/Thu_Moi_{safe_city_name}.pdf"
    # trang_1.save(file_name, "PNG", resolution=100.0)    
    trang_1.save(
        file_name,
        save_all=True,
        append_images=[anh_thong_tin_1, anh_thong_tin_2]
    )
    
print("Đã tạo xong toàn bộ thư mời!")