import streamlit as st
import pandas as pd
import os

# --- MOCKUP FUNCTION (Logika Perhitungan) ---
# Bagian ini memastikan kode bisa jalan tanpa file eksternal
def audit_code_development(devs, hours, days):
    # Simulasi: Semakin banyak dev & jam, semakin tinggi energi
    total_hours = devs * hours * days
    energy_kwh = total_hours * 0.12  # Faktor efisiensi laptop/PC
    carbon_kg = energy_kwh * 0.5     # Faktor emisi grid listrik
    return energy_kwh, carbon_kg

def audit_ai_training(power, hours, count):
    # Simulasi AI Training
    total_energy = power * hours * count
    carbon_kg = total_energy * 0.45 
    return total_energy, carbon_kg

# =========================
# 1. PAGE CONFIGURATION
# =========================
st.set_page_config(
    page_title="From Code to Carbon",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================
# 2. CUSTOM CSS (DARK NAVY / BIRU TUA THEME)
# =========================
st.markdown("""
<style>
    /* Import Font Inter */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    /* Global Text & Background */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
        color: #e2e8f0; /* Text Light Grey */
    }
    
    /* Main Background - Biru Tua Gelap */
    .stApp {
        background-color: #0f172a; 
        background-image: radial-gradient(#1e293b 1px, transparent 1px);
        background-size: 20px 20px;
    }

    /* Header Styling */
    .main-header {
        text-align: center;
        padding: 2rem 0;
        margin-bottom: 2rem;
    }
    
    h1 {
        background: linear-gradient(to right, #38bdf8, #818cf8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        letter-spacing: -0.5px;
    }
    
    h3 {
        color: #38bdf8; /* Sky Blue */
        font-weight: 600;
        font-size: 1.1rem;
    }

    /* Tabs Styling - Dark Mode Pills */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #1e293b;
        padding: 10px;
        border-radius: 50px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);
        display: inline-flex;
        margin-bottom: 2rem;
        border: 1px solid #334155;
    }

    .stTabs [data-baseweb="tab"] {
        height: 40px;
        border-radius: 20px;
        border: none;
        color: #94a3b8;
        font-weight: 600;
        background-color: transparent;
        padding: 0 24px;
    }

    .stTabs [aria-selected="true"] {
        background-color: #0ea5e9; /* Bright Blue */
        color: white;
        box-shadow: 0 0 15px rgba(14, 165, 233, 0.4);
    }

    /* Inputs Styling (Dark Theme) */
    .stNumberInput input {
        background-color: #1e293b !important; /* Dark Blue Card */
        border: 1px solid #334155 !important;
        border-radius: 12px !important;
        color: #f8fafc !important; /* White Text */
    }
    
    .stNumberInput input:focus {
        border-color: #38bdf8 !important;
        box-shadow: 0 0 0 2px rgba(56, 189, 248, 0.2) !important;
    }
    
    label {
        color: #cbd5e1 !important;
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #0ea5e9 0%, #2563eb 100%);
        color: white;
        font-weight: 600;
        border-radius: 12px;
        padding: 0.6rem 2rem;
        border: none;
        width: 100%;
        transition: all 0.3s ease;
        box-shadow: 0 4px 6px -1px rgba(14, 165, 233, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 15px -3px rgba(14, 165, 233, 0.5);
    }

    /* Metric Cards */
    [data-testid="metric-container"] {
        background-color: #1e293b;
        border: 1px solid #334155;
        border-left: 5px solid #38bdf8;
        border-radius: 10px;
        padding: 15px 20px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.2);
    }
    
    [data-testid="metric-container"] label {
        color: #94a3b8;
        font-size: 0.85rem;
    }
    
    [data-testid="metric-container"] div[data-testid="stMetricValue"] {
        color: #38bdf8;
        font-weight: 700;
        font-size: 1.8rem;
    }

    /* Download Button */
    div.stDownloadButton > button {
        background: #0f172a;
        color: #38bdf8;
        border: 2px solid #38bdf8;
    }
    div.stDownloadButton > button:hover {
        background: #1e293b;
        color: #7dd3fc;
    }
    
    /* Success Message */
    .stAlert {
        background-color: #1e293b;
        color: #38bdf8;
        border: 1px solid #334155;
    }

</style>
""", unsafe_allow_html=True)

# =========================
# HEADER AREA
# =========================
col_spacer, col_head, col_spacer2 = st.columns([1, 2, 1])
with col_head:
    st.markdown("""
        <div class='main-header'>
            <h1>⚡ From Code to Carbon</h1>
            <p style='color: #94a3b8; font-size: 1.1rem;'>
                Kalkulator Jejak Karbon Digital (Dark Mode Edition)
            </p>
        </div>
    """, unsafe_allow_html=True)

# =========================
# CONTENT CONTAINER
# =========================
with st.container():
    # Tabs Navigasi
    tab_code, tab_ai = st.tabs(["💻 Code Development", "🤖 AI Training"])

    # --- TAB 1: CODE DEVELOPMENT ---
    with tab_code:
        st.markdown("<br>", unsafe_allow_html=True)
        
        col_input, col_result = st.columns([1, 1.2], gap="large")
        
        with col_input:
            st.markdown("### ⚙️ Parameter Proyek")
            st.caption("Masukkan detail tim pengembang Anda di sini.")
            
            c1, c2 = st.columns(2)
            with c1:
                num_devs = st.number_input("Jumlah Developer", min_value=1, value=3)
            with c2:
                hours_per_day = st.number_input("Jam Kerja/Hari", min_value=1, value=8)
            
            days = st.number_input("Total Hari Kerja", min_value=1, value=22)
            
            st.markdown("---")
            calc_btn = st.button("Hitung Jejak Karbon", key="btn_code")

        with col_result:
            st.markdown("### 📊 Hasil Analisis")
            
            if calc_btn:
                energy, carbon = audit_code_development(num_devs, hours_per_day, days)
                
                # Metrics
                m1, m2 = st.columns(2)
                with m1:
                    st.metric("Total Energi", f"{energy:.2f} kWh")
                with m2:
                    st.metric("Emisi Karbon", f"{carbon:.2f} kgCO₂")

                st.success("✅ Audit selesai. Data siap diunduh.")

                # Data Handling
                result = {
                    "Kategori": "Code Development",
                    "Developer": num_devs,
                    "Jam per Hari": hours_per_day,
                    "Hari Kerja": days,
                    "Energi (kWh)": energy,
                    "Karbon (kg CO2)": carbon
                }
                df = pd.DataFrame([result])
                
                # Logic Save File Aman (Anti Error CSV)
                os.makedirs("data", exist_ok=True)
                file_path = "data/audit_history.csv"
                
                if not os.path.exists(file_path):
                    df.to_csv(file_path, index=False)
                else:
                    try:
                        # Cek file rusak atau tidak
                        pd.read_csv(file_path, nrows=1)
                        df.to_csv(file_path, mode="a", header=False, index=False)
                    except Exception:
                        # Jika rusak, timpa baru
                        df.to_csv(file_path, index=False)

                st.download_button(
                    "📥 Unduh CSV",
                    df.to_csv(index=False),
                    "audit_code.csv",
                    "text/csv",
                    use_container_width=True
                )
            else:
                st.info("👈 Masukkan data di sebelah kiri lalu klik tombol Hitung.")

    # --- TAB 2: AI TRAINING ---
    with tab_ai:
        st.markdown("<br>", unsafe_allow_html=True)
        
        col_input_ai, col_result_ai = st.columns([1, 1.2], gap="large")
        
        with col_input_ai:
            st.markdown("### ⚙️ Konfigurasi Hardware")
            st.caption("Spesifikasi infrastruktur pelatihan model.")
            
            gpu_power = st.number_input("Daya GPU (kW)", min_value=0.1, value=0.3, step=0.1)
            
            c3, c4 = st.columns(2)
            with c3:
                gpu_count = st.number_input("Jumlah GPU", min_value=1, value=1)
            with c4:
                training_hours = st.number_input("Durasi (Jam)", min_value=1, value=24)
                
            st.markdown("---")
            calc_ai_btn = st.button("Hitung Jejak Karbon", key="btn_ai")

        with col_result_ai:
            st.markdown("### 📊 Hasil Analisis")
            
            if calc_ai_btn:
                energy, carbon = audit_ai_training(gpu_power, training_hours, gpu_count)
                
                m3, m4 = st.columns(2)
                with m3:
                    st.metric("Total Energi", f"{energy:.2f} kWh")
                with m4:
                    st.metric("Emisi Karbon", f"{carbon:.2f} kgCO₂")

                st.success("✅ Audit AI selesai.")

                # Save Data Logic
                result = {
                    "Kategori": "AI Training",
                    "Daya GPU (kW)": gpu_power,
                    "Durasi": training_hours,
                    "Jml GPU": gpu_count,
                    "Energi (kWh)": energy,
                    "Karbon (kg CO2)": carbon
                }
                df = pd.DataFrame([result])
                
                os.makedirs("data", exist_ok=True)
                file_path = "data/audit_history.csv"
                
                if not os.path.exists(file_path):
                    df.to_csv(file_path, index=False)
                else:
                    try:
                        pd.read_csv(file_path, nrows=1)
                        df.to_csv(file_path, mode="a", header=False, index=False)
                    except Exception:
                        df.to_csv(file_path, index=False)

                st.download_button(
                    "📥 Unduh CSV",
                    df.to_csv(index=False),
                    "audit_ai.csv",
                    "text/csv",
                    use_container_width=True
                )
            else:
                st.info("👈 Masukkan spesifikasi hardware lalu klik tombol Hitung.")

# Footer
st.markdown("""
<div style='text-align: center; margin-top: 50px; color: #64748b; font-size: 0.8rem;'>
    From Code to Carbon © 2025 • Green Computing Initiative
</div>
""", unsafe_allow_html=True)