"""Passive exact linearized Einstein diagnostic, not a gravitational update.

Input h has shape (4,4,T,X,Y,Z), symmetric covariant perturbation, signature
(-,+,+,+). All four coordinates are periodic unit-grid diagnostic samples.
D=shift(+1)-shift(-1) is twice the centered derivative. The returned tensor
is 8*G_linear in unit-grid convention. No metric fit or source is inferred.
"""
import numpy as np

SIG = (-1,1,1,1)


def d(a, axis):
    return np.roll(a,-1,axis=axis)-np.roll(a,1,axis=axis)


def divergence(tensor):
    return np.array([sum(SIG[mu]*d(tensor[mu,nu],mu) for mu in range(4))
                     for nu in range(4)],dtype=object)


def einstein8(h):
    h=np.asarray(h,dtype=object)
    if h.ndim != 6 or h.shape[:2] != (4,4) or min(h.shape[2:]) < 3:
        raise ValueError("need (4,4,T,X,Y,Z), all grid sides >=3")
    if not np.array_equal(h,h.swapaxes(0,1)):
        raise ValueError("symmetric metric perturbation required")
    if any(type(v) is not int and not isinstance(v,np.integer) for v in h.flat):
        raise ValueError("exact integer perturbations required")
    h=np.array([int(v) for v in h.flat],dtype=object).reshape(h.shape)
    tr=sum(SIG[i]*h[i,i] for i in range(4))
    div=divergence(h)
    box=lambda a: sum(SIG[i]*d(d(a,i),i) for i in range(4))
    scalar=sum(SIG[i]*d(div[i],i) for i in range(4))-box(tr)
    return np.array([[d(div[nu],mu)+d(div[mu],nu)-box(h[mu,nu])
                       -d(d(tr,mu),nu)-(SIG[mu]*scalar if mu==nu else 0)
                       for nu in range(4)] for mu in range(4)],dtype=object)


def trace_reversed_twice(source):
    """2*(T_mu_nu - eta_mu_nu*T/2) in a flat orthonormal frame."""
    t=np.asarray(source,dtype=object)
    if t.shape != (4,4) or not np.array_equal(t,t.T):
        raise ValueError("symmetric 4x4 source required")
    if any(type(v) is not int and not isinstance(v,np.integer) for v in t.flat):
        raise ValueError("exact integer source required")
    tr=sum(SIG[i]*t[i,i] for i in range(4))
    return np.array([[2*t[i,j]-(SIG[i]*tr if i==j else 0)
                       for j in range(4)] for i in range(4)],dtype=object)
