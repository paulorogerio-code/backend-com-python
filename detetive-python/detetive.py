pistas=['Bruno 18:20','Ana 17:40','Bruno laboratório']
print(max(set(p.split()[0] for p in pistas),key=lambda n:sum(n in p for p in pistas)))
