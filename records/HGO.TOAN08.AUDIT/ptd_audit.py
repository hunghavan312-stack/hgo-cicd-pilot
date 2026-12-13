# HGO.TOAN08.AUDIT.PTD — kiem PTD.01 v0.2.1 + phieu/dap an 03 (phan thuc), chi doc
import sympy as sp, csv, sys
from sympy import symbols, Rational as R, simplify, cancel, factor_list, expand, solve
x,u=symbols('x u')
rows=[]
def add(c,s,k,ph,ok): rows.append([c,s,k,ph,'KHOP' if ok else 'LECH'])
def same(c,s,k,a,b): add(c,s,k,'cancel(a-b)=0',cancel(a-b)==0)
def dom(c,s,k,expr_dens,stated):
    bad=set()
    for d in expr_dens: bad|=set(solve(d,u if u in d.free_symbols else x))
    add(c,s,k,f'nghiem cac mau/so chia = {sorted(bad)}',bad==set(stated))
S='PTD.01 v0.2.1'
dom('PTD-1',S,'(3x2-1)/(x+2): DKXD x!=-2',[x+2],[-2])
add('PTD-2 (hinh thuc)',S,'x+2 khac da thuc 0 du bang 0 tai x=-2','x+2 != 0 dong nhat; (x+2)(-2)=0',(x+2)!=0 and (x+2).subs(x,-2)==0)
same('PTD-3',S,'x/1 = x(x-1)/(x-1) tren x!=1',x,x*(x-1)/(x-1))
dom('PTD-3b',S,'x(x-1)/(x-1) khong xac dinh tai x=1',[x-1],[1])
same('PTD-4',S,'2x2-8 = 2(x-2)(x+2)',2*x**2-8,2*(x-2)*(x+2))
c,fs=factor_list(2*x**2-8); add('PTD-4b',S,'2(x-2)(x+2) da trien de tren Q','factor_list',len(fs)==2 and all(e==1 for _,e in fs))
same('PTD-5',S,'(2x2-8)/(x-2) = 2x+4',(2*x**2-8)/(x-2),2*x+4)
dom('PTD-5b',S,'DK ban dau x!=2',[x-2],[2])
add('PTD-6',S,'2x+4 tai x=2 bang 8, phan thuc goc khong xac dinh','(2x+4)(2)=8; mau(2)=0',(2*x+4).subs(x,2)==8 and (x-2).subs(x,2)==0)
same('PTD-8a',S,'(2x2-8)/(x-2) = 2*(x2-4)/(x-2)',(2*x**2-8)/(x-2),2*(x**2-4)/(x-2))
rows.append(['PTD-8b',S,'(x2-4)/(x-2) la Vi du 1 trang 13 SGK KNTT tap hai','can trang SGK goc (trang 13 nam ngoai khoang ung vien tr4-8)','KHONG_KIEM_DUOC'])
rows.append(['PTD-9',S,'ngay hieu chinh 02/11 vs nhat ky v0.2.1 09/11','doi chieu trong tai lieu','LECH_NHE (ghi chu, khong phai loi toan)'])
S='02.PHIEU + 03.KEY cum 03 (ban 1.1.1)'
P=(4*u**2-9)/(2*u+3)
dom('C03-A1',S,'DK u!=-3/2',[2*u+3],[R(-3,2)])
same('C03-A2',S,'rut gon 2u-3',P,2*u-3)
add('C03-A3',S,'P(2)=1','(2u-3)(2)',(2*u-3).subs(u,2)==1)
same('C03-A4',S,'tich cheo (4u2-9)*1=(2u+3)(2u-3)',(4*u**2-9),(2*u+3)*(2*u-3))
add('C03-A5',S,'Q(-3/2)=-6','(2u-3)(-3/2)',(2*u-3).subs(u,R(-3,2))==-6)
same('C03-B1',S,'1/(u+1)+2/(u+1)=3/(u+1)',1/(u+1)+2/(u+1),3/(u+1))
dom('C03-B1d',S,'B1 DK u!=-1',[u+1],[-1])
same('C03-B2',S,'2/(u+1)-1/(u-1)=(u-3)/(u2-1)',2/(u+1)-1/(u-1),(u-3)/(u**2-1))
dom('C03-B2d',S,'B2 DK u!=-1, u!=1',[u+1,u-1],[-1,1])
same('C03-B3',S,'[(u-1)/(u+1)][(u+1)/2]=(u-1)/2',((u-1)/(u+1))*((u+1)/2),(u-1)/2)
dom('C03-B3d',S,'B3 DK u!=-1',[u+1],[-1])
same('C03-B4',S,'[(u2-1)/(u+2)]:[(u-1)/(u+2)]=u+1',((u**2-1)/(u+2))/((u-1)/(u+2)),u+1)
dom('C03-B4d',S,'B4 DK u!=-2 (mau) va u!=1 (so chia khac 0)',[u+2,u-1],[-2,1])
add('C03-B4e',S,'B4 cho phep u=-1 (so bi chia 0, so chia -2)','tai u=-1',((u**2-1)/(u+2)).subs(u,-1)==0 and ((u-1)/(u+2)).subs(u,-1)==-2)
same('C03-C',S,'2/(u+1)-[1/(u+1)-3/(u+1)]+1/(u+1)=5/(u+1)',2/(u+1)-(1/(u+1)-3/(u+1))+1/(u+1),5/(u+1))
dom('C03-Cd',S,'C DK u!=-1',[u+1],[-1])
add('C03-C2',S,'(2-1+3+1)=5','tinh',2-1+3+1==5)
add('C03-diem',S,'A 4 + B 4 + C 2 = 10','cong',4+4+2==10)
# phan vi du cho thuoc mien xac dinh
dom('TEST-PV-MIEN','tu kiem thuoc','dap an sai co y: B4 chi ghi u!=-2',[u+2,u-1],[-2])
rows[-1][4]='THUOC_BAT_DUOC (LECH dung y)' if rows[-1][4]=='LECH' else 'THUOC_HONG'
dom('TEST-PV-MIEN-THUA','tu kiem thuoc','dap an sai co y: B3 ghi thua u!=1',[u+1],[-1,1])
rows[-1][4]='THUOC_BAT_DUOC (LECH dung y)' if rows[-1][4]=='LECH' else 'THUOC_HONG'
w=csv.writer(sys.stdout); w.writerow(['ma','nguon','ket_luan','phep_kiem','ket_qua'])
for r in rows: w.writerow(r)
from collections import Counter
print('#',dict(Counter(r[4] for r in rows)),'tong',len(rows),'| sympy',sp.__version__)
