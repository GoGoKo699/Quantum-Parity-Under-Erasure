import numpy as np
import itertools, math
rng=np.random.default_rng(420)
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1,-1]).astype(complex)
p1=[I,X,Y,Z]
def kron(xs):
    a=np.ones((1,1),complex)
    for x in xs:a=np.kron(a,x)
    return a
def density(d):
    a=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));r=a@a.conj().T;return r/np.trace(r)
def unitary(d):
    return np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
def sl(r,a):
    l,u=np.linalg.eigh(r);assert min(l)>0
    aa=u.conj().T@a@u
    return u@(2*aa/(l[:,None]+l[None,:]))@u.conj().T
def fi(r,a):
    return np.trace(a@sl(r,a)).real
def weight(tau,A):
    L=sl(tau,A)
    assert np.min(np.linalg.eigvalsh(L))>-1e-10
    assert np.max(np.linalg.eigvalsh(L))<1+1e-10
    return np.trace(A@L).real,L
def system_replacer(n,pauli,flags,states):
    support={i for i,q in enumerate(pauli) if q}
    return sum((p*s for R,p,s in zip(flags,probs,states) if support<=R),start=np.zeros_like(states[0]))
# random full cq-state channel, test diagonal QFI and arbitrary-state estimator.
n=3;d=2**n
labels=list(itertools.product(range(4),repeat=n))
paulis=[kron([p1[j] for j in lab]) for lab in labels]
flags=[frozenset(i for i in range(n) if mask>>i&1) for mask in range(d)]
probs=rng.random(d);probs/=sum(probs)
states=[density(3) for _ in flags]; tau=sum(p*s for p,s in zip(probs,states));As=[system_replacer(n,lab,flags,states) for lab in labels]
ws=np.array([weight(tau,a)[0] for a in As])
base=np.kron(np.eye(d)/d,tau)
P=kron([Z]*n)
for repeat in range(20):
    U=np.kron(unitary(4),I) # first two cells pair gate, last idle
    V=U@P@U.conj().T
    cs=np.array([np.trace(q@V).real/d for q in paulis])
    deriv=sum(c*np.kron(q,a)/d for c,q,a in zip(cs,paulis,As))
    f=fi(base,deriv)
    assert abs(f-(cs**2@ws))<1e-10
    covered=[i for i,lab in enumerate(labels) if lab[2] and (lab[0] or lab[1])]
    assert f<=max(ws[covered])+1e-10
# explicit fixed support s={1,2} after compressing sites 0,1 with CNOT, and idle 2
CNOT=np.array([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]],complex)
U=np.kron(CNOT,I)
q=U@P@U.conj().T
lab=labels[int(np.argmax([abs(np.trace(b@q)) for b in paulis]))]
a=system_replacer(n,lab,flags,states);w,L=weight(tau,a)
for repeat in range(20):
    raw=density(d);r=U@raw@U.conj().T
    co=np.array([np.trace(b@r).real for b in paulis])
    omega=sum(c*np.kron(b,a)/d for c,b,a in zip(co,paulis,As))
    obs=np.kron(q,L)/w
    assert abs(np.trace(omega@obs).real-np.trace(raw@P).real)<1e-10
    assert abs(np.trace(omega@obs@obs).real-1/w)<1e-9
print("20 random pair-gate QFI tests and 20 all-state score tests passed")

# independent pure records eta=1/2, survival |0>, lost |+>
A=np.diag([.5,0]).astype(complex); tau=A+np.ones((2,2))/4
lam,U=np.linalg.eigh(tau)
p=np.abs(U[0,:])**2
kappa=.25*sum(p/np.sqrt(lam))**2
for m in range(1,7):
    T=kron([tau]*m); Am=kron([A]*m)
    wm,L=weight(T,Am)
    # Embed Dicke basis into n qubits in tau eigenbasis.
    Dicke=np.zeros((2**m,m+1),complex)
    for i in range(2**m):
        k=i.bit_count()
        Dicke[i,k]=1/math.sqrt(math.comb(m,k))
    D=kron([U]*m)@Dicke
    assert np.linalg.norm(L-D@(D.conj().T@L@D)@D.conj().T)<1e-9
    tsmall=D.conj().T@T@D; asmall=D.conj().T@Am@D
    wsmall=weight(tsmall,asmall)[0]
    assert abs(wm-wsmall)<1e-12
    print(m,wm,wm/(.375**m))
    if m==2: assert abs(wm-7/48)<1e-12
