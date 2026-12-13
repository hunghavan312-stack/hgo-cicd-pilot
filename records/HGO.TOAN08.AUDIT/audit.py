# HGO.TOAN08.AUDIT.CH1_2 — kiem lai moi khang dinh dai so Chuong I-II (KNTT) trong kho, chi doc
import sympy as sp, csv, sys
from sympy import symbols, expand, factor_list, Rational as R, simplify
x,y,a,b,m,n,t,p,u=symbols('x y a b m n t p u')
rows=[]
def eq(code,src,claim,lhs,rhs):
    ok=simplify(expand(lhs)-expand(rhs))==0
    rows.append([code,src,claim,'khai trien/tinh lai','KHOP' if ok else 'LECH'])
def num(code,src,claim,val,exp):
    ok=sp.nsimplify(val)==sp.nsimplify(exp)
    rows.append([code,src,claim,f'tinh lai = {val}','KHOP' if ok else 'LECH'])
def fac(code,src,claim,de,dap):
    ok1=simplify(expand(dap)-expand(de))==0
    bad=[]
    for f in sp.Mul.make_args(dap):
        base=f.base if f.is_Pow else f
        if base.is_number: continue
        c,fs=factor_list(base)
        if len(fs)!=1 or fs[0][1]!=1: bad.append(str(base))
    st='LECH' if not ok1 else ('CHUA_TRIET_DE: '+';'.join(bad) if bad else 'KHOP')
    rows.append([code,src,claim,'khai trien nguoc + tung nhan tu da viet bat kha quy tren Q (factor_list)',st])
