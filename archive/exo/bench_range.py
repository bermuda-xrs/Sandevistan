import numpy as np, calc_revC as C
P,R=C.P,C.R
L=R['L_link'].m_as('mm'); hB=R['hB'].m_as('mm'); lo,hi=P['rail_lo'].m_as('mm'),P['rail_hi'].m_as('mm')
def travel(e, th0, span):
    # offset vector fixed in upper-arm frame; in forearm frame it rotates by -theta
    ph=np.radians(np.linspace(0,360,721))[:,None]; th=np.radians(np.linspace(th0-span/2,th0+span/2,41))[None,:]
    ex=e*np.cos(ph-th); ey=e*np.sin(ph-th)
    sB=ex+np.sqrt(L**2-(hB-ey)**2)
    return np.nanmax(np.nanmax(sB,1)-np.nanmin(sB,1))
out={}
for e in [30,46.3,69.5,100]:
    for th0 in [30,90]:
        for span in [2,4]:
            out[(e,th0,span)]=travel(e,th0,span)
for k,v in out.items(): print(k, round(v,2))
for e in [30,100]:
    for t in [2,30,130]: print('innov',e,t,round(2*e*np.sin(np.radians(t)/2),1))
d=R['d_nom'].m_as('mm')
for frac in [0.1]:
    print('play spec mm for 10% of 1 deg at d_nom', round(d*np.tan(np.radians(0.1)),3))
print('k@46.3',R['k_hi_pass'],'Th_cap',R['T_h_cap_pass'],'k@100',R['if_k_hi'],R['T_h_cap'])
print('mcarr',P['m_carr'],'mu',P['mu_rail'],'Ffric',R['F_par_fric'],'lat',R['t_tot'],R['lat_margin'])