print("Full and symmetric-record SLD agree, κ=",kappa)

# Independent spectral weight identity, arbitrary fixed noncommuting mixed records.
for repeat in range(8):
    # Build a genuine positive substochastic pair with a calibrated survival rate.
    A1 = .37 * density(2)
    tau1 = A1 + .63 * density(2)
    ell, U1 = np.linalg.eigh(tau1)
    a1 = U1.conj().T @ A1 @ U1
    pair = np.abs(a1)**2 / np.sqrt(ell[:, None] * ell[None, :])
    kap = pair.sum()
    pair /= kap
    values = (np.log(ell[:, None]) - np.log(ell[None, :])).ravel()
    assert kap > weight(tau1, A1)[0]
    for m in range(1, 5):
        expectation = 0.
        for js in itertools.product(range(4), repeat=m):
            prob = math.prod(pair.ravel()[j] for j in js)
            expectation += prob / np.cosh(sum(values[j] for j in js) / 2)
        expect_weight = kap**m * expectation
        assert abs(expect_weight - weight(kron([tau1]*m), kron([A1]*m))[0]) < 1e-12
print("32 mixed record finite spectral identities passed")

# Perfect, hidden, and partial classical records.
eta = .42
for A0, tau0, target in [(np.diag([eta, 0]), np.diag([eta, 1-eta]), eta),
                         (eta*I/2, I/2, eta**2)]:
    for m in range(1, 5):
        value = weight(kron([tau0]*m), kron([A0]*m))[0]
        assert abs(value - target**m) < 1e-12
fp, fn = .13, .21
A0 = eta*np.diag([1-fn, fn])
tau0 = A0 + (1-eta)*np.diag([fp, 1-fp])
gamma = sum(np.diag(A0)**2 / np.diag(tau0))
for m in range(1, 5):
    assert abs(weight(kron([tau0]*m), kron([A0]*m))[0] - gamma**m) < 1e-12
    assert eta**(2*m) <= gamma**m <= eta**m
print("Perfect, absent and imperfect classical flag endpoints passed")

# Coherent prefix projection on Dicke labels: compare the sequential accepted
# compression map with the full symmetric projector, without measuring k.
D = np.eye(2)
for j in range(1, 7):
    step = np.zeros((j+2, 2*(j+1)))
    for k in range(j+2):
        if k <= j:
            step[k, 2*k] = math.sqrt((j+1-k)/(j+1))
        if k > 0:
            step[k, 2*(k-1)+1] = math.sqrt(k/(j+1))
    D = step @ np.kron(D, I)
    assert np.linalg.norm(D @ D.conj().T - np.eye(j+2)) < 1e-12
    direct = np.zeros_like(D)
    for i in range(2**(j+1)):
        k = i.bit_count()
        direct[k,i] = 1/math.sqrt(math.comb(j+1,k))
    assert np.linalg.norm(D - direct) < 1e-12
print("Streaming accepted Dicke compression agrees with full projection for m=2..7")

# Numerical validation of architecture change: evaluate exact finite weights
# via the binomial spectral pair sum rather than an exponentially large SLD.
n = 40
c = 1/math.sqrt(2)
r_plus, r_minus = (1+c)/2, (1-c)/2
kap = .25*(math.sqrt(r_plus)+math.sqrt(r_minus))**2
p_tilt = math.sqrt(r_plus)/(math.sqrt(r_plus)+math.sqrt(r_minus))
def pure_weight(m):
    ps = [math.comb(m,k) * p_tilt**k * (1-p_tilt)**(m-k)
          for k in range(m+1)]
    return kap**m * sum(ps[k]*ps[l] / math.cosh((k-l)*math.log(r_plus/r_minus)/2)
                        for k in range(m+1) for l in range(m+1))
for m in range(1,7):
    assert abs(pure_weight(m) - weight(kron([tau]*m), kron([A]*m))[0]) < 1e-12
mmin = math.ceil(n/4)  # d=2
m_local = max(range(mmin,n+1), key=lambda m: .375**m * .4**(n-m))
m_joint = max(range(mmin,n+1), key=lambda m: pure_weight(m) * .4**(n-m))
assert m_local == mmin and pure_weight(n) > .375**mmin * .4**(n-mmin)
print("At n=40, d=2, optimal local and collective supports:", m_local, m_joint)
