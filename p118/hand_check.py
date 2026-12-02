# House check for Paper 114 (PocketRL) — recomputations from the held text.
ok=[]
def chk(name, got, want, tol=0.05):
    good = abs(got-want) <= tol; ok.append(good); print(f"{'PASS' if good else 'FAIL'} {name}: got {got:.4f} want {want}")
# Table 1 memory budget (GiB)
std = 14.19+14.19+28.37+56.74; chk("standard total ~113", std, 113.0, 0.6)
pock = 14.19+3.04+0.61; chk("PocketRL total ~18", pock, 18.0, 0.3)
chk("memory reduction %", (std-pock)/std*100, 84.0, 0.4)
chk("optimizer state 56.74->0.61 reduction %", (56.74-0.61)/56.74*100, 98.93, 0.1)
# cost claims
chk("7B $4.71 as % of next-cheapest released $54", 4.71/54*100, 8.7, 0.15)
chk("1.5B cost multiple 99/5.31", 99/5.31, 18.7, 0.1)
chk("7B cost multiple 54/4.71", 54/4.71, 11.5, 0.1)
chk("Table2 7B step cost cut vs Oat (6.42->1.40) %", (6.42-1.40)/6.42*100, 78.0, 0.3)
chk("Table2 27B step cost cut vs LoGRA (102.82->23.59) %", (102.82-23.59)/102.82*100, 77.0, 0.2)
chk("7B H100 time cut vs TRL (4.6->1.8) %", (4.6-1.8)/4.6*100, 61.0, 0.2)
# 27B gains
chk("27B MATH-500 gain", 94.3-80.85, 13.5, 0.1)
chk("27B six-set gain (text bases)", 64.7-47.87, 16.9, 0.1)
# retention: Prop 1 prediction printed 7.35% at rank 128 -> implied k
chk("implied k from 128/0.0735", 128/0.0735, 1741.5, 1.0)
chk("ActGRA/LoGRA retention ratio 45.5/7.3", 45.5/7.3, 6.23, 0.05)
# ActGRA vs LoGRA MATH-500 at update 500, 7B (printed intro)
chk("MATH-500 gap ActGRA-LoGRA", 79.9-77.6, 2.3, 0.05)
# remainder ablation: removing 4-bit remainder 69.05 -> 60.9
chk("remainder ablation drop", 69.05-60.9, 8.15, 0.05)
# six-set averages Table 3 (ActGRA rows)
chk("1.5B ActGRA avg", (70.0+10.8+8.5+47.5+27.1+33.8)/6, 32.9, 0.05)
chk("7B ActGRA avg", (79.9+23.9+12.5+63.2+36.4+42.0)/6, 43.0, 0.05)
chk("27B ActGRA avg", (94.3+51.1+44.3+86.4+49.8+62.5)/6, 64.7, 0.05)
print("ALL PASS" if all(ok) else "FAILURES PRESENT", f"({sum(ok)}/{len(ok)})")
