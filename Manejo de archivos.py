import csv

lista_seguidores=[]
file=open("ponentes_seleccionados.csv",encoding="utf-8")

reader=csv.DictReader(file)

print("Ha dado publicidad, Nº Seguidores, Nombre completo: ")

for i in reader:
    if i["Ha dado publicidad"]=="SI":
        ha_dado_publicidad=i["Ha dado publicidad"]
        numero_seguidores=float(i["Nº Seguidores"])
        nombre_completo=i["Nombre completo"]
        lista_seguidores.append((ha_dado_publicidad, numero_seguidores, nombre_completo))
        lista_seguidores.sort()
        lista_seguidores.reverse()

print("Ha dado publicidad, Nº Seguidores, Nombre completo: ")       

for seguidores in lista_seguidores:
    print(str(seguidores[0])+ " - " + str(seguidores[1])+ " - "+ str(seguidores[2]))

file2=open("ponentes_nuevo.csv", "w",encoding="utf-8", newline="")

writer=csv.writer(file2)
writer.writerow(["Ha dado publicidad", "Nº Seguidores", "Nombre completo"])
for seguidores in lista_seguidores:
    writer.writerow(seguidores)


    



