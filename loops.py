list_of_cloud=["aws","azure","gcp","digital ocean","utha","alibaba","oracle"]


print(list_of_cloud)

cloud="gcp"

list_of_cloud.append("IBM")

print(list_of_cloud)

print(len(list_of_cloud))

list_of_cloud.insert(0,"Hello cloud")

print(list_of_cloud)

for cloud in list_of_cloud:#Iteration of a list 
    print(" ")
    print(cloud)




