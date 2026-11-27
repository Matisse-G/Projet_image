#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Nov 13 08:43:34 2026

@author: aminfray
"""
import matplotlib.patches as mpatches
import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import convolve
from skimage import io, color, measure
import math
import scipy
from scipy.ndimage import convolve1d
from skimage.morphology import binary_dilation, disk
from skimage.transform import resize
from skimage import measure

def canny(sigma):
    ray = 3 * sigma
    X = np.arange(-ray, ray + 1)
    G = np.exp(-(X**2)/(2*sigma**2))
    G = G / G.sum()
    dg = -(X/(sigma**2)) * G
    return G, dg

def fonctionGauss(X, Y, sigma):
    G = np.exp(-(X**2 + Y**2)/(2*sigma**2))
    return G

def gauss(sigma):
    ray = 3 * sigma
    x = range(-ray, ray+1)
    X, Y = np.meshgrid(x, x)
    G = fonctionGauss(X, Y, sigma)
    G = G / G.sum()
    return G

def flitrageCanny(img, sigma_G=1):
  g, dg = canny(sigma_G)

  Ix = convolve1d(img, dg, axis=1)
  Ix = convolve1d(Ix, g, axis=0)

  Iy = convolve1d(img, g, axis=1)
  Iy = convolve1d(Iy, dg, axis=0)

  return Ix, Iy

def masque(
    masque_actuel, zone_detectee=None, forme_cible=None, rayon_dilatation=5 ):

  nouveau_masque = masque_actuel.copy()

  if zone_detectee is not None:
    if rayon_dilatation > 0:
      zone_a_masquer = binary_dilation(zone_detectee, disk(rayon_dilatation))
    else:
      zone_a_masquer = zone_detectee

    nouveau_masque[zone_a_masquer] = False

  if forme_cible is not None:
    nouveau_masque = resize(
        nouveau_masque,
        forme_cible,
        order=0, 
        preserve_range=True,
    ).astype(bool)

  return nouveau_masque
    
def detection(img_flitrer):
    return 1 

def decimation(img):
    return img[::2, ::2]

def extraire_zones_codebarres(Ix, Iy, sigma_T, seuil_D=0.75):
  eps = 1e-8
  
  aire_lenth = 95
  norme = np.sqrt(Ix**2 + Iy**2) + eps
  Inx = Ix / norme
  Iny = Iy / norme
  
  Ixx = Inx * Inx
  Iyy = Iny * Iny
  Ixy = Inx * Iny
  
  g , dg = canny(3)
  
  Ixx = convolve1d(Ixx, dg, axis=1)
  Ixx = convolve1d(Ixx, g, axis=0)
  
  Ixy = convolve1d(Ixy, dg, axis=1)
  Ixy = convolve1d(Ixy, g, axis=0)
  
  Ixxy = convolve1d(Iyy, dg, axis=1)
  Iyy = convolve1d(Ixxy, g, axis=0)
  
  D = np.sqrt((Ixx - Iyy)^2 + 4*(Ixy)^2)/(Ixx + Iyy)
  seuil_D = 0.75

  image_binaire = D > seuil_D
  
  img_etude = measure.label(image_binaire)
  
  n = max(img_etude)

  for i in range(n):
      
      
  


  return regions_trouvees, D

    

img= io.imread('images/laitcodejpg.jpg')
if len(img.shape) == 3:
    img = color.rgb2gray(img)
    

Gflitre = gauss(1)


img_flitrer = scipy.signal.convolve2d(img, Gflitre, mode='same')
img_div2 = decimation(img_flitrer)

img_flitrer = scipy.signal.convolve2d(img_div2, Gflitre, mode='same')
img_div4 = decimation(img_flitrer)

img_flitrer = scipy.signal.convolve2d(img_div4, Gflitre, mode='same')
img_div8 = decimation(img_flitrer)


plt.figure()
plt.imshow(img_div8, cmap='gray')
plt.figure()
plt.imshow(img, cmap='gray')

Ix, Iy = flitrageCanny(img_div8, sigma_G=1)
regions, D = extraire_zones_codebarres(Ix, Iy, sigma_T=2, seuil_D=0.75, aire_min=15)

