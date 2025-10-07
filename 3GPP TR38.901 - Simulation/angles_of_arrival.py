import numpy as np
import matplotlib.pyplot as plt
from math import pi, log, sqrt
from format_to_graphs import format_scientific


def Azimuthal_AoA(env, sight, power_array, sigma_teta_dict):

    max_power = np.max(power_array)
    teta_list = []
    teta_n = []

    sigma_teta_rad = sigma_teta_dict[env][sight]

    for power in power_array:
        if power == 0:
            teta_list.append(0)
        else:
            teta_list.append(1.42*sigma_teta_rad*sqrt(-log(power/max_power)))

    teta_n_ini = np.array(teta_list)

    signal_samples = np.random.choice([-1, 1], size=len(power_array))
    disturb_samples = np.random.normal(0, sigma_teta_rad/7, size=len(power_array))

    for i in range(0, len(power_array)):
        teta_n.append((signal_samples[i]*teta_n_ini[i])+disturb_samples[i])

    if sight == 'LOS':
        teta_n = teta_n - teta_n[0]

    azimuth_power_disp = np.array([power_array, teta_n])

    return azimuth_power_disp, sigma_teta_rad


def Zenith_ZoA(env, sight, power_array, sigma_fi_dict, zoa_mean=(pi/4)):

    max_power = np.max(power_array)
    fi_list = []
    fi_n = []

    sigma_fi_rad = sigma_fi_dict[env][sight]

    for power in power_array:
        if power == 0:
            fi_list.append(0)
        else:
            fi_list.append(-sigma_fi_rad*log(power/max_power))

    fi_n_ini = np.array(fi_list)

    signal_samples = np.random.choice([-1, 1], size=len(power_array))
    disturb_samples = np.random.normal(0, sigma_fi_rad/7, size=len(power_array))

    for i in range(0, len(power_array)):
        fi_n.append((signal_samples[i]*fi_n_ini[i])+disturb_samples[i])

    if sight == 'LOS':
        fi_n = fi_n - fi_n[0] + zoa_mean

    zenith_power_disp = np.array([power_array, fi_n])

    return zenith_power_disp, sigma_fi_rad


def angle_dispersion_plot(angular_power_disp, env, sight, angle, f_carrier, sigma_angle):

    # --- Cria figura polar ---
    fig, ax = plt.subplots(subplot_kw={'projection': 'polar'}, figsize=(6, 6))

    # ativa escala radial logarítmica
    ax.set_rscale("log")

    # ajusta limites radiais de forma que r_min seja o menor
    r_min = 1e-6
    ax.set_rlim(r_min, 3e0)

    # desenha linha radial + ponto para cada amostra
    for theta, r in zip(angular_power_disp[1], angular_power_disp[0]):
        ax.plot([theta, theta], [r_min, r], color='red', lw=1)   # linha radial (do r_min até r)
        ax.plot(theta, r, 'ro', markersize=5)                    # marcador vermelho

    # ticks angulares em graus (0,30,...,330)
    ax.set_thetagrids(range(0, 360, 30))

    plt.title(
        rf"{env}  |  {sight}  |  {angle}  |  "
        rf"$f_{{c}} = {f_carrier} \, \mathrm{{GHz}}$  |  "
        rf"$\sigma_\{'theta' if angle == 'Azimuth' else 'phi'} \approx {format_scientific(sigma_angle)}$"
    )

    ax.grid(True, which='major') 

    plt.show(block=False)
    plt.pause(1)

    theta_rad = angular_power_disp[1, :]  # exemplo
    potencia = angular_power_disp[0, :]     # exemplo de potência

    # Converter radianos para graus
    theta_deg = np.degrees(theta_rad)

    # Plot tipo "stem" com escala logarítmica no y
    plt.figure(figsize=(8, 4))
    plt.stem(theta_deg, potencia, basefmt=" ", linefmt='k-', markerfmt='k^')

    # Eixo y em escala log
    plt.yscale('log')

    plt.title(
        rf"{env}  |  {sight}  |  {angle}  |  "
        rf"$f_{{c}} = {f_carrier} \, \mathrm{{GHz}}$  |  "
        rf"$\sigma_\{'theta' if angle == 'Azimuth' else 'phi'} \approx {format_scientific(sigma_angle)}$"
    )

    plt.xlabel("Ângulos de chegada em elevação (°)")
    plt.ylabel("Potência")
    plt.grid(True, which='major', linestyle='--', linewidth=0.5)

    plt.show(block=False)
    plt.pause(1)

