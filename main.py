import requests
import simplekml


while True:
    lineId = input("Enter the power line id : ")
    url = f"https://api.openstreetmap.org/api/0.6/way/{lineId}/full.json"

    response = requests.get(url)

    data = response.json()

    # work on the output kml file

    nodes = {}
    line = []

    file  = simplekml.Kml()

    id = 0
    for Tower in data["elements"]:
        if Tower["type"] == "node":
            nodes[Tower["id"]] = (Tower["lon"], Tower["lat"])# add the tower as one node

            id += 1

        if Tower["type"] == "way":
            line = Tower["nodes"]
            
    

    coords = []

    TowerCount = 0
    for node in line:
        pos = nodes[node]
        coords.append(pos)

        # add towers as points
        file.newpoint(name=f"Tower {TowerCount}", coords = [pos])

        TowerCount +=1


    file.newlinestring(name=id, coords = coords)

    name = input("enter name of the .kml file : ")

    if name == "":
        name=f"{lineId}"

    try:
        file.save(f"{name}.kml")

        print("file saved successfully!! ")

    except Exception as e:
        print(f"an error happened : {e}")

