import numpy as np
from math import log10, pi
from matplotlib import pyplot as plt

'''
This code defines the Root Mean Square - Delay Spread based on 3GPP TR 38.901
model and it's parameters
'''

# 0,5 ≤ f_carrier ≥ 100 (GHz)
# f_carrier = float

# Dict to store statistcs parameters for each environment


def RV_calc_stats(f_carrier):

    # Statistical paremeters for sigma tau (RMS-DS) based on f_carrier and the environment
    DS_stats = {
        "UMI": {
            "LOS": {
                "mean": -0.24 * log10(1 + f_carrier) - 7.14,
                "std_dev": 0.38
            },
            "NLOS": {
                "mean": -0.24 * log10(1 + f_carrier) - 6.83,
                "std_dev": 0.16 * log10(1 + f_carrier) + 0.28
            }
        },
        "UMA": {
            "LOS": {
                "mean": (-0.0963 * log10(1 + f_carrier) - 6.955),
                "std_dev": 0.66
            },
            "NLOS": {
                "mean": (-0.204 * log10(1 + f_carrier) - 6.28),
                "std_dev": 0.39
            }
        }
    }

    # Dict to get the actual value of sigma tau for each environment
    DS_sigma_tau_dict = {
        "UMI": {
            "LOS": None,
            "NLOS": None
        },
        "UMA": {
            "LOS": None,
            "NLOS": None
        }
    }
    '''
        The statistical parameters are used to generate a Gaussian distribution
        and draw a random sample from it, which is converted to a linear scale.
    '''
    for envs, types_sight in DS_stats.items():
        for sights, stats in types_sight.items():
            sigma_tau_log = np.random.normal(stats["mean"], stats["std_dev"])
            DS_sigma_tau_dict[envs][sights] = 10**sigma_tau_log

    '''
        r tau is a proportionality factor that's going to be used to plot
        the delay spread histogram
    '''

    r_tau_dict = {
        "UMI": {
            "LOS": 3,
            "NLOS": 2.1
        },
        "UMA": {
            "LOS": 2.5,
            "NLOS": 2.3
        }

    }

    sigma_si_dict = {
        "UMI": {
            "LOS": 4,
            "NLOS": 7.82
        },
        "UMA": {
            "LOS": 4,
            "NLOS": 6
        }
    }

    rice_factor_dict = {
        "UMI": {
            "LOS": {
                "mean": 9,
                "std_dev": 5
            },
            "NLOS": {
                "mean": 0,
                "std_dev": 0
            }
        },
        "UMA": {
            "LOS": {
                "mean": 9,
                "std_dev": 3.5
            },
            "NLOS": {
                "mean": 0,
                "std_dev": 0
            }
        }
    }

    sigma_teta_stats = {
        "UMI": {
            "LOS": {
                "mean": (-0.08 * log10(1 + f_carrier) + 1.73),
                "std_dev": (0.014 * log10(1 + f_carrier) + 0.28)
            },
            "NLOS": {
                "mean": (-0.08 * log10(1 + f_carrier) + 1.81),
                "std_dev": (0.05 * log10(1 + f_carrier) + 0.3)
            }
        },
        "UMA": {
            "LOS": {
                "mean": 1.81,
                "std_dev": 0.2
            },
            "NLOS": {
                "mean": (-0.27 * log10(f_carrier) + 2.08),
                "std_dev": 0.11
            }
        }
    }

    sigma_teta_dict = {
        "UMI": {
            "LOS": None,
            "NLOS": None
        },
        "UMA": {
            "LOS": None,
            "NLOS": None
        }
    }

    for envs, sights_type in sigma_teta_stats.items():
        for sights, stats in sights_type.items():
            sigma_teta_log = np.random.normal(stats["mean"], stats["std_dev"])
            sigma_teta_dict[envs][sights] = (10**sigma_teta_log)*pi/180

    sigma_fi_stats = {
        "UMI": {
            "LOS": {
                "mean": (-0.1 * log10(1 + f_carrier) + 0.73),
                "std_dev": (-0.04 * log10(1 + f_carrier) + 0.34)
            },
            "NLOS": {
                "mean": (-0.04 * log10(1 + f_carrier) + 0.92),
                "std_dev": (-0.07 * log10(1 + f_carrier) + 0.41)
            }
        },
        "UMA": {
            "LOS": {
                "mean": 0.95,
                "std_dev": 0.16
            },
            "NLOS": {
                "mean": (-0.3236 * log10(f_carrier) + 1.512),
                "std_dev": 0.16
            }
        }
    }

    sigma_fi_dict = {
        "UMI": {
            "LOS": None,
            "NLOS": None
        },
        "UMA": {
            "LOS": None,
            "NLOS": None
        }
    }

    for envs, sights_type in sigma_fi_stats.items():
        for sights, stats in sights_type.items():
            sigma_fi_log = np.random.normal(stats["mean"], stats["std_dev"])
            sigma_fi_dict[envs][sights] = (10**sigma_fi_log)*pi/180

    return DS_sigma_tau_dict, r_tau_dict, sigma_si_dict, rice_factor_dict, sigma_teta_dict, sigma_fi_dict


def DS_mean_plot(env, sight):
    # Cria um vetor de frequências (GHz)
    f_carrier = np.linspace(0.5, 100, 10**5)
    
    # Extrai a equação de média do dicionário e avalia
    # Usamos np.log10 no lugar de log10 para operar sobre arrays
    if env == "UMA" and sight == "NLOS":
        mean = -0.204 * np.log10(1 + f_carrier) - 6.28
    elif env == "UMA" and sight == "LOS":
        mean = -0.0963 * np.log10(1 + f_carrier) - 6.955
    elif env == "UMI" and sight == "LOS":
        mean = -0.24 * np.log10(1 + f_carrier) - 7.14
    elif env == "UMI" and sight == "NLOS":
        mean = -0.24 * np.log10(1 + f_carrier) - 6.83
    else:
        raise ValueError("Cenário ou condição inválidos!")

    # Converte o valor médio para unidades mais intuitivas (segundos)
    DS = (10 ** mean) * 10 ** 6

    # Plota o gráfico
    plt.figure(figsize=(7, 4))
    plt.semilogx(f_carrier, DS, 'b', lw=2)

    plt.title(f"Média do espalhamento de atraso - {env}-{sight}")
    plt.xlabel("Frequência da portadora $f_c$ (GHz)")
    plt.ylabel("$\\mu_{\\sigma\\tau}$ (ms)")

    plt.xlim(0.5, 100)
    plt.grid(True, which='both', linestyle='--', linewidth=0.5)

    plt.show(block=False)