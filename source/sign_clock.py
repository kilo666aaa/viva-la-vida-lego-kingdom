"""Clock for the black-screen signature. The original closing question finishes before this roll."""
from uhd_book import INFO,ROOT,QC
from pathlib import Path
N_SIGN=84
LIT=7
LIGHT_END=80
SIGN_WORDS='GPT 6.3 ASTRA'
SIGN_DIR=ROOT/'work'/'premiere'/'signet'
SIGN_DIR.mkdir(parents=True,exist_ok=True)
SIGN_BLEND=INFO/'片头片尾三维'/'04-星印重现-GPT-6.3-ASTRA.blend'
SIGN_SOUND=INFO/'片头片尾声音'/'signet.wav'
SIGN_CLIP=INFO/'试映与对比'/'04-星印重现-含最后一句-原生4K.mp4'
SIGN_PRINT=INFO/'试映与对比'/'05-黑幕与星印-原生4K.mp4'
SIGN_PREFIX=100
def curve(v):
    v=max(0.,min(v,1.));return v*v*(3-2*v)
def energy(f):
    # Written to every light in the file. A 6-frame black interval precedes the strike.
    if f<LIT or f>LIGHT_END:return 0.
    return (.292+.708*curve((f-LIT)/5))*(1.-curve((f-66)/15))
