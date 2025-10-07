import numpy as np
# import matplotlib.pyplot as plt


def sent_signal_gen(delta_t, Nt):
    # vetor de tempo entre 0 e 5*delta_t
    t = np.linspace(0, 10*delta_t, Nt)

    # cria pulso retangular com atraso tau
    s = np.where((t >= 0) & (t < delta_t), 1.0, 0.0)

    return np.array([s, t])
