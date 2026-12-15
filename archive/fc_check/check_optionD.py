# Independent check: Innovator option D (forearm cuff on passive slide + free pivot), planar model.
import numpy as np, pint
u=pint.UnitRegistry(); Q=u.Quantity
# Planar mobility (Gruebler): links = exo/upper-arm base, exo forearm link, slider block, human forearm
n_links=4; joints_1dof=4  # human elbow R, exo hinge R, slide P, pivot R
M=3*(n_links-1)-2*joints_1dof
print("Planar mobility with slide+pivot:",M,"(1 = only elbow flexion, no over-constraint)")
M0=3*(3-1)-2*3  # rigid cuff: base, exo link=human forearm fused? -> base, exo link, human forearm; joints: H,E, rigid cuff weld counts as 3
M_rigid=3*(3-1)-2*2-3*1
print("Rigid cuff mobility:",M_rigid,"(0 or less = over-constrained; motion forces tissue slip)")
def sweep(e,r,th0,th1,phi_off_deg,N=2001):
    th=np.radians(np.linspace(th0,th1,N)); H=np.zeros(2)
    a=np.radians(phi_off_deg); E=e*np.array([np.cos(a),np.sin(a)])
    P=np.stack([r*np.cos(th),r*np.sin(th)],1)
    d=P-E; s=np.linalg.norm(d,axis=1); phi=np.arctan2(d[:,1],d[:,0])
    # force normal to slider line through P; moment arm about H = |cross(unit_d, P-H)| ; about E = s
    ud=d/s[:,None]; armH=np.abs(ud[:,0]*P[:,0]+ud[:,1]*P[:,1])  # force is normal to slider line, so moment arm about H = projection of HP on slider dir
    angvar=np.degrees(np.ptp(np.unwrap(phi)-th)); ratio=armH/s  # angvar: variation of exo-vs-elbow angle (constant zero offset removed)
    return s.max()-s.min(), angvar, ratio.min(), ratio.max()
r=0.150  # m, forearm cuff distance (Rev B fc 150 mm)
print("\nSlide travel needed / max exo-vs-elbow angle error / torque ratio T_human/T_motor range")
for e in [0.002,0.020,0.0463,0.100]:
    worst=None
    for off in range(0,360,5):
        for rng in [(0,125),(29,31),(-1,1)]:
            pass
    for rng,label in [((0,125),"full 0-125deg"),((29,31),"test 2deg @30"),((-1,1),"test 2deg @0")]:
        res=max((sweep(e,r,*rng,off) for off in range(0,360,5)),key=lambda x:x[0])
        print(f"e={e*1000:6.1f} mm {label:15s} travel={res[0]*1000:7.2f} mm  angErr={res[1]:6.2f} deg  Tratio={res[2]:.3f}-{res[3]:.3f}")
# Rigid-cuff slip over test range, and Schiele attachment stiffness 300 N/m
k=Q(300,'N/m')
for e in [0.0463,0.100]:
    slip=Q(2*e*np.sin(np.radians(1.0)),'m')
    print(f"Rigid cuff, e={e*1000:.1f} mm, 2deg step: slip={slip.to('mm'):.2f~P}, force at 300 N/m={ (k*slip).to('N'):.2f~P}")
# Slide friction drag at the 10 N*m cap
for mu in [0.05,0.1,0.2]:
    Fn=Q(10,'N*m')/Q(r,'m'); print(f"mu={mu}: normal {Fn.to('N'):.1f~P}, slide drag {(mu*Fn).to('N'):.2f~P}")
