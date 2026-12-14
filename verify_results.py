"""Independent numerical checks of exported tables against repository inputs.
Run from any directory: python 07_validation/verify_results.py
No third-party packages required. This is computational verification, not empirical validation.
"""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / '01_data'
OUT = ROOT / '04_simulation_results'
COUNT = 0

def rows(path):
    with path.open(newline='', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def parameters(name):
    return {r['symbol']: float(r['value']) for r in rows(DATA / name)}

def check(actual, expected, label, tol=1e-6):
    global COUNT
    if not math.isclose(float(actual), float(expected), rel_tol=0, abs_tol=tol):
        raise AssertionError(f'{label}: got {actual}, expected {expected}')
    COUNT += 1

def require(condition, label):
    global COUNT
    if not condition:
        raise AssertionError(label)
    COUNT += 1

# UK reference: closed-form calculation independent of notebook recurrence.
obs = {int(r['year']): r for r in rows(DATA / 'UK_Textiles_Pact_observed.csv')}
reference = rows(OUT / 'UK_reference_trajectory.csv')
require([int(r['year']) for r in reference] == list(range(2024, 2031)), 'UK reference years')
keys = {'V': 'market_volume_index', 'C': 'carbon_footprint_index', 'W': 'water_footprint_index'}
for row in reference:
    t = int(row['year'])
    expected = {}
    for k, column in keys.items():
        x0, x1 = float(obs[2019][column]), float(obs[2024][column])
        check(x0, 100, f'{k} baseline')
        expected[k] = x1 * (x1 / x0)**((t-2024)/5)
        check(row[k], expected[k], f'{t} {k}')
    for k in ('C', 'W'):
        check(row['I_'+k], 100*expected[k]/expected['V'], f'{t} intensity {k}')
base = expected
for k, value in {'V':141.26,'C':123.33,'W':116.05}.items():
    check(base[k], value, f'2030 {k} manuscript endpoint', .005)
print('PASS: UK reference trajectory and intensity identities')

# UK interventions: independently evaluate evidence-based response factors.
p = parameters('UK_intervention_parameters.csv')
g = p['s_R']*p['d_R']
require(p['x_low'] <= g <= p['x_high'], 'Resale interpolation range')
weight = (g-p['x_low'])/(p['x_high']-p['x_low'])
rho_c = (1-weight)*p['rho_C_low'] + weight*p['rho_C_high']
rho_w = (1-weight)*p['rho_W_low'] + weight*p['rho_W_high']
j0 = 1/p['L_0']
jd = (1-p['p_D'])/p['L_0'] + p['p_D']/(p['L_0']+p['Delta_L'])
gd = 1-jd/j0
scenarios = {'Reference':(0,0,0,p['r_0']), 'Resale':(g,rho_c,rho_w,p['r_0']),
 'Durability and repair':(gd,p['rho_D_C'],p['rho_D_W'],p['r_0']), 'Recycled fibres':(0,None,None,p['r_F'])}
g0 = base['V']*(1-p['r_0'])
interventions = {r['scenario']:r for r in rows(OUT / 'UK_intervention_results.csv')}
require(set(interventions)==set(scenarios), 'UK scenario names')
for name, (reduction, rc, rw, recycled) in scenarios.items():
    row = interventions[name]
    v = base['V']*(1-reduction)
    proxy = v*(1-recycled)
    for k, val in {'V_2030':v,'G_2030':proxy,'recycled_share':recycled,'V_change_pct':-100*reduction,'G_change_pct':100*(proxy/g0-1)}.items():
        check(row[k], val, f'{name} {k}')
    for k, rho in [('C',rc),('W',rw)]:
        if rho is None:
            require(row[k+'_2030']=='' and row[k+'_change_pct']=='', f'{name} unquantified {k}')
        else:
            check(row[k+'_2030'],base[k]*(1-rho),f'{name} {k} endpoint')
            check(row[k+'_change_pct'],-100*rho,f'{name} {k} percentage')
check(g,.0646,'resale manuscript displacement')
check(rho_c,.01584,'resale manuscript carbon')
check(rho_w,.02584,'resale manuscript water')
check(gd,.09259259259259,'durability manuscript demand')
print('PASS: UK interventions, denominators and missing footprint values')

# EU: verify all monthly flows, continuity, bounds and endpoint totals.
p = parameters('EU_model_parameters.csv')
scenarios = {'Reference':(0,p['q_0'],p['theta_0']), 'Size advice':(p['a'],p['q_0'],p['theta_0']),
 'Improved routing':(0,p['q_G'],p['theta_0']), 'Illustrative ESPR':(0,p['q_0'],p['theta_P'])}
monthly = rows(OUT / 'EU_monthly_stock_flows.csv')
summary = {r['scenario']:r for r in rows(OUT / 'EU_scenario_results.csv')}
require(set(summary)==set(scenarios) and {r['scenario'] for r in monthly}==set(scenarios),'EU scenario names')
endpoints = {'Reference':4712,'Size advice':4395.2,'Improved routing':1544,'Illustrative ESPR':10844}
for name, (a,q,theta) in scenarios.items():
    subset = [r for r in monthly if r['scenario']==name]
    require([int(r['month']) for r in subset]==list(range(1,int(p['T'])+1)), f'{name} months')
    R = p['N']*p['r']*(1-a*p['f']); Q=q*R; A=p['B']+(1-q)*R; E=theta*A
    stock=p['S_0']
    for row in subset:
        H=min(p['K'],stock+A); D=min(E,max(0,stock+A-H)); next_stock=stock+A-H-D
        for k,val in {'S_start':stock,'R':R,'Q':Q,'A':A,'H':H,'E':E,'D':D,'S_end':next_stock}.items():
            check(row[k],val,f'{name} month {row["month"]} {k}')
            require(float(row[k])>=-1e-6,f'{name} {k} nonnegative')
        check(float(row['S_end'])+float(row['H'])+float(row['D']),float(row['S_start'])+float(row['A']),f'{name} conservation')
        require(float(row['H'])<=p['K']+1e-6 and float(row['D'])<=E+1e-6,f'{name} flow bounds')
        stock=next_stock
    s=summary[name]
    for k,v in {'returns':R,'redistributed':Q,'unresolved_inflow':A,'handling':float(subset[0]['H']),'destruction':float(subset[0]['D']),'final_stock':stock}.items():
        check(s[k],v,f'{name} summary {k}')
    check(stock,endpoints[name],f'{name} manuscript endpoint')
print('PASS: EU monthly stock conservation, scenario results and bounds')

# Threshold under full eligible destruction; analytical zero-destruction check.
A=float(summary['Illustrative ESPR']['unresolved_inflow']); E=p['theta_P']*A
thresholds={r['case']:r for r in rows(OUT / 'EU_capacity_threshold.csv')}
for name,bound in [('Specified ESPR assumptions',E),('Zero destruction analytical check',0)]:
    capacity=A-bound
    for k,v in {'inflow':A,'destruction_bound':bound,'minimum_capacity':capacity,'additional_capacity':capacity-p['K'],'increase_pct':100*(capacity-p['K'])/p['K']}.items():
        check(thresholds[name][k],v,f'{name} {k}')
    for s in (0,p['S_0']):
        for k in (capacity-1,capacity,capacity+1):
            h=min(k,s+A); d=min(bound,max(0,s+A-h)); delta=A-h-d
            require(delta>0 if k<capacity else delta<=1e-6,f'{name} threshold boundary')
check(A-E,1387,'ESPR capacity manuscript threshold')
print('PASS: conditional capacity threshold and boundary cases')
print(f'All {COUNT} numerical assertions passed.')
