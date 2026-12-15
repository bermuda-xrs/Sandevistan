import numpy as np
k=1.0  # nominal assist gain: exo = k * decoded human torque (eta_nominal = 0.5)
eta=lambda ka: ka/(1+ka)
print("1) share eta vs decoder scale error a (k=1)")
for a in [0.6,0.8,1.0,1.2,1.4,1.67]:
    print(f"  a={a:.2f} eta={eta(k*a):.3f}")
# amplitude normalizer (Koller-style: rescale so typical EMG maps to fixed output)
print("2) amplitude-normalizer response")
for name,c,tauL in [("electrode attenuation 0.6x",0.6,1.0),("lighter task 0.6x load",1.0,0.6)]:
    # before adaptation, steady state: tau_h = tauL/(1+k*a), E = c*tau_h ; a = c (c_hat=1)
    a=c; E=c*tauL/(1+k*a); E0=1.0*1.0/(1+k)
    gain_mult=E0/E  # normalizer restores typical EMG level by scaling gain
    # iterate to fixed point: gain g, a_eff = c*g ; E = c*tauL/(1+k*c*g); g = E0/E*g_prev ... solve g = E0*(1+k c g)/(c tauL)
    g=1.0
    for _ in range(200):
        Eg=c*tauL/(1+k*c*g); g=g*(E0/Eg)**0.2
        if g>50: break
    print(f"  {name}: true action needed={'raise gain' if c<1 else 'none'}; normalizer gain-> {g:.2f} (diverged)" if g>50 else f"  {name}: normalizer gain-> {g:.2f}, eta={eta(k*c*g):.3f}")
# 3) unseen hand load vs forearm gravity torque (ASSUMED anthropometrics)
g0=9.81; m_fa=1.5; L=0.27; com=0.43*L; cup=0.5; r_cup=0.35
tf=m_fa*g0*com; tc=cup*g0*r_cup
print(f"3) forearm gravity torque {tf:.2f} N*m; unseen 0.5 kg cup at 0.35 m {tc:.2f} N*m (+{100*tc/tf:.0f}%)")
# 4) dither-elasticity lock-in sim during holds
rng=np.random.default_rng(np.random.SeedSequence(20261128))
def run(ka_true,T,cv=0.15,depth=0.10,f=0.3,tau_lag=0.3,fs=10,drift=0.05):
    n=int(T*fs); t=np.arange(n)/fs
    gd=depth*np.sin(2*np.pi*f*t)
    # human compensation: first-order lag on the required torque change
    target=np.log(1/(1+ka_true*(1+gd)))
    x=np.zeros(n); al=1/(1+tau_lag*fs)
    x[0]=target[0]
    for i in range(1,n): x[i]=x[i-1]+al*(target[i]-x[i-1])
    slow=np.cumsum(rng.normal(0,drift/np.sqrt(fs*60),n))  # slow log-amplitude wander
    lnE=np.log(0.7)+x+slow+rng.normal(0,cv,n)
    # lock-in on log envelope, with known lag correction (complex demod)
    z=np.exp(-2j*np.pi*f*t); A=2*np.mean((lnE-lnE.mean())*z)
    # lag transfer H(f)
    w=2*np.pi*f; H=1/(1+1j*w*tau_lag)
    e=(A/(depth*np.exp(-1j*np.pi/2)))/H  # sin = cos shifted
    e=np.real(e)
    e=-abs(e) if np.real(e)<0 else -abs(e)
    return -e/(1+e)
print("4) dither estimate of k*a (true 1.0 and 0.6), relative SD over 400 sims")
for T in [20,60,120,240]:
    for kt in [1.0,0.6]:
        est=np.array([run(kt,T) for _ in range(400)])
        print(f"  hold {T:4d}s true {kt}: median {np.median(est):.3f}, rel SD {np.std(est)/kt:.3f}")
# sensitivity to EMG CV
for cv in [0.10,0.25]:
    est=np.array([run(1.0,120,cv=cv) for _ in range(400)])
    print(f"  cv={cv}: hold 120s rel SD {np.std(est):.3f}")
print("5) torque swing from dither at 5 N*m exo torque, depth 0.10:", 5*0.10, "N*m")
print("6) depth 0.20")
for T in [60,120,240]:
    for kt in [1.0,0.6]:
        est=np.array([run(kt,T,depth=0.2) for _ in range(400)])
        sep=None
        print(f"  hold {T}s true {kt}: median {np.median(est):.3f}, rel SD {np.std(est)/kt:.3f}")
# detection: classify a<0.8 using threshold 0.8 at 240s depth .2
e1=np.array([run(1.0,240,depth=0.2) for _ in range(400)]); e6=np.array([run(0.6,240,depth=0.2) for _ in range(400)])
th=0.78
print(f"  240s depth .2: false 'attenuated' {np.mean(e1<th):.3f}, missed attenuation {np.mean(e6>=th):.3f}")
