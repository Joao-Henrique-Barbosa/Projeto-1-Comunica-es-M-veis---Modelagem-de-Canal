import numpy as np
import matplotlib.pyplot as plt


def channelACF(multipaths_param, kappaTT, sigmaTT):
    rhoTT = 0
    alpha_n_list = multipaths_param[0]
    omega_c = np.sum(alpha_n_list)
    tau_n_list = multipaths_param[1]
    nu_n_list = multipaths_param[2]

    for alpha_n, tau_n, nu_n in zip(alpha_n_list, tau_n_list, nu_n_list):
        rhoTT += alpha_n * np.exp(-1j*2*np.pi*tau_n*kappaTT) * np.exp(1j*2*np.pi*nu_n*sigmaTT)

    return rhoTT / omega_c


def Bc_plot(multipaths_param):
    kappa_vals = np.logspace(0, 10, 10**5)
    rho_kappa = np.abs([channelACF(multipaths_param, kappaTT, 0) for kappaTT in kappa_vals])

    # pontos de cruzamento (mais próximos)
    idx95 = np.argmin(np.abs(rho_kappa - 0.95))
    idx80 = np.argmin(np.abs(rho_kappa - 0.8))
    Bc_95, Bc_80 = kappa_vals[idx95], kappa_vals[idx80]

    plt.figure(figsize=(7, 4))
    plt.semilogx(kappa_vals, rho_kappa, 'b', label="|ρ_TT(κ,0)|")
    plt.axhline(0.95, color='k', linestyle='--')
    plt.axhline(0.8, color='k', linestyle='--')
    plt.axvline(Bc_95, color='r', linestyle=':', label=f"Bc(0.95) ≈ {Bc_95:.2f} Hz")
    plt.axvline(Bc_80, color='g', linestyle=':', label=f"Bc(0.8) ≈ {Bc_80:.2f} Hz")

    plt.title("Banda de Coerência do Canal")
    plt.xlim(kappa_vals.min(), kappa_vals.max())
    plt.ylim(rho_kappa.min()-0.2 if rho_kappa.min()-0.2 > 0 else 0, 1.05)
    plt.xlabel("Desvio de Frequência κ (Hz)")
    plt.ylabel("|ρ_TT(κ,0)|")
    plt.grid(True, which="major")
    plt.legend()
    plt.tight_layout()
    plt.show(block=False)

def Tc_plot(multipaths_param):
    sigma_vals = np.logspace(-6, 0, 10**5)
    rho_sigma = np.abs([channelACF(multipaths_param, 0, sigmaTT) for sigmaTT in sigma_vals])

    # pontos de cruzamento (mais próximos)
    idx95 = np.argmin(np.abs(rho_sigma - 0.95))
    idx80 = np.argmin(np.abs(rho_sigma - 0.8))
    Tc_95, Tc_80 = sigma_vals[idx95], sigma_vals[idx80]

    plt.figure(figsize=(7, 4))
    plt.semilogx(sigma_vals, rho_sigma, 'b', label="|ρ_TT(0,σ)|")
    plt.axhline(0.95, color='k', linestyle='--')
    plt.axhline(0.8, color='k', linestyle='--')
    plt.axvline(Tc_95, color='r', linestyle=':', label=f"Tc(0.95) ≈ {Tc_95*1e3:.2f} ms")
    plt.axvline(Tc_80, color='g', linestyle=':', label=f"Tc(0.8) ≈ {Tc_80*1e3:.2f} ms")
    
    plt.title("Tempo de Coerência do Canal")
    plt.xlim(sigma_vals.min(), sigma_vals.max())
    plt.ylim(rho_sigma.min()-0.2 if rho_sigma.min()-0.2 > 0 else 0, 1.05)
    plt.xlabel("Desvio de Tempo σ (s)")
    plt.ylabel("|ρ_TT(0,σ)|")
    plt.grid(True, which="major")
    plt.legend()
    plt.tight_layout()
    plt.show(block=False)
