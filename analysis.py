volume=1_000_000_000_000
for bps in [5,10,15]:
    print(f"{bps} bp: {volume*bps/10000/1e6:.0f}m")
