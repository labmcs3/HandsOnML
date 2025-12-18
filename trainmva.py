import numpy as np
from sklearn import metrics, discriminant_analysis, neural_network, naive_bayes
import matplotlib.pyplot as plt

# Parametri
muH0, muH1 = 1.3, 1.7

def g(x, y, mu, sigma0=0.5, csi=1, lam=1):
    sigma_x = sigma0 * np.exp(-y / csi)
    gauss_x = 1/(sigma_x*np.sqrt(2*np.pi)) * np.exp(-0.5*((x-mu)/sigma_x)**2)
    exp_y = (1/lam) * np.exp(-y / lam)
    return gauss_x * exp_y

# Lettura dei file
Train = np.loadtxt("mva_train.txt")
Test  = np.loadtxt("mva_test.txt")
TrainData, TrainLab = Train[:, :2], Train[:, 2]
TestData, TestLab   =  Test[:, :2],  Test[:, 2]

# Likelihood ratio 2D (Ideale da Lemma NP)


# Classificatori


# ROC curves e plot

# ROC curves

# Plot Scores
