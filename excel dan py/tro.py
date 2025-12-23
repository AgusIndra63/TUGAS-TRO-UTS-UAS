import pulp

# Membuat model optimasi
model = pulp.LpProblem("Optimasi_Distribusi_Makmur_Jaya", pulp.LpMinimize)

# Variabel keputusan
x1 = pulp.LpVariable('x1', lowBound=0)
x2 = pulp.LpVariable('x2', lowBound=0)
x3 = pulp.LpVariable('x3', lowBound=0)
x4 = pulp.LpVariable('x4', lowBound=0)
x5 = pulp.LpVariable('x5', lowBound=0)

# Fungsi tujuan (minimasi biaya)
model += 3000*x1 + 4000*x2 + 5000*x3 + 6000*x4 + 7000*x5

# Kendala permintaan
model += x1 >= 20
model += x2 >= 30
model += x3 >= 25
model += x4 >= 15
model += x5 >= 10

# Kendala kapasitas gudang
model += x1 + x2 + x3 + x4 + x5 <= 120

# Menyelesaikan model
model.solve()

# Menampilkan hasil
print("Status:", pulp.LpStatus[model.status])
print("Jumlah distribusi optimal:")
print("Toko A:", x1.varValue)
print("Toko B:", x2.varValue)
print("Toko C:", x3.varValue)
print("Toko D:", x4.varValue)
print("Toko E:", x5.varValue)

print("Total Biaya Distribusi = Rp", pulp.value(model.objective))
