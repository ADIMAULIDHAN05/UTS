kalimat = input ("Masukan kalimatnya :")
huruf = ""

kalimat = kalimat.lower()

jumlah = 0

for karakter in kalimat:
    if karakter:
        jumlah += 1
        
print (f"jumlah huruf dalam text adalah :{jumlah}")