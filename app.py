HOC_PHI = 40000
lop = [
 {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
 {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
 {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]

def dang_ky(ma_lop, ma_sv):
 for item in lop:
  if item["ma"] == ma_lop:
   if len(item["ds_sv"]) >= item["si_so"]:
    return False
   if ma_sv in item["ds_sv"]:
    return False

   item["ds_sv"].append(ma_sv)
   return True

 return False

def xem_lop():
 tong_so_sv = 0

 for item in lop:
  so_sv = len(item["ds_sv"])
  tong_so_sv += so_sv
  print(
   f"Mã lớp: {item['ma']} | Tên lớp: {item['ten']} | "
   f"Số sinh viên: {so_sv}/{item['si_so']}"
  )

 return tong_so_sv * HOC_PHI


def chuyen_lop(ma_sv, lop_cu, lop_moi):
 lop_cu_data = None
 lop_moi_data = None

 for item in lop:
  if item["ma"] == lop_cu:
   lop_cu_data = item
  if item["ma"] == lop_moi:
   lop_moi_data = item

 if lop_cu_data is None or lop_moi_data is None:
  return False

 if ma_sv not in lop_cu_data["ds_sv"]:
  return False

 if ma_sv in lop_moi_data["ds_sv"]:
  return False

 if len(lop_moi_data["ds_sv"]) >= lop_moi_data["si_so"]:
  return False

 lop_cu_data["ds_sv"].remove(ma_sv)
 lop_moi_data["ds_sv"].append(ma_sv)
 return True


if __name__ == "__main__":
 print("Đăng ký lớp kỹ năng")