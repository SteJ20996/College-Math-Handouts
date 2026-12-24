import numpy as np
from math import gamma
def gmed(k,th):
    t=np.linspace(0,400,400001); f=t**(k-1)*np.exp(-t/th)/(gamma(k)*th**k); c=np.cumsum(f)*(t[1]-t[0]); return float(t[np.searchsorted(c,0.5)])
