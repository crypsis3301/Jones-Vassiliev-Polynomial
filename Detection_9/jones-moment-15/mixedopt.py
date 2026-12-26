"""Numerical search for the table density, independent of verification.

Run OPENBLAS_NUM_THREADS=1 python3 mixedopt.py certificates.jsonl
using NumPy. No output of this file is required by mixedverify.py.
"""
import json
import sys

import numpy as np


def inputs(n,path):
    with open(path) as source:
        rows = list(map(json.loads,source))
    q = np.exp(2j*np.pi*(np.arange(n)+.5)/n)
    def logs(p):
        return np.log(abs(np.polynomial.polynomial.polyval(q,p)))
    return np.stack([2*logs(v)-np.mean(logs(j)) for name,e,k,v,j in rows])


def estimate_density(matrix):
    # Frank-Wolfe on the log mean exponential over nonnegative knot
    # weights of total mass 1.8. The number 1.8 is a search parameter.
    p = np.zeros(matrix.shape[1])
    for k in range(1,451):
        f = np.exp(p-np.max(p))
        f /= np.mean(f)
        i = np.argmin(matrix@f)
        a = 2/(1+k)
        p = (1-a)*p+a*1.8*matrix[i]
    return f


def score(x,moments):
    # Optimize half the lower bound for the log margin of two factors.
    a = np.array(x,dtype=float)
    h = np.r_[a[:0:-1],a[0]*2,a[1:]]
    f = np.convolve(h,h)
    f /= f[len(f)//2]
    g = np.convolve(f,f)
    c2 = np.sum(f*f)
    c3 = np.sum(f*g[len(a)*2-2:len(a)*6-5])
    c4 = np.sum(g*g)
    upper = np.log(2)-11/6+1.5*c2-3*c3/8+c4/24
    value = moments@f[len(f)//2:]
    return value.min()-upper/2,value.min(),upper


def search(matrix,d=9):
    m = matrix.shape[1]
    def coefficients(p,n):
        # Cosines at the shifted grid.
        z = np.fft.rfft(p,axis=-1)[...,:n+1]
        c = (z*np.exp(-1j*np.pi*np.arange(n+1)/m)).real/m
        c[...,1:] *= 2
        return c
    moments = coefficients(matrix,2*d)
    b = coefficients(np.sqrt(estimate_density(matrix)),d)
    rng = np.random.default_rng(d)
    for size in [20,10]:
        x = (b*size).round().astype(int)
        best = score(x,moments)[0]
        for _ in range(600):
            z = x.copy()
            z[rng.integers(d+1,size=rng.integers(1,4))] += rng.choice([-1,1],1)
            trial = score(z,moments)[0]
            if trial > best:
                x,best = z,trial
        print(x.tolist(),np.round(score(x,moments),5))


if __name__=='__main__':
    search(inputs(4096,sys.argv[1]))
