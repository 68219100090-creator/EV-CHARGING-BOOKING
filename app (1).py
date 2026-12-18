import streamlit as st

# ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="EV CHARGING BOOKING",
    page_icon="🔋"
)

# กำหนดราคาค่าชาร์จ
prices = {
    "AC Charger": 5,
    "DC Fast Charger": 8
}

# สร้างพื้นที่เก็บข้อมูลการจอง
if "bookings" not in st.session_state:
    st.session_state.bookings = []

# แสดงหัวข้อเว็บไซต์
st.title("🔋 EV CHARGING BOOKING")
st.write("ระบบจองสถานีชาร์จรถยนต์ไฟฟ้าออนไลน์")

st.divider()

# แสดงประเภทหัวชาร์จ
st.subheader("ประเภทหัวชาร์จ")

col1, col2 = st.columns(2)

with col1:
    st.info("AC Charger")
    st.write("ราคา 5 บาท / หน่วย")

with col2:
    st.info("DC Fast Charger")
    st.write("ราคา 8 บาท / หน่วย")

st.divider()

# แบบฟอร์มจองสถานีชาร์จ
st.subheader("📝 แบบฟอร์มจองสถานีชาร์จ")

name = st.text_input("ชื่อผู้จอง")

phone = st.text_input("เบอร์โทรศัพท์")

car = st.text_input("ทะเบียนรถยนต์")

charger = st.selectbox(
    "เลือกประเภทหัวชาร์จ",
    ["AC Charger", "DC Fast Charger"]
)

station = st.selectbox(
    "เลือกสถานีชาร์จ",
    ["สถานีชาร์จ 1", "สถานีชาร์จ 2", "สถานีชาร์จ 3"]
)

date = st.date_input("วันที่ต้องการจอง")

time = st.selectbox(
    "เลือกเวลาจอง",
    ["08:00 - 09:00",
     "09:00 - 10:00",
     "10:00 - 11:00",
     "11:00 - 12:00",
     "13:00 - 14:00",
     "14:00 - 15:00",
     "15:00 - 16:00"]
)

unit = st.number_input(
    "จำนวนหน่วยไฟฟ้าที่ต้องการชาร์จ (kWh)",
    min_value=1,
    max_value=100,
    value=10
)

# คำนวณราคา
price = prices[charger]
total = price * unit

st.write("ราคาต่อหน่วย:", price, "บาท")
st.write("จำนวนไฟฟ้า:", unit, "kWh")
st.subheader(f"ยอดรวม {total:,} บาท")

st.divider()

# ยืนยันการจอง
if st.button("ยืนยันการจอง"):

    if name.strip() == "" or phone.strip() == "" or car.strip() == "":
        st.error("กรุณากรอกข้อมูลให้ครบถ้วน")

    else:
        booking = {
            "name": name,
            "phone": phone,
            "car": car,
            "charger": charger,
            "station": station,
            "date": str(date),
            "time": time,
            "unit": unit,
            "total": total
        }

        st.session_state.bookings.append(booking)

        st.success("จองสถานีชาร์จเรียบร้อยแล้ว!")

        st.subheader("📋 สรุปรายการจอง")

        st.write("ชื่อผู้จอง:", name)
        st.write("เบอร์โทรศัพท์:", phone)
        st.write("ทะเบียนรถ:", car)
        st.write("ประเภทหัวชาร์จ:", charger)
        st.write("สถานีชาร์จ:", station)
        st.write("วันที่จอง:", date)
        st.write("เวลาจอง:", time)
        st.write("จำนวนไฟฟ้า:", unit, "kWh")
        st.success(f"ยอดชำระ {total:,} บาท")

st.divider()

# แสดงประวัติการจอง
st.subheader("📑 ประวัติการจอง")

if len(st.session_state.bookings) == 0:
    st.info("ยังไม่มีรายการจอง")

else:
    for i, booking in enumerate(st.session_state.bookings):
        with st.expander(f"รายการจองที่ {i+1}"):

            st.write("ชื่อผู้จอง:", booking["name"])
            st.write("ทะเบียนรถ:", booking["car"])
            st.write("สถานีชาร์จ:", booking["station"])
            st.write("ประเภทหัวชาร์จ:", booking["charger"])
            st.write("วันที่:", booking["date"])
            st.write("เวลา:", booking["time"])
            st.write("ยอดชำระ:", booking["total"], "บาท")

st.caption("EV CHARGING BOOKING SYSTEM")
