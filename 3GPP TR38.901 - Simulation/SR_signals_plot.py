import matplotlib.pyplot as plt
import numpy as np
from format_to_graphs import format_scientific


def signals_plot(sr_signals, pulse_width, sigma_tau, env, sight, f_carrier):

    t = sr_signals[2]
    sinal_tx = sr_signals[0]
    sinal_rx = sr_signals[1]

    plt.figure(figsize=(8,5))
    plt.plot(t, np.abs(sinal_tx), label='Sinal Transmitido', color='blue', linewidth=2)
    plt.plot(t, np.abs(sinal_rx), label='Sinal Recebido', color='red', linewidth=1)

    # Legenda
    plt.legend()

    # Título e rótulos
    plt.title(
        rf"{env}  |  {sight}  |  "
        rf"$f_{{c}} = {f_carrier}\, \mathrm{{GHz}}$  |  "
        rf"$\delta t = {format_scientific(pulse_width)}\, \mathrm{{s}}$  |  "
        rf"$B_w \approx \frac{{2}}{{{format_scientific(pulse_width)}}}\, \mathrm{{Hz}}$  |  "
        rf"$\sigma_\tau \approx {format_scientific(sigma_tau)}\, \mathrm{{s}}$"
    )
    plt.xlabel(r'Tempo absoluto – $t$(s)')
    plt.ylabel(r"$|\tilde{r} (t)|$")

    # Grade
    plt.grid(True)

    # Limites do eixo x se quiser focar em 0 a 5*delta_t
    xticks = [i*pulse_width for i in range(11)]       # 0 até 5*delta_t
    xtick_labels = [f"{i}δt" if i>0 else "0" for i in range(11)]
    plt.xticks(xticks, xtick_labels)

    plt.xlim(0, 5*pulse_width)

    plt.show(block=False)