K='03.KEY+02.PHIEU cum01'
P=4*x**2*y-x*y**2-x**2*y+3*x*y**2
eq('C01-1',K,'P thu gon = 3x2y+2xy2',P,3*x**2*y+2*x*y**2)
num('C01-2',K,'P(2,-1) = -8',P.subs({x:2,y:-1}),-8)
eq('C01-3',K,'2xy(x-3y)=2x2y-6xy2',2*x*y*(x-3*y),2*x**2*y-6*x*y**2)
eq('C01-4',K,'(x+2y)(x-y)=x2+xy-2y2',(x+2*y)*(x-y),x**2+x*y-2*y**2)
eq('C01-5',K,'(6x3y-3x2y2):3x2y=2x-y',(6*x**3*y-3*x**2*y**2)/(3*x**2*y),2*x-y)
K='03.KEY+02.PHIEU cum02'
eq('C02-1',K,'(2a-3b)^2=4a2-12ab+9b2',(2*a-3*b)**2,4*a**2-12*a*b+9*b**2)
fac('C02-2',K,'9m2-4n2=(3m-2n)(3m+2n)',9*m**2-4*n**2,(3*m-2*n)*(3*m+2*n))
fac('C02-3',K,'t3+3t2+3t+1=(t+1)^3',t**3+3*t**2+3*t+1,(t+1)**3)
eq('C02-4',K,'(a+b)^3',(a+b)**3,a**3+3*a**2*b+3*a*b**2+b**3)
eq('C02-5',K,'(a-b)^3',(a-b)**3,a**3-3*a**2*b+3*a*b**2-b**3)
fac('C02-6',K,'m3-8=(m-2)(m2+2m+4)',m**3-8,(m-2)*(m**2+2*m+4))
fac('C02-7',K,'p3+27=(p+3)(p2-3p+9)',p**3+27,(p+3)*(p**2-3*p+9))
fac('C02-8',K,'x2+2x+1-y2=(x+1-y)(x+1+y)',x**2+2*x+1-y**2,(x+1-y)*(x+1+y))
K='PILOT.CH1 v0.3'
num('P-V1',K,'bac -2/3x3y2 = 5',sp.Poly(x**3*y**2).total_degree(),5)
num('P-V2',K,'P(2)=13 voi P=2x2+3x-1',(2*x**2+3*x-1).subs(x,2),13)
eq('P-V3',K,'2x2+3x-x2+1=x2+3x+1',2*x**2+3*x-x**2+1,x**2+3*x+1)
eq('P-V4',K,'(2x2+x)-(x2-3x)=x2+4x',(2*x**2+x)-(x**2-3*x),x**2+4*x)
eq('P-V5',K,'(x+2)(x-3)=x2-x-6',(x+2)*(x-3),x**2-x-6)
eq('P-V6',K,'(6x2y-3xy):3xy=2x-1',(6*x**2*y-3*x*y)/(3*x*y),2*x-1)
eq('P-B1',K,'4x2y-7x2y+2xy2=-3x2y+2xy2',4*x**2*y-7*x**2*y+2*x*y**2,-3*x**2*y+2*x*y**2)
num('P-B2',K,'P(-1)=6',(x**2-2*x+3).subs(x,-1),6)
eq('P-B3',K,'(3x2-2x+1)-(x2+x-2)=2x2-3x+3',(3*x**2-2*x+1)-(x**2+x-2),2*x**2-3*x+3)
eq('P-B4',K,'(x-2)(x+4)=x2+2x-8',(x-2)*(x+4),x**2+2*x-8)
eq('P-B5',K,'(8x2y+4xy2):4xy=2x+y',(8*x**2*y+4*x*y**2)/(4*x*y),2*x+y)
num('P-B6',K,'S(2)=10',(x*(x+3)).subs(x,2),10)
num('P-B7',K,'bac 5x2y3=5',sp.Poly(5*x**2*y**3).total_degree(),5)
Q=3*x**2*y-x*y+5-x**2*y+x*y
eq('P-B8a',K,'Q=2x2y+5',Q,2*x**2*y+5)
num('P-B8b',K,'bac Q=3',sp.Poly(Q,x,y).total_degree(),3)
K='HK1.BU v0.1 bai bu Ch II'
fac('BU-II1',K,'6x2y-9xy2=3xy(2x-3y)',6*x**2*y-9*x*y**2,3*x*y*(2*x-3*y))
fac('BU-II2',K,'x(y-2)+3(y-2)=(y-2)(x+3)',x*(y-2)+3*(y-2),(y-2)*(x+3))
num('BU-II3',K,'101^2=10201',101**2,10201)
num('BU-II4',K,'49*51=2499',49*51,2499)
rows.append(['BU-II5',K,'x2-4x=0 -> x=0 hoac 4','sympy solve = '+str(sorted(sp.solve(x**2-4*x,x))),'KHOP' if sorted(sp.solve(x**2-4*x,x))==[0,4] else 'LECH'])
K='HK1.BU de giua ky'
A=2*x**2*y-3*x*y+x**2*y+3*x*y-1
eq('GK-1a',K,'A=3x2y-1',A,3*x**2*y-1)
num('GK-1a2',K,'bac A=3',sp.Poly(A,x,y).total_degree(),3)
num('GK-1b',K,'A(1;2)=5',A.subs({x:1,y:2}),5)
M=x**2+2*x*y-3; N=-x**2+x*y+1
eq('GK-2a',K,'M+N=3xy-2',M+N,3*x*y-2)
eq('GK-2b',K,'M-N=2x2+xy-4',M-N,2*x**2+x*y-4)
eq('GK-3a',K,'(2x-1)(x+3)=2x2+5x-3',(2*x-1)*(x+3),2*x**2+5*x-3)
eq('GK-3b',K,'(12x3y2-6x2y):3x2y=4xy-2',(12*x**3*y**2-6*x**2*y)/(3*x**2*y),4*x*y-2)
fac('GK-4a',K,'5x2-10x=5x(x-2)',5*x**2-10*x,5*x*(x-2))
fac('GK-4b',K,'4x2-25=(2x-5)(2x+5)',4*x**2-25,(2*x-5)*(2*x+5))
fac('GK-4c',K,'x2-6x+9-y2=(x-3-y)(x-3+y)',x**2-6*x+9-y**2,(x-3-y)*(x-3+y))
eq('GK-5',K,'(x+1)^2-(x-1)^2=4x',(x+1)**2-(x-1)**2,4*x)
num('GK-diem',K,'tong diem = 10',2+2+2+3+1,10)
K='HK1.BU de cuoi ky (phan dai so)'
eq('CK-1a',K,'(x+2)^3=x3+6x2+12x+8',(x+2)**3,x**3+6*x**2+12*x+8)
fac('CK-1b',K,'x3-27=(x-3)(x2+3x+9)',x**3-27,(x-3)*(x**2+3*x+9))
eq('CK-2',K,'(x+3)(x-3)-(x-2)^2=4x-13',(x+3)*(x-3)-(x-2)**2,4*x-13)
num('CK-diem',K,'tong diem = 10',R(3,2)+R(3,2)+2+R(5,2)+R(5,2),10)
K='HK1.BU hinh hoc + thong ke (so lieu)'
num('BU-III1',K,'goc A=B=115 khi D=C=65',180-65,115)
num('BU-III5',K,'OB=AC/2=5',R(10,2),5)
num('BU-IV1',K,'MN=BC/2=6',R(12,2),6)
num('BU-IV2',K,'chu vi MNP=20',R(10+14+16,2),20)
num('BU-IV3',K,'AD/DB=AE/EC=2/3',int(R(2,3)==R(4,6)),1)
num('BU-IV4',K,'BD=3 (BD/DC=6/8, BC=7)',R(7*6,14),3)
for i,(c,g) in enumerate(zip([16,10,8,6],[144,90,72,54])): num(f'BU-V2-{i+1}',K,f'{c}/40 -> {g} do',R(c,40)*360,g)
d=[24,26,25,28,27]
num('BU-V3a',K,'cao nhat ngay 4',d.index(max(d))+1,4)
inc=[d[i+1]-d[i] for i in range(4)]
num('BU-V3b',K,'tang nhieu nhat ngay3->4 (+3)',inc.index(max(inc))+1,3)
num('BU-V3c',K,'trung binh 26',R(sum(d),5),26)
num('BU-V4',K,'tong 105%',45+30+20+10,105)
num('CK-4a',K,'MN=14/2=7',R(14,2),7)
num('CK-4b',K,'AE=3*12/9=4',R(3*12,9),4)
num('CK-4c',K,'BI=14*9/21=6',R(14*9,21),6)
for i,(c,g) in enumerate(zip([10,20,15,5],[72,144,108,36])): num(f'CK-5c-{i+1}',K,f'{c}/50 -> {g} do',R(c,50)*360,g)
num('CK-diem-con',K,'diem con cau 3,4,5 = 2;2.5;2.5',R(1,2)+R(3,4)+R(3,4)+R(3,4)+R(3,4)+1+R(1,2)+R(3,4)+R(3,4)+R(1,2),7)
K='Vong sua 1 (bo sung bien nhan thieu)'
num('CK-3a',K,'OA=AC/2=5',R(10,2),5)
num('BU-IV4b',K,'DC=7*8/14=4',R(7*8,14),4)
num('CK-4c2',K,'IC=14*12/21=8',R(14*12,21),8)
for i,(c,pc) in enumerate(zip([16,10,8,6],[40,25,20,15])): num(f'BU-V2p-{i+1}',K,f'{c}/40={pc}%',R(c,40)*100,pc)
num('BU-V2sum',K,'tong goc 360',144+90+72+54,360)
for i,(c,pc) in enumerate(zip([10,20,15,5],[20,40,30,10])): num(f'CK-5b-{i+1}',K,f'{c}/50={pc}%',R(c,50)*100,pc)
eq('P-3A1',K,'3x2y+(-5x2y)=-2x2y',3*x**2*y-5*x**2*y,-2*x**2*y)
num('P-3A1b',K,'he so -2/3x3y2 = -2/3',sp.Poly(-R(2,3)*x**3*y**2,x,y).coeffs()[0],R(-2,3))
eq('P-B6b',K,'S=x(x+3)=x2+3x',x*(x+3),x**2+3*x)
num('P-B7b',K,'he so 5x2y3 = 5',sp.Poly(5*x**2*y**3,x,y).coeffs()[0],5)
for code,parts,tot in [('GK-1',[1,1],2),('GK-2',[1,1],2),('GK-3',[1,1],2),('GK-4',[1,1,1],3),('CK-1',[R(3,4),R(3,4)],R(3,2)),('CK-3',[R(1,2),R(3,4),R(3,4)],2),('CK-4',[R(3,4),R(3,4),1],R(5,2)),('CK-5',[R(1,2),R(3,4),R(3,4),R(1,2)],R(5,2))]:
    num(code+'-con',K,f'diem cau nho {code} = {tot}',sum(parts),tot)
