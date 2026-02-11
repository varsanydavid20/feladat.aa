import locale
locale.setlocale(locale.LC_ALL, 'hu_HU.UTF-8')

fajl=open("llolo/nevek.txt","r", encoding="utf-8")

tart=fajl.read()
Lnevek=tart.split()
print(Lnevek)

print("Nevek száma:",len(Lnevek))   
nev=input("Add meg a nevet: ")
 
if nev in Lnevek:
    print("A név szerepel a listában.")
else:
    print("A név nem szerepel a listában.")