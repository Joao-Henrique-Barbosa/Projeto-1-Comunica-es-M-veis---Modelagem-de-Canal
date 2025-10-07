import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from Multipath_DS import DS_hist_plot
from RV_def_stats import RV_calc_stats, DS_mean_plot
from Power_Delay_Profile import Calc_Rice, pdp_plot, Multipath_Power
from angles_of_arrival import Azimuthal_AoA, Zenith_ZoA, angle_dispersion_plot
from doppler_shift import doppler_shift, doppler_dispersion_plot
from sent_signal import sent_signal_gen
from received_signal import received_signal_gen
from SR_signals_plot import signals_plot
from Channel_ACF import Bc_plot, Tc_plot


def Delay_gen(f_carrier, env, sight, time_samples=10**5, multipaths=100, speed=5, pulse_width=1e-4):

    DS_sigma_tau_dict, r_tau_dict, sigma_si_dict, rice_factor_dict, sigma_teta_dict, sigma_fi_dict = RV_calc_stats(f_carrier)

    DS_mean_plot(env, sight)

    DS_hist_plot(env, sight, r_tau_dict[env][sight], DS_sigma_tau_dict[env][sight], f_carrier)

    if sight == 'NLOS':
        rice_factor = 0
    else:
        rice_factor = Calc_Rice(rice_factor_dict[env][sight]['mean'], rice_factor_dict[env][sight]['std_dev'])

    sigma_tau = DS_sigma_tau_dict[env][sight]

    pdp_array = Multipath_Power(sight, r_tau_dict[env][sight], sigma_tau, sigma_si_dict[env][sight], rice_factor, multipaths)
    pdp_plot(env, sight, pdp_array, f_carrier, sigma_tau)

    azimuth_power_disp, sigma_teta = Azimuthal_AoA(env, sight, pdp_array[0], sigma_teta_dict)
    zenith_power_disp, sigma_fi = Zenith_ZoA(env, sight, pdp_array[0], sigma_fi_dict)
    angle_dispersion_plot(azimuth_power_disp, env, sight, 'Azimuth', f_carrier, sigma_teta)
    angle_dispersion_plot(zenith_power_disp, env, sight, 'Zenith', f_carrier, sigma_fi)

    arrival_direction = np.array([azimuth_power_disp[1], zenith_power_disp[1]])

    speeds = [5, 50]

    for s in speeds:
        speed = s
        doppler_f, f_base = doppler_shift(speed, f_carrier, arrival_direction)
        doppler_dispersion_plot(pdp_array[0], doppler_f, env, sight, f_carrier, f_base)

        channel_param = np.array([pdp_array[0], pdp_array[1], doppler_f])

        s_t = sent_signal_gen(pulse_width, time_samples)

        sr_signals = received_signal_gen(channel_param, s_t, f_carrier, pulse_width)

        signals_plot(sr_signals, pulse_width, sigma_tau, env, sight, f_carrier)

        Bc_plot(channel_param)
        Tc_plot(channel_param)


params = [
    (3, 'UMA', 'NLOS'),
    (3, 'UMA', 'NLOS')  
]


with PdfPages('./testes/APRESENTACAO_UMA_NLOS_EFEITO_DOPPLER.pdf') as pdf:
    for f_carrier, env, sight in params:
        Delay_gen(f_carrier, env, sight)

        # Salva todas as figuras abertas da execução da função
        figs = [plt.figure(n) for n in plt.get_fignums()]  # obtém todas as figuras abertas
        for fig in figs:
            pdf.savefig(fig)   # salva cada figura no PDF
        plt.close('all')       # fecha todas para não sobrepor na próxima execução
