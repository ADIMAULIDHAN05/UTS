kalimat = input ("Masukan kalimatnya: ")
huruf = input("Masukan hiruf yangg ingin di cari :")

kalimat = kalimat.lower()
huruf = huruf.lower()
jumlah = 0
for totalnya in kalimat:
    if totalnya == huruf :
        jumlah +=1

print(f"jumlah huruf '{huruf}' dalm kalimat adalah  : {jumlah}")