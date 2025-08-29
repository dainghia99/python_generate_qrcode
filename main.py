import qrcode

codes = [
    "2.002723.000.00.00.H18",
    "2.002724.000.00.00.H18",
    "2.002722.000.00.00.H18"
]

url_template = ("https://dichvucong.gov.vn/p/home/dvc-danh-sach-dich-vu-cong.html?"
                "tu_khoa=&bo_nganh=&tinh_thanh=T%E1%BB%89nh%20%C4%90i%E1%BB%87n%20Bi%C3%AAn"
                "&so=&quan_huyen=X%C3%A3%20M%C6%B0%E1%BB%9Dng%20Toong&phuong_xa=&ma_tt={}&"
                "id_tinh_thanh=13436&id_quan_huyen=18309&id_phuong_xa=undefined&id_so=null&id_bo_nganh=-1")

def extract_code(raw_code):
    parts = raw_code.split(".")
    return ".".join(parts[:2])  

for code in codes:
    short_code = extract_code(code)
    url = url_template.format(short_code)
    print(url)

    qr = qrcode.QRCode(
        version=1,  
        error_correction=qrcode.constants.ERROR_CORRECT_L,  
        box_size=10,
        border=4,  
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white").resize((250, 250))
    img.save(f"qr_{short_code}.png")
