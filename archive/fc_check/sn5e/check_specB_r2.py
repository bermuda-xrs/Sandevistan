# FC independent round-2 check of S-N5 spec sheet Rev B (calc_SN5_specB.py) + F6/H8/H9 (calc_SN5_dfc.py)
import math, pint
u=pint.UnitRegistry(); Q=u.Quantity
# inputs (from Rev C mass table / S-N5 params, read as data)
mass={'motor':0.15,'gearbox':0.12,'capstan_joint':0.15,'link_upper':0.0988966915523467,'link_fore':0.0988966915523467,
      'cuffs':0.30,'rail_carriage_pivot':0.10,'clutch':0.06,'encoder_ft':0.05,'drive_emg_amp':0.08,'cabling':0.05}
T_lim=Q(6.304261267443454,'N*m'); T_cap=Q(7.90,'N*m'); need=Q(4.838036096752376,'N*m')
Kt=Q(0.1,'N*m/A'); N=30; eta=0.855; i_tol=0.13159
tau_key=Q(85.05,'MPa')
d=lambda T:((16*T/(math.pi*tau_key))**(1/3)).to('mm')
print('P4 d@limiter',d(T_lim),' d@seized 7.90',d(T_cap))
# P5 mass
tot=sum(mass.values()); base=tot-mass['clutch']-mass['motor']-mass['gearbox']
print('P5 total RevC',tot,' base ex act/limiter',base)
budget=1.5
for name,a,lo,hi in [('RevC alloc',0.27,0.06,0.06),('act0.485+upstream magnet',0.485,0.32,0.48),
                     ('act0.485+joint pair',0.485,1.986+0.15,1.986+0.15),('act0.485+joint magnet',0.485,1.0,2.5),
                     ('act0.621+upstream magnet',0.621,0.32,0.48)]:
    print(' ',name,round(base+a+lo,4),round(base+a+hi,4),'fits',base+a+lo<=budget,base+a+hi<=budget)
print('  max limiter mass act0.485',budget-base-0.485,' act0.621',budget-base-0.621)
# P7 thermal single term, multiplicative
for a in (0.0022,0.0024):
    th=a*20; j_up=(1+th)*1.03-1; j_dn=1-(1-th)*0.97
    up_up=(1+j_up)*(0.95/0.90)-1; up_dn=1-(1-j_dn)*(0.85/0.90)
    print(f'P7 a={a} joint +{j_up:.4%}/-{j_dn:.4%}  upstream +{up_up:.4%}/-{up_dn:.4%}  HE add-form {j_up+0.056:.4%}  band {i_tol:.4%}')
print('  eta half-span exact',0.95/0.90-1)
# F6 currents
KtN=Kt*N; lo=(18/22.3)/(0.105*9)
print('F6 lo_ratio',lo)
for k,den in [('I_nom',KtN*eta),('I_lfl_FC',KtN*lo*0.90),('I_lfl_own',KtN*lo*eta),('I_own_tol',KtN*eta*(1-i_tol))]:
    print(' ',k,(need/den).to('A'))
# H8 allowable
Sy,Sut=Q(530,'MPa'),Q(630,'MPa')
ta=min(0.30*Sy,0.18*Sut); print('H8 tau_all',ta,' keyed',0.75*ta,' with Sut=625:',0.75*min(0.30*Sy,0.18*Q(625,'MPa')))
for b in (15.875,19.05,22.225):
    t=(16*T_lim/(math.pi*Q(b,'mm')**3)).to('MPa'); t2=(16*T_cap/(math.pi*Q(b,'mm')**3)).to('MPa')
    print(f'  bore {b} SF@6.304 {(tau_key/t).m:.3f} SF@7.90 {(tau_key/t2).m:.3f}')
# mass/inertia pair
m_pair=Q(2*0.993,'kg'); arm_pair=Q(tot,'kg')-Q(0.06,'kg')+m_pair+Q(0.15,'kg')
print('H9/mass arm_pair',arm_pair,' over',arm_pair-Q(1.5,'kg'),' pair alone over',m_pair-Q(1.5,'kg'))
J=(0.5*m_pair*(Q(76.2,'mm')/2)**2).to('kg*m^2'); print('  J_pair',J,' frac',(J/Q(0.3331,'kg*m^2')).to('').m,' L',2*58.42)
# H8 with MatWeb Sut=625 MPa
tk2=0.75*min(0.30*Q(530,'MPa'),0.18*Q(625,'MPa'))
for T in (T_lim,T_cap): print('H8 d with Sut625',T,((16*T/(math.pi*tk2))**(1/3)).to('mm'))
print('F6 I_own_tol with Rev C i_tol=0.05',(need/(KtN*eta*0.95)).to('A'))
