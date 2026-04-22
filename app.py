import streamlit as st
import numpy as np
import pandas as pd

# =========================
# 🎨 CUSTOM CSS (THEME KECE)
# =========================
st.markdown("""
<style>
/* Background utama */
.stApp {
    background: linear-gradient(135deg, #0f172a, #020617);
    color: white;
}

/* Judul */
h1, h2, h3 {
    color: #a78bfa;
    font-weight: 700;
}

/* Card metric */
[data-testid="metric-container"] {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(167,139,250,0.3);
    padding: 15px;
    border-radius: 15px;
    box-shadow: 0 0 15px rgba(167,139,250,0.2);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #020617;
    border-right: 1px solid rgba(167,139,250,0.2);
}

/* Button */
.stButton>button {
    background: linear-gradient(90deg, #7c3aed, #4f46e5);
    color: white;
    border-radius: 10px;
    border: none;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
}

/* Divider */
hr {
    border: 1px solid rgba(167,139,250,0.2);
}
</style>
""", unsafe_allow_html=True)

# =========================
# CONFIG
# =========================
st.set_page_config(
    page_title="Simulasi MODSIM",
    layout="wide"
)

# =========================
# HEADER
# =========================
st.markdown("""
# 🚀 Simulasi Pembagian Lembar Jawaban
### ⚡ Discrete Event Simulation (Single Server Queue)
""")

st.markdown("---")

# =========================
# INPUT
# =========================
st.sidebar.header("⚙️ Parameter Simulasi")

N = st.sidebar.number_input("Jumlah Mahasiswa", 1, 200, 30)
min_time = st.sidebar.number_input("Waktu Minimum", 0.1, 10.0, 1.0)
max_time = st.sidebar.number_input("Waktu Maksimum", 0.1, 10.0, 3.0)
seed = st.sidebar.number_input("Random Seed", value=42)

# =========================
# SIMULASI
# =========================
np.random.seed(seed)
service_times = np.random.uniform(min_time, max_time, N)

start_times = []
finish_times = []
waiting_times = []

current_time = 0

for i in range(N):
    start = current_time
    finish = start + service_times[i]
    waiting = start

    start_times.append(start)
    finish_times.append(finish)
    waiting_times.append(waiting)

    current_time = finish

df = pd.DataFrame({
    "Mahasiswa": range(1, N+1),
    "Waktu Pelayanan": service_times,
    "Mulai Dilayani": start_times,
    "Selesai Dilayani": finish_times,
    "Waktu Tunggu": waiting_times
})

# =========================
# METRICS
# =========================
total_time = finish_times[-1]
avg_waiting = np.mean(waiting_times)
utilization = sum(service_times) / total_time

st.markdown("## 📊 Hasil Simulasi")

c1, c2, c3 = st.columns(3)
c1.metric("⏱️ Total Waktu", f"{total_time:.2f} menit")
c2.metric("⌛ Rata-rata Tunggu", f"{avg_waiting:.2f} menit")
c3.metric("⚡ Utilisasi", f"{utilization*100:.2f}%")

st.markdown("---")

# =========================
# TABEL
# =========================
st.markdown("## 📋 Detail Mahasiswa")
st.dataframe(df, use_container_width=True, height=500)

# =========================
# VISUAL
# =========================
st.markdown("## 📈 Visualisasi")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Distribusi Pelayanan")
    st.bar_chart(df["Waktu Pelayanan"])

with col2:
    st.subheader("Waktu Tunggu")
    st.line_chart(df["Waktu Tunggu"])

# =========================
# VERIFICATION
# =========================
st.markdown("## 🔍 Verification")

if all(start_times[i] >= finish_times[i-1] for i in range(1, N)):
    st.success("✔ FIFO valid (tidak ada overlap)")
else:
    st.error("❌ Model salah (overlap terdeteksi)")

st.markdown("### Event Tracing")
st.table(df.head(5)[["Mahasiswa", "Mulai Dilayani", "Selesai Dilayani"]])

# =========================
# VALIDATION
# =========================
st.markdown("## ✅ Validation")

avg_theory = (min_time + max_time) / 2
est_total = N * avg_theory

st.info(f"""
📌 Rata-rata teoritis: {avg_theory:.2f} menit  
📌 Estimasi total: {est_total:.2f} menit  
📌 Hasil simulasi: {total_time:.2f} menit  
""")

if waiting_times[-1] > waiting_times[0]:
    st.success("✔ Pola antrian valid (meningkat)")
else:
    st.error("❌ Pola tidak sesuai")

# =========================
# FOOTER
# =========================
st.markdown("---")
st.caption("⚡ MODSIM Simulation Engine | Built with Streamlit")