import matplotlib.pyplot as plt
import numpy as np
from format_to_graphs import format_scientific


'''
DS_plot_hist generates samples form a exponential distribution that has
mean equal to (r tau * sigma tau) and plots a histogram
'''


def DS_hist_plot(env, sight, r_tau, sigma_tau, f_carrier, samples=10**5):

    exp_mean = r_tau * sigma_tau
    # gerar atrasos
    tau = np.random.exponential(exp_mean, size=samples)

    # print(tau)
    # normalizar apenas pelo menor valor global
    tau_n = tau - np.min(tau)

    # converter para microssegundos
    tau_all_us = tau_n * 1e6
    exp_mean_us = exp_mean * 1e6

    # histograma
    plt.figure(figsize=(8, 4))
    plt.hist(tau_all_us, bins=100, density=True,
             alpha=1.0, color='steelblue', edgecolor='black', label="Histograma")

    # distribuição teórica
    x = np.linspace(0, np.max(tau_all_us), 10**4)
    pdf = (1/exp_mean_us) * np.exp(-x/exp_mean_us)
    plt.plot(x, pdf, 'r-', linewidth=2, label="Distribuição teórica")

    plt.title(
        rf"{env}  |  {sight}  |  "
        rf"$f_{{c}} = {f_carrier} \, \mathrm{{GHz}}$  |  "
        rf"$\sigma_\tau \approx {format_scientific(sigma_tau)}$"
    )

    plt.xlim(0, np.max(tau_all_us))
    plt.xlabel(r"Atraso ($\mu s$)")
    plt.ylabel("Distribuição")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.show(block=False)

