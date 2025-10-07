import numpy as np
import matplotlib.pyplot as plt
from math import pi, cos, sin
from format_to_graphs import format_scientific


def doppler_shift(speed, f_carrier, arrival_direction, teta_v=pi/4, fi_v=pi/4):

    nu_v_list = []
    wave_len = 3e-1/f_carrier
    f_base = speed/wave_len
    speed_vector = np.array([cos(teta_v)*sin(fi_v), sin(teta_v)*sin(fi_v), cos(fi_v)])

    for teta_n, fi_n in zip(arrival_direction[0], arrival_direction[1]):
        arrival_vector = np.array([cos(teta_n)*sin(fi_n), sin(teta_n)*sin(fi_n), cos(fi_n)])
        nu_v_list.append(f_base*np.dot(arrival_vector, speed_vector))

    return np.array(nu_v_list), f_base


def doppler_dispersion_plot(power, doppler_f, env, sight, f_carrier, f_base):

    
    # Plot tipo "stem" com escala logarítmica no y
    plt.figure(figsize=(8, 4))
    plt.stem(doppler_f, power, basefmt=" ", linefmt='k-', markerfmt='k^')

    # Eixo y em escala log
    plt.yscale('log')

    # Labels
    plt.title(
        rf"{env}  |  {sight}  |  "
        rf"$f_{{c}} = {f_carrier} \, \mathrm{{GHz}}$  |  "
        rf"$\frac{{v_{{rx}}}}{{\lambda}} \approx {format_scientific(f_base)} Hz$"
    )
    plt.xlabel("Desvio Doppler (Hz)")
    plt.ylabel("Potência")
    plt.grid(True, which='major', linestyle='--', linewidth=0.5)

    plt.show(block=False)
    plt.pause(1)