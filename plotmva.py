import ROOT
import numpy as np
import time
import sys

hx1_0  = ROOT.TH1D("hx1_H0","",50,0,3)
hx1_1  = ROOT.TH1D("hx1_H1","",50,0,3)
hx2_0  = ROOT.TH1D("hx2_H0","",50,0,5)
hx2_1  = ROOT.TH1D("hx2_H1","",50,0,5)
hx2D_0 = ROOT.TH2D("h2D_H0","",50,0,3,50,0,5)
hx2D_1 = ROOT.TH2D("h2D_H1","",50,0,3,50,0,5)

vx1,vx2,vlab = np.loadtxt("mva_train.txt",unpack=True)

vx1_0 = vx1[vlab==0] 
vx2_0 = vx2[vlab==0] 
vx1_1 = vx1[vlab==1] 
vx2_1 = vx2[vlab==1] 

for vx in vx1_0:
    hx1_0.Fill(vx)
for vx in vx2_0:
    hx2_0.Fill(vx)
for vx in vx1_1:
    hx1_1.Fill(vx)
for vx in vx2_1:
    hx2_1.Fill(vx)

for i in range(len(vx1_0)):
    hx2D_0.Fill(vx1_0[i],vx2_0[i])
for i in range(len(vx1_1)):
    hx2D_1.Fill(vx1_1[i],vx2_1[i])
    
c = ROOT.TCanvas()
c.Divide(3,1)
c.cd(1)
hx1_0.Draw()
hx1_1.Draw("SAME")
hx1_1.SetLineColor(2)
c.cd(2)
hx2_0.Draw()
hx2_1.Draw("SAME")
hx2_1.SetLineColor(2)
c.cd(3)
hx2D_0.Draw()
hx2D_1.Draw("SAME")
hx2D_1.SetMarkerColor(2)
hx2D_0.SetMarkerStyle(20)
hx2D_1.SetMarkerStyle(20)

ROOT.gApplication.Run(True)
