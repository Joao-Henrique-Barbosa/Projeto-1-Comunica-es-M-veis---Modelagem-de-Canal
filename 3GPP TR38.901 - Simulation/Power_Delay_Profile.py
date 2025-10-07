import numpy as np
import math
import matplotlib.pyplot as plt
from format_to_graphs import format_scientific


def Calc_Rice(mean, std_dev):

    rice_log = np.random.normal(mean, std_dev)
    rice_lin = 10**(rice_log/10)

    return rice_lin


def Multipath_Power(sight, r_tau, sigma_tau, sigma_si, rice_factor, multipaths):

    alpha2_pre = []
    alpha2_n = []

    avg_tau_n = 0
    sum_sigma_tau = 0
    exp_mean = r_tau*sigma_tau

    tau_n_pre = np.random.exponential(exp_mean, multipaths)
    tau_n = np.sort(tau_n_pre - np.min(tau_n_pre))      # Generate multipaths delays component

    si_n = np.random.normal(0, sigma_si, multipaths)    # Generate multipaths shadowing component

    # Calculates the multipath power based on the previously defined components
    for s in range(0, multipaths):
        alpha2_pre.append(math.exp((-tau_n[s])*(r_tau-1)/(r_tau*sigma_tau))*(10**(-si_n[s]/10)))

    # Normalization for unity gain on LOS scenario
    if sight == 'LOS':
        impedance_pre = np.sum(alpha2_pre[1:])
        for p in alpha2_pre:
            alpha2_n.append(p/((rice_factor+1)*impedance_pre))

        alpha2_n[0] = rice_factor/(rice_factor + 1)

    # Normalization for unity gain on NLOS scenario
    elif sight == 'NLOS':
        impedance_pre = np.sum(alpha2_pre)
        for p in alpha2_pre:
            alpha2_n.append(p/impedance_pre)

    # Power Delay Profile
    pdp = np.array([alpha2_n, tau_n])

    # Calcutates the average delay based on the delay and power components
    for power, delay in zip(pdp[0], pdp[1]):
        avg_tau_n += (power * delay)

    # Calculates sigma_tau based on the average delay and the delay and power components
    for power, delay in zip(pdp[0], pdp[1]):
        sum_sigma_tau += power * (delay-avg_tau_n)**2
    cal_sigma_tau = math.sqrt(sum_sigma_tau)

    print(f'Average delay = {avg_tau_n}')
    print(f'sigma_tau Generated = {sigma_tau}')
    print(f'sigma_tau Calculated = {cal_sigma_tau}')
    return pdp


def pdp_plot(env, sight, pdp, f_carrier, sigma_tau):

    x = pdp[1, :]*1e6
    y = pdp[0, :]

    ymin = np.min(y[y != 0])*0.1

    plt.figure(figsize=(8, 4))

    # demais setas
    plt.vlines(x[1:], ymin=ymin, ymax=y[1:], colors='k', clip_on=False)
    plt.scatter(x[1:], y[1:], marker="^", color="k", clip_on=False)

    # primeira seta destacada
    if sight == 'LOS':
        plt.vlines(x[0], ymin=ymin, ymax=y[0], colors='b', clip_on=False)
        plt.scatter(x[0], y[0], marker="^", color="b", s=80, clip_on=False)

    # Escala log no eixo y
    plt.yscale("log")

    plt.xlim(0, np.max(x)*1.2)
    plt.ylim(ymin, 1e0)

    # Rótulos
    plt.xlabel("Domínio de Atraso – τ (μs)")
    plt.ylabel("PDP")

    plt.title(
        rf"{env}  |  {sight}  |  "
        rf"$f_{{c}} = {f_carrier} \, \mathrm{{GHz}}$  |  "
        rf"$\sigma_\tau \approx {format_scientific(sigma_tau)}$"
    )

    plt.grid(True, which="major", ls=":")
    plt.show(block=False)
    
    plt.pause(0.5)
