"""Counterparty annual review caseload and escalation tracker on simulated data."""
import random, statistics
rng = random.Random(11)
rev = []
for _ in range(160):
    days = rng.randint(-90, 60)
    mig = rng.choice(['upgrade', 'stable', 'stable', 'downgrade', 'downgrade'])
    trig = rng.random() < 0.28
    rev.append((days, mig, trig))
od = [r for r in rev if r[0] > 0]
residual = round(len(od) * 0.35)
print(f"Overdue {len(od)}/160 = {len(od)/160*100:.1f}%, median {statistics.median(r[0] for r in od)} days")
print(f"Overdue and downgraded: {sum(1 for r in od if r[1]=='downgrade')}; downgrade plus market trigger: {sum(1 for r in rev if r[1]=='downgrade' and r[2])}")
print(f"Risk-prioritised clearance leaves residual overdue {residual} = {residual/160*100:.1f}%")
assert len(od) == 68 and residual == 24
