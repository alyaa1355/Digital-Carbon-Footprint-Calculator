# carbon_calculator.py
# ======================================
# Digital Carbon Footprint Calculator
# From Code to Carbon
# ======================================

# Faktor emisi listrik Indonesia (PLN)
# Satuan: kg CO2 per kWh
EMISSION_FACTOR_ID = 0.82


# --------------------------------------
# FUNGSI DASAR
# --------------------------------------
def calculate_energy(power_kw, hours):
    """
    Menghitung konsumsi energi listrik (kWh)
    """
    return power_kw * hours


def calculate_carbon(energy_kwh, emission_factor=EMISSION_FACTOR_ID):
    """
    Menghitung emisi karbon (kg CO2)
    """
    return energy_kwh * emission_factor


# --------------------------------------
# AUDIT 1: CODE DEVELOPMENT
# --------------------------------------
def audit_code_development(num_devs, hours_per_day, days):
    """
    Audit karbon aktivitas pengembangan kode
    Asumsi:
    - 1 developer menggunakan laptop + monitor ≈ 0.3 kW
    """
    power_per_dev = 0.3  # kW
    total_power = num_devs * power_per_dev
    total_hours = hours_per_day * days

    energy = calculate_energy(total_power, total_hours)
    carbon = calculate_carbon(energy)

    return energy, carbon


# --------------------------------------
# AUDIT 2: AI MODEL TRAINING
# --------------------------------------
def audit_ai_training(gpu_power_kw, training_hours, gpu_count):
    """
    Audit karbon untuk training model AI
    Parameter:
    - gpu_power_kw : konsumsi daya 1 GPU (kW)
    - training_hours : durasi training (jam)
    - gpu_count : jumlah GPU
    """
    total_power = gpu_power_kw * gpu_count
    energy = calculate_energy(total_power, training_hours)
    carbon = calculate_carbon(energy)

    return energy, carbon


# --------------------------------------
# AUDIT 3: CLOUD / SERVER COMPUTATION
# --------------------------------------
def audit_cloud_computation(server_power_kw, hours):
    """
    Audit karbon penggunaan server / cloud
    """
    energy = calculate_energy(server_power_kw, hours)
    carbon = calculate_carbon(energy)

    return energy, carbon
