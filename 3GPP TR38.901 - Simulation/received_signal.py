import numpy as np


def received_signal_gen(multipaths_param, send_signal, f_carrier, pulse_width):

    i = 0

    f_carrier = f_carrier*(10**9)
    alpha_n_list = np.sqrt(multipaths_param[0])
    tau_n_list = multipaths_param[1]
    nu_n_list = multipaths_param[2]

    r_t = np.empty(len(send_signal[1]))

    for t in send_signal[1]:
        r = 0

        for alpha_n, tau_n, nu_n in zip(alpha_n_list, tau_n_list, nu_n_list):

            t_delay = t - tau_n
            s_delayed = 1 if t_delay >= 0 and t_delay <= pulse_width else 0

            phase = np.exp(-1j * 2 * np.pi * (((f_carrier + nu_n) * tau_n) - (nu_n * t)))

            r += (alpha_n * phase * s_delayed)

        r_t[i] = np.abs(r)
        i += 1

    sr_signals = np.array([send_signal[0], r_t, send_signal[1]])

    return sr_signals