rows.append(['BU-IV3b',K,'AD/DB=2/3 va AE/EC=4/6=2/3','AD/DB='+str(R(2,3))+' ; AE/EC='+str(R(4,6)),'KHOP' if R(2,3)==R(4,6) else 'LECH'])
K='DE XUAT cau 4 thay the de cuoi HK I (CHUA ghi Drive)'
num('CK4new-a',K,'AB=6,AC=9,BC=10: MN=BC/2=5',R(10,2),5)
num('CK4new-b',K,'AD=2, DE//BC: AE=2*9/6=3',R(2*9,6),3)
num('CK4new-c1',K,'phan giac AI: BI=10*6/15=4',R(10*6,15),4)
num('CK4new-c2',K,'IC=10*9/15=6',R(10*9,15),6)
num('CK4new-tg',K,'ton tai tam giac 6+9>10, 6+10>9, 9+10>6',int(6+9>10 and 6+10>9 and 9+10>6),1)
num('CK4new-khongtrung09',K,'khac so lieu phieu 09 (9,12,14)',int((6,9,10)!=(9,12,14)),1)
num('CK4new-khongtrungIV4',K,'khac bai bu IV.4 (6,8,7)',int((6,9,10)!=(6,8,7)),1)
num('GK-5-con','Vong sua 2','diem cau 5 de giua = 1 (mot y)',1,1)
num('CK-2-con','Vong sua 2','diem cau 2 de cuoi = 1,5 (mot y)',R(3,2),R(3,2))
fac('TEST-PHAN-VI-DU','tu kiem thuoc','x3-x=x(x2-1)',x**3-x,x*(x**2-1))
w=csv.writer(sys.stdout)
w.writerow(['ma','nguon','ket_luan','phep_kiem','ket_qua'])
for r in rows: w.writerow(r)
from collections import Counter
print('#',dict(Counter(r[4] for r in rows)),'tong',len(rows),'| sympy',sp.__version__)
