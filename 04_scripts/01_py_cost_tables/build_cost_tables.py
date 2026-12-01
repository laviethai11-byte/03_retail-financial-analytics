import csv, os, math, random, collections, calendar, json, zipfile
from datetime import datetime
from pathlib import Path
R=Path('/mnt/data'); O=R/'retail_pnl_cost_model'; rng=random.Random(20261016)
ELIG={'Complete','Shipped','Processing'}
def read(name):
 with open(R/(name+'.csv'),newline='',encoding='utf-8-sig') as f: yield from csv.DictReader(f)
def write(name,fields,rows):
 with open(O/(name+'.csv'),'w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
def dt(x): return x[:10] if x else ''
def mo(x): return x[:7] if x else ''
orders={x['order_id']:x for x in read('orders')}
users={x['id']:x['traffic_source'] for x in read('users')}
inv={x['id']:float(x['cost']) for x in read('inventory_items')}
order_sales=collections.defaultdict(float); order_cogs=collections.defaultdict(float); order_eligible_count=collections.Counter(); order_return_count=collections.Counter(); missing=0
for x in read('order_items'):
 oid=x['order_id']; status=x['status']
 if status in ELIG:
  order_sales[oid]+=float(x['sale_price']); order_cogs[oid]+=inv[x['inventory_item_id']]; order_eligible_count[oid]+=1
 elif status=='Returned': order_return_count[oid]+=1
months=sorted({mo(o['created_at']) for o in orders.values() if o['created_at']}); months=[m for m in months if m]
monthly=collections.defaultdict(lambda:collections.defaultdict(float)); monthly_orders=collections.Counter()
for oid,sales in order_sales.items():
 m=mo(orders[oid]['created_at']); monthly[m]['sales']+=sales; monthly[m]['cogs']+=order_cogs[oid]; monthly_orders[m]+=1
# rates documented in assumptions
ful=[]; pay=[]; ful_by_m=collections.defaultdict(float); pay_by_m=collections.defaultdict(float)
for oid,o in sorted(orders.items(),key=lambda p:int(p[0])):
 m=mo(o['created_at']); status=o['status']; n=order_eligible_count[oid]; ret=order_return_count[oid]
 if n:
  # variable deterministic synthetic fulfillment with warehouse proxy derived from number of items
  base=3.50+0.50*max(n-1,0); region_mult=round(0.92+0.16*rng.random(),4)
  shipping=round(base*region_mult,2); pick=round(1.20+0.18*max(n-1,0),2); packaging=round(0.45+0.12*max(n-1,0),2)
  total=round(shipping+pick+packaging,2); ful_by_m[m]+=total
  ful.append(dict(order_id=oid,order_date=dt(o['created_at']),reporting_month=m,order_status=status,item_count=n,shipping_cost=shipping,pick_pack_cost=pick,packaging_cost=packaging,return_handling_cost=0,total_fulfillment_cost=total,data_origin='synthetic',scenario_id='BASE_V1'))
  sale=round(order_sales[oid],2); fee=round(sale*.025+.30,2); pay_by_m[m]+=fee
  pay.append(dict(order_id=oid,order_date=dt(o['created_at']),reporting_month=m,order_status=status,eligible_sales=sale,fee_rate=.025,fixed_fee=.30,payment_fee=fee,data_origin='synthetic',scenario_id='BASE_V1'))
 elif status=='Returned' and ret:
  # return handling cost only; original outbound shipment cost not reconstructible from returned record
  return_handling=round(2.25+.30*max(ret-1,0),2); ful_by_m[m]+=return_handling
  ful.append(dict(order_id=oid,order_date=dt(o['created_at']),reporting_month=m,order_status=status,item_count=ret,shipping_cost=0,pick_pack_cost=0,packaging_cost=0,return_handling_cost=return_handling,total_fulfillment_cost=return_handling,data_origin='synthetic',scenario_id='BASE_V1'))
write('FACT_FulfillmentCost',['order_id','order_date','reporting_month','order_status','item_count','shipping_cost','pick_pack_cost','packaging_cost','return_handling_cost','total_fulfillment_cost','data_origin','scenario_id'],ful)
write('FACT_PaymentFees',['order_id','order_date','reporting_month','order_status','eligible_sales','fee_rate','fixed_fee','payment_fee','data_origin','scenario_id'],pay)
# Marketing: independent synthetic calendar plan, anchored to annual scale by previous year's actual annual revenue (for first year fixed starting budget). NOT claimed observed spend.
channels=[('Search',.38),('Paid Social',.30),('Affiliate',.18),('Email',.09),('Organic Content',.05)]
annual_sales=collections.defaultdict(float)
for m,a in monthly.items():annual_sales[int(m[:4])]+=a['sales']
marketing=[]; marketing_by_m=collections.defaultdict(float); base_spend={}
for y in sorted({int(m[:4]) for m in months}):
 prev=annual_sales.get(y-1)
 # previous-year annual sales sets next year's monthly marketing planning envelope; initial 2019 fixed synthetic planning seed
 base_spend[y]=max(1000, (prev*.12/12) if prev is not None else 5000)
for m in months:
 y,mm=map(int,m.split('-')); season=1.30 if mm in (11,12) else (.85 if mm in (1,2) else 1.0)
 for c,share in channels:
  variability=.92+.16*rng.random(); spend=round(base_spend[y]*season*share*variability,2)
  marketing_by_m[m]+=spend
  marketing.append(dict(reporting_month=m,channel=c,campaign='Always-on' if c!='Email' else 'CRM Retention',marketing_spend=spend,allocation_method='calendar_planning_not_attributed',data_origin='synthetic',scenario_id='BASE_V1'))
write('FACT_MarketingSpend',['reporting_month','channel','campaign','marketing_spend','allocation_method','data_origin','scenario_id'],marketing)
# OpEx fixed+annual escalation, clearly scenario amounts. Department expense accounts.
accounts=[('Operations','Payroll',9500,'Fixed'),('Technology','Payroll',4500,'Fixed'),('Finance & Admin','Payroll',4000,'Fixed'),('Technology','Software & Cloud',1900,'Semi-variable'),('Operations','Warehouse Rent',2600,'Fixed'),('Finance & Admin','Professional Services',900,'Fixed'),('Finance & Admin','General & Admin',650,'Fixed')]
opex=[]; opex_by_m=collections.defaultdict(float)
for m in months:
 y=int(m[:4]); growth=1.04**(y-2019)
 for dept,acc,base,behavior in accounts:
  val=round(base*growth*(.98+.04*rng.random()),2); opex_by_m[m]+=val
  opex.append(dict(reporting_month=m,department=dept,account=acc,cost_behavior=behavior,expense_amount=val,data_origin='synthetic',scenario_id='BASE_V1'))
write('FACT_OperatingExpense',['reporting_month','department','account','cost_behavior','expense_amount','data_origin','scenario_id'],opex)
# Budget using prior-year observed financial baseline (retrospective planning proxy) + synthetic planning assumptions, first year fixed baseline. 2024 partial year budget remains monthly.
actual_by_month={m:{'Net Sales':monthly[m]['sales'],'COGS':monthly[m]['cogs'],'Fulfillment':ful_by_m[m],'Payment Fees':pay_by_m[m],'Marketing':marketing_by_m[m],'Operating Expenses':opex_by_m[m]} for m in months}
budget=[]; budget_month=collections.defaultdict(dict)
for m in months:
 y,mm=map(int,m.split('-')); prev=f'{y-1}-{mm:02d}'; a=actual_by_month.get(prev)
 # baseline for 2019 from current year ANNUAL aggregate, not current-month realized amount; disclosed retrospective planning proxy
 seed=annual_sales[2019]/12 if annual_sales[2019] else 10000
 revenue_budget=round((a['Net Sales']*1.08 if a else seed*(1.3 if mm in (11,12) else .9 if mm in (1,2) else 1)),2)
 vals={'Net Sales':revenue_budget,'COGS':round(revenue_budget*.49,2),'Fulfillment':round(revenue_budget*.075,2),'Payment Fees':round(revenue_budget*.028,2),'Marketing':round(base_spend[y]*1.03*(1.30 if mm in (11,12) else 1),2),'Operating Expenses':round(sum(v[2] for v in accounts)*1.04**(y-2019)*1.02,2)}
 for acc,v in vals.items():
  dept={'Net Sales':'Commercial','COGS':'Merchandising','Fulfillment':'Operations','Payment Fees':'Finance & Admin','Marketing':'Marketing','Operating Expenses':'Corporate'}[acc]
  budget.append(dict(reporting_month=m,financial_account=acc,department=dept,budget_amount=v,planning_basis='prior_year_same_month_8pct_growth' if a and acc=='Net Sales' else 'documented_synthetic_assumption',data_origin='synthetic',scenario_id='BASE_V1'))
  budget_month[m][acc]=v
write('FACT_Budget',['reporting_month','financial_account','department','budget_amount','planning_basis','data_origin','scenario_id'],budget)
assumptions=[
 ('Sales eligibility','Complete / Shipped / Processing','Author historical status convention; analytical sales, not audited recognized revenue'),
 ('Sales date','orders.created_at','Cohort date for sales analysis; order item timestamp avoided'),
 ('COGS','inventory_items.cost via inventory_item_id','Observed source cost; same eligibility as sales'),
 ('Returns','Returned excluded from analytical sales','Return rate denominator Complete + Returned; no double subtraction'),
 ('Outbound fulfillment','3.50 + 0.50 per extra item','Synthetic shipping before deterministic 0.92–1.08 multiplier'),
 ('Pick & pack','1.20 + 0.18 per extra item','Synthetic per order'),
 ('Packaging','0.45 + 0.12 per extra item','Synthetic per order'),
 ('Return handling','2.25 + 0.30 per extra returned item','Synthetic only for Returned; outbound shipping unknown'),
 ('Payment fees','2.5% of eligible sales + 0.30 per eligible order','Synthetic, no fee modeled on Returned/Cancelled'),
 ('Marketing annual envelope','12% of previous-year eligible sales; 2019 seed 5000/month','Synthetic planning spend, not actual channel attribution'),
 ('Marketing seasonality','Nov/Dec 1.30; Jan/Feb 0.85; others 1.00','Synthetic campaign calendar'),
 ('Marketing channel split','Search 38%, Paid Social 30%, Affiliate 18%, Email 9%, Organic Content 5%','Synthetic, independent of users.traffic_source'),
 ('Operating expenses','2019 baseline account rates; 4% annual escalation','Synthetic monthly overheads'),
 ('Budget sales','Previous year same month × 1.08','Retrospective synthetic planning proxy; 2019 uses full-year 2019 mean (look-ahead) and must not be presented as ex-ante budget'),
 ('Budget costs','COGS 49%; fulfillment 7.5%; payment 2.8%; marketing/OpEx separate','Synthetic target ratios, not accounting actuals'),
 ('Currency','USD assumed','Source does not explicitly specify accounting currency in CSV; confirm with source docs'),
 ('Dates','Full source order-created calendar','Partial first/last periods must be flagged'),
 ('Data origins','source-derived vs synthetic','All 5 generated expense/budget tables are synthetic'),
 ('Allocation','Monthly marketing and OpEx not allocated to order/product','Only consolidated P&L; no unsupported product-level net margin'),
 ('Reproducibility','Random seed 20261016','Rerun build_cost_tables.py against identical source files'),
]
write('ASSUMPTIONS_REGISTER',['assumption','value','explanation'],[dict(assumption=a,value=b,explanation=c) for a,b,c in assumptions])
summary=[]
for m in months:
 a=actual_by_month[m]; profit=a['Net Sales']-sum(a[k] for k in ['COGS','Fulfillment','Payment Fees','Marketing','Operating Expenses'])
 summary.append(dict(reporting_month=m,eligible_sales=round(a['Net Sales'],2),source_cogs=round(a['COGS'],2),gross_profit=round(a['Net Sales']-a['COGS'],2),synthetic_fulfillment=round(a['Fulfillment'],2),synthetic_payment_fees=round(a['Payment Fees'],2),synthetic_marketing=round(a['Marketing'],2),synthetic_operating_expenses=round(a['Operating Expenses'],2),modeled_operating_profit=round(profit,2),budget_sales=budget_month[m]['Net Sales']))
write('MONTHLY_PNL_RECONCILIATION',list(summary[0]),summary)
with open(O/'README.txt','w') as f:
 f.write('RETAIL E-COMMERCE P&L | SYNTHETIC EXPENSE MODEL\n\nAll five FACT_* CSVs are SYNTHETIC. Source sales and inventory COGS are derived from uploaded theLook CSVs.\nOrder statuses Complete/Shipped/Processing qualify for analytical sales per dataset author note. Returned excluded from sales and modeled only for handling expense.\nOrder cohort date is orders.created_at. This is a management ANALYTICAL P&L, NOT an audited accounting statement.\nMonthly marketing and OpEx have no supported product-level attribution. Do not sum order-level amounts after joining order_items (double-count risk).\n2019 budget uses full-year 2019 average as retrospective proxy; NOT a historical ex-ante plan. Future budgets use prior-year same-month sales.\nSee ASSUMPTIONS_REGISTER.csv and MONTHLY_PNL_RECONCILIATION.csv. Run build_cost_tables.py from directory with source CSVs in parent.\n')
with zipfile.ZipFile(R/'retail_pnl_synthetic_cost_tables.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in O.iterdir(): z.write(p,arcname=p.name)
print('months',months[0],months[-1],len(months),'eligible_orders',len(order_sales),'fulfill',len(ful),'payment',len(pay),'marketing',len(marketing),'opex',len(opex),'budget',len(budget));print('zip bytes',(R/'retail_pnl_synthetic_cost_tables.zip').stat().st_size)
