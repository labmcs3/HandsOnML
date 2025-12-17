import ROOT
import numpy as np
from sklearn import metrics
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.neural_network import MLPClassifier
from sklearn.naive_bayes import MultinomialNB
from sklearn.naive_bayes import GaussianNB
import matplotlib.pyplot as plt

# Parametri
csi = 1
lam = 1
sigma0 = 0.5
muH0 = 1.3
muH1 = 1.7
offset = 1e-9

def g(x, y, mu, sigma0=0.5, csi=1, lam=1):
    sigma_x = sigma0 * np.exp(-y / csi)  
    gauss_x = ROOT.TMath.Gaus(x, mu, sigma_x, True) 
    exp_y = (1.0 / lam) * np.exp(-y / lam)  
    return gauss_x * exp_y

# Dati
Train = np.loadtxt("mva_train.txt")
Test = np.loadtxt("mva_test.txt")


TrainData = Train[:, 0:2]
TestData = Test[:, 0:2]
TrainLab = Train[:, 2]
TestLab = Test[:, 2]


# Calcolo likelihood ratio 2D



# NB


# Fisher LDA


# Neural Network MLP

# ROC curve

# AUC

# Plot ROC curve


#plot

