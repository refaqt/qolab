# SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
# SPDX-License-Identifier: LicenseRef-Proprietary
# Container model, monthly fill from a revenue share. 1 token = EUR 1 of pool money.
import sys
def run(order, work, setaside, months=240, start=100, grow=10, lid=1000, per_fte=100):
    cohorts=[]  # dict: who, month, n, tokens, sold, paid
    for m in range(months):
        for who,f in work(m):
            if f>0: cohorts.append(dict(who=who,m=m,n=per_fte*f,tok=0.0,sold=False,paid=0.0))
        def cap(c): return c['n']*min(lid,start+grow*(m-c['m']))
        open_=[c for c in cohorts if not c['sold']]
        money=setaside(m)
        if order=='newest': open_.sort(key=lambda c:-c['m'])
        elif order=='oldest': open_.sort(key=lambda c:c['m'])
        def fill(seq, money):
            for c in seq:
                if money<=0: break
                need=cap(c)-c['tok']; x=min(need,money); c['tok']+=x; money-=x
            return money
        if order in('newest','oldest'):
            money=fill(open_, money)
        elif order=='mix':  # half newest first, half oldest first; leftovers go to the other half
            new_=sorted(open_,key=lambda c:-c['m']); old_=sorted(open_,key=lambda c:c['m'])
            left=fill(new_, money/2)+fill(old_, money/2)
            money=fill(new_, fill(old_, left))
        elif order=='prorata': # pro rata by remaining capacity
            for _ in range(20):
                rem=[(c,cap(c)-c['tok']) for c in open_ if cap(c)-c['tok']>1e-9]
                tot=sum(r for _,r in rem)
                if tot<=0 or money<=1e-9: break
                used=0
                for c,r in rem:
                    x=min(r,money*r/tot); c['tok']+=x; used+=x
                money-=used
        for c in open_:
            if c['tok']>=cap(c)-1e-6: c['sold']=True; c['paid']=c['tok']
    return cohorts, m
def summary(cohorts,m,start=100,grow=10,lid=1000):
    out={}
    for c in cohorts:
        k=(c['who'], c['m']//12+1)
        o=out.setdefault(k,[0,0,0])
        o[0]+=c['n']*start; o[1]+=c['paid']; o[2]+= (0 if c['sold'] else c['tok'])
    return out
# Scenario: A full-time years 1-5; B full-time years 3-10.
work=lambda m:[('A',1 if m<60 else 0),('B',1 if 24<=m<120 else 0)]
def sa(level_y4, level_y11):
    return lambda m: 0 if m<36 else (level_y4 if m<120 else level_y11)
for name,s in [('S1: 15k/month from year 4, 30k from year 11',sa(15000,30000)),('S2: 25k/month from year 4, 25k after',sa(25000,25000))]:
    print('==',name)
    for order in ('newest','oldest','mix','prorata'):
        co,m=run(order,work,s)
        sm=summary(co,m)
        tot_paid=sum(v[1] for v in sm.values()); tot_start=sum(v[0] for v in sm.values())
        rows=[]
        for (who,y),(st,pd,pend) in sorted(sm.items()):
            rows.append(f"{who}y{y}:{pd/st:.1f}x(+{pend/st:.1f})")
        print(f"{order:8s} total paid/start {tot_paid/tot_start:.2f} |", ' '.join(rows))
