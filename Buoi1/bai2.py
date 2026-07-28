raw_cart = [
  {"id": "SP1", "ten": "Áo sơ mi nam", "gia": 150000, "sl": 2, "danh_muc": "Thời trang", "tong_tien": 300000},
  {"id": "SP2", "ten": "Quần tây", "gia": 250000, "sl": 1, "danh_muc": "Thời trang", "tong_tien": 250000},
  {"id": "SP3", "ten": "Giày thể thao", "gia": 450000, "sl": 1, "danh_muc": "Giày dép", "tong_tien": 450000},
  {"id": "SP5", "ten": "Áo khoác", "gia": 320000, "sl": 1, "danh_muc": "Thời trang", "tong_tien": 320000}
]

danh_muc_duy_nhat = {item["danh_muc"] for item in raw_cart}

san_pham_tren_200k = [item["ten"] for item in raw_cart if item["tong_tien"] > 200000]

print(f"Danh mục duy nhất (Set):\n{danh_muc_duy_nhat}\n")
print(f"Sản phẩm > 200k (List Comprehension): {san_pham_tren_200k}")
