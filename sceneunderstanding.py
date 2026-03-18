import math

class nucleus:
    id:list[int]
    links:dict[nucleus,int]
    def __init__(self, id:list[int]):
        self.id = id
        self.links = {}


def calculate_angle(P1, P2, P3):
    result = math.atan2(P3[1] - P1[1], P3[0] - P1[0]) - math.atan2(P2[1] - P1[1], P2[0] - P1[0])
    
    return math.degrees(result)%360

def create_link_from_id(a:int, b:int, nuclei):
    aObj = None
    bObj = None
    for x in nuclei:
        if x.id[0] == a:
            aObj = x
        if x.id[0] == b:
            bObj = x
    if bObj in aObj.links:
        aObj.links[bObj] = aObj.links[bObj] + 1
        bObj.links[aObj] = bObj.links[aObj] + 1
    else:
        aObj.links[bObj] = 1
        bObj.links[aObj] = 1

def combine(a:nucleus, b:nucleus) -> nucleus:
    c = nucleus(a.id + b.id)
    for link in a.links:
        if link in b.links:
            c.links[link] = a.links[link] + b.links[link]
            del b.links[link]
        else:
            c.links[link] = a.links[link]
    for link in b.links:
        c.links[link] = b.links[link]
    return c

#enable exactly ONE of the following data blocks

""" CUBE DATA       -  Delete/add # at the beginning of this line to enable/disable this data
data = {
    "vertex-data": [
        {"id": "A", "coords": [1, 1], "kind-list": ["B", 4, "G", 1, "B"]},
        {"id": "B", "coords": [1, 5], "kind-list": ["C", 4, "A", 1, "E", 2, "C"]},
        {"id": "C", "coords": [3, 7], "kind-list": ["B", 2, "D", 4, "B"]},
        {"id": "D", "coords": [8, 7], "kind-list": ["C", 2, "E", 3, "F", 4, "C"]},
        {"id": "E", "coords": [6, 5], "kind-list": ["D", 2, "B", 1, "G", 3, "D"]},
        {"id": "F", "coords": [8, 3], "kind-list": ["D", 3, "G", 4, "D"]},
        {"id": "G", "coords": [6, 1], "kind-list": ["F", 3, "E", 1, "A", 4, "F"]}
    ],
    "background": 4
}
#"""

#""" ONE DATA        -  Delete/add # at the beginning of this line to enable/disable this data
data = {
    "vertex-data":
    [
        {"id":"A", "coords":[156, -1189], "kind-list":["B",1,"C",2,"E",6,"B"]},
        {"id":"B", "coords":[720, -1189], "kind-list":["C",1,"A",6,"C"      ]}, 
        {"id":"C", "coords":[718, -974],  "kind-list":["K",2,"A",1,"B",6,"K"]},  
        {"id":"D", "coords":[351, -946],  "kind-list":["H",4,"E",2,"K",3,"H"]},  
        {"id":"E", "coords":[222, -875],  "kind-list":["F",6,"A",2,"D",4,"F"]},  
        {"id":"F", "coords":[101, -808],  "kind-list":["E",4,"G",6,"E"      ]},  
        {"id":"G", "coords":[189, -176],  "kind-list":["F",4,"H",5,"I",6,"F"]},  
        {"id":"H", "coords":[314, -487],  "kind-list":["G",4,"D",3,"I",5,"G"]},  
        {"id":"I", "coords":[489, -359],  "kind-list":["J",6,"G",5,"H",3,"J"]},  
        {"id":"J", "coords":[677, -811],  "kind-list":["I",3,"K",6,"I"      ]},  
        {"id":"K", "coords":[540, -874],  "kind-list":["J",3,"D",2,"C",6,"J"]} 
    ],
    "background":6
}
#"""

""" TRIAL DATA      -  Delete/add # at the beginning of this line to enable/disable this data
data = {            #note - TRIAL is not fully identified
    "vertex-data":
    [
        {"id":"A",  "coords":[262, -2375],  "kind-list":["J",14,"B",1,"J"]},                     
        {"id":"B",  "coords":[337, -2545],  "kind-list":["L",1,"A",14,"C",2,"L"]},               
        {"id":"C",  "coords":[499, -2559],  "kind-list":["I",2,"B",14,"I"]},                     
        {"id":"D",  "coords":[794, -1418],  "kind-list":["E",5,"M",1,"L",6,"E"]},                
        {"id":"E",  "coords":[961, -1426],  "kind-list":["F",5,"D",6,"F"]},                      
        {"id":"F",  "coords":[1031, -1591], "kind-list":["E",6,"L",2,"G",5,"E"]},                
        {"id":"G",  "coords":[944, -1754],  "kind-list":["F",2,"H",7,"U",5,"F"]},                
        {"id":"H",  "coords":[878, -1865],  "kind-list":["G",2,"I",8,"W",7,"G"]},                
        {"id":"I",  "coords":[763, -2077],  "kind-list":["H",2,"C",14,"Y",8,"H"]},               
        {"id":"J",  "coords":[554, -1842],  "kind-list":["K",3,"N",14,"A",1,"K"]},               
        {"id":"K",  "coords":[670, -1628],  "kind-list":["M",4,"O",3,"J",1,"M"]},                
        {"id":"L",  "coords":[869, -1586],  "kind-list":["F",6,"D",1,"B",2,"F"]},                
        {"id":"M",  "coords":[733, -1518],  "kind-list":["D",5,"Q",4,"K",1,"D"]},                
        {"id":"N",  "coords":[298, -1564],  "kind-list":["O",14,"J",3,"O"]},                     
        {"id":"O",  "coords":[318, -1243],  "kind-list":["P",14,"N",3,"K",4,"P"]},               
        {"id":"P",  "coords":[154, -1061],  "kind-list":["Q",14,"O",4,"Q"]},                     
        {"id":"Q",  "coords":[165, -898],   "kind-list":["R",14,"P",4,"M",5,"R"]},               
        {"id":"R",  "coords":[656, -915],   "kind-list":["S",14,"Q",5,"S"]},                     
        {"id":"S",  "coords":[808, -1087],  "kind-list":["T",14,"R",5,"T"]},                     
        {"id":"T",  "coords":[977, -1101],  "kind-list":["BB",14,"S",5,"BB"]},                   
        {"id":"U",  "coords":[1097, -1921], "kind-list":["V",5,"G",7,"W",9,"V"]},                
        {"id":"V",  "coords":[1746, -1948], "kind-list":["BB",5,"U",9,"GG",10,"BB"]},            
        {"id":"W",  "coords":[1086, -2081], "kind-list":["X",9,"U",7,"H",8,"X"]},                
        {"id":"X",  "coords":[1248, -2095], "kind-list":["W",8,"Y",9,"W"]},                      
        {"id":"Y",  "coords":[1224, -2579], "kind-list":["Z",9,"X",8,"I",14,"Z"]},               
        {"id":"Z",  "coords":[1717, -2611], "kind-list":["FF",9,"Y",14,"FF"]},                   
        {"id":"AA",  "coords":[1580, -2113], "kind-list":["CC",9,"DD",14,"CC"]},                  
        {"id":"BB",  "coords":[1430, -1595], "kind-list":["II",14,"T",5,"V",10,"II"]},            
        {"id":"CC",  "coords":[1675, -2118], "kind-list":["GG",9,"AA",14,"HH",10,"GG"]},          
        {"id":"DD",  "coords":[1569, -2282], "kind-list":["AA",9,"EE",13,"FF",14,"AA"]},          
        {"id":"EE",  "coords":[1564, -2435], "kind-list":["FF",13,"DD",9,"FF"]},                  
        {"id":"FF",  "coords":[1721, -2444], "kind-list":["DD",13,"EE",9,"Z",14,"DD"]},           
        {"id":"GG",  "coords":[1741, -2113], "kind-list":["V",9,"CC",10,"V"]},                    
        {"id":"HH",  "coords":[1897, -2283], "kind-list":["LL",12,"JJ",10,"CC",14,"LL"]},         
        {"id":"II",  "coords":[1495, -464], "kind-list":["KK",14,"BB",10,"JJ",11,"KK"]},         
        {"id":"JJ",  "coords":[1968, -808], "kind-list":["KK",11,"II",10,"HH",12,"KK"]},         
        {"id":"KK",  "coords":[2160, -170], "kind-list":["II",11,"JJ",12,"LL",14,"II"]},         
        {"id":"LL",  "coords":[2094, -1645], "kind-list":["KK",12,"HH",14,"KK"]}
    ],
    "background":14
}
#"""

background = data["background"]


def get_vertex(id):
    res = [v for v in data["vertex-data"] if v["id"] == id]
    return res[0]["coords"] 


#PREP

current_nuclei:list = []
gotten = []
for vertex in data["vertex-data"]:
    for x in vertex["kind-list"]:
        if isinstance(x, int):
            if x not in gotten: #if the data is an int, and that int has not alredy been turned into a nucleus
                gotten.append(x)
                current_nuclei.append(nucleus([x])) #initialize a nucleus and add it to list current_nuclei
        

# ------------------------------------
#| VERTEX ANALYSIS AND REGION LINKING |
# ------------------------------------

print("---------------------")
print("CLASSIFYING VERTICES:")
print("---------------------")

for point in data["vertex-data"]:
    if len(point["kind-list"]) == 5:
        print("Vertex" , point["id"] , "is an L.") 
    if len(point["kind-list"]) != 7: #if point does not have 3 intersecting lines
        continue
    P2name = point["kind-list"][0]
    P2 = get_vertex(P2name)
    P3name = point["kind-list"][2]
    P3 = get_vertex(P3name)
    angle = calculate_angle(point["coords"],P2, P3)
    print("Angle between " , P2name , ", ", point["id"] , ", and " , P3name , ": " , angle)
    if angle > 175 and angle < 185:
       print("Vertex" , point["id"] , "is a T.")
       continue
    if angle > 180:
        print("Vertex" , point["id"] , "is an arrow. Creating link between regions" , point["kind-list"][3] , "and" , point["kind-list"][5])
        #create link between regions in kind list at index 3 and 5
        create_link_from_id(point["kind-list"][3], point["kind-list"][5], current_nuclei)
        continue
    P2 = P3
    P2name = P3name
    P3name = point["kind-list"][4]
    P3 = get_vertex(P3name)
    angle = calculate_angle(point["coords"],P2, P3)
    print("Angle between " , P2name , ", ", point["id"] , ", and " , P3name , ": " , angle)
    if angle > 175 and angle < 185:
       print("Vertex" , point["id"] , "is a T.")
       continue
    if angle > 180:
        print("Vertex" , point["id"] , "is an arrow. Creating link between regions" , point["kind-list"][1] , "and" , point["kind-list"][5])
        #create link between regions in kind list at index 1 and 5
        create_link_from_id(point["kind-list"][1], point["kind-list"][5], current_nuclei)
        continue
    P2 = P3
    P2name = P3name
    P3name = point["kind-list"][6]
    P3 = get_vertex(P3name)
    angle = calculate_angle(point["coords"],P2, P3)
    print("Angle between " , P2name , ", ", point["id"] , ", and " , P3name , ": " , angle)
    if angle > 175 and angle < 185:
       print("Vertex" , point["id"] , "is a T.")
       continue
    if angle > 180:
        print("Vertex" , point["id"] , "is an arrow. Creating link between regions" , point["kind-list"][3] , "and" , point["kind-list"][1])
        #create link between regions in kind list at index 1 and 3
        create_link_from_id(point["kind-list"][3], point["kind-list"][1], current_nuclei)
        continue
    #if you get here it must be a fork, so
    print("Vertex" , point["id"] , "is a fork. Creating link between regions" , point["kind-list"][1] , "and" , point["kind-list"][3] , ". Creating link between regions" , point["kind-list"][3] , "and" , point["kind-list"][5] , ". Creating link between regions" , point["kind-list"][1] , "and" , point["kind-list"][5])
    #create link between regions in kind list at index 1 and 3
    create_link_from_id(point["kind-list"][1], point["kind-list"][3], current_nuclei)
    #create link between regions in kind list at index 3 and 5
    create_link_from_id(point["kind-list"][3], point["kind-list"][5], current_nuclei)
    #create link between regions in kind list at index 1 and 5
    create_link_from_id(point["kind-list"][1], point["kind-list"][5], current_nuclei)

# -----------------
#| REGION GROUPING |
# -----------------

print("----------------")
print("MERGING REGIONS:")
print("----------------")

#create a queue containing all the regions
queue = []
bg = None
for x in current_nuclei: #stupid way of getting rid of the background
    if x.id == [background]:
        bg = x
current_nuclei.remove(bg)
for x in current_nuclei:
    if bg in x.links:
        del x.links[bg]
for x in current_nuclei:
    queue.append(x)

#GLOBAL
#for each region/nucleus a in queue
for a in queue:
    if a not in current_nuclei:
        continue
    continues = False
    #for each linked region/nucleus b
    for b in a.links:
        #if b is the background
        if b.id[0] == background:
            #delete the links
            continue
        elif b not in a.links:
            continue
        #if a and b have 2 or more links between them
        elif a.links[b] >= 2:
            #delete the connecting links from a to b and b to a
            del a.links[b]
            del b.links[a]
            #create a nucleus object c with the links and regions of both objects
            c = combine(a,b)
            #delete both objects from list of currently existing regions
            current_nuclei.remove(a)
            current_nuclei.remove(b)
            #for object d in list of currently existing regions
            for d in current_nuclei:
                #get sum of links to a and b
                # #create a number of links to c equal to the sum
                #delete links to a and b
                sum = 0
                if a in d.links:
                    sum = sum + d.links[a]
                    del d.links[a]
                if b in d.links:
                    sum = sum + d.links[b]
                    del d.links[b]
                if sum != 0:
                    d.links[c] = sum
            #add c to list of currently existing regions
            current_nuclei.append(c)
            #add c to queue
            queue.append(c)
            continues = True
            #print log message with info
            print("Merged nuclei" , a.id , "and" , b.id , "due to GLOBAL.")
            break
    if continues == True:
        continue

#SINGLEBODY
#for each region/nucleus a in list of currently existing regions
for a in current_nuclei:
    #if it is a region/has one region and has only one link(to nucleus/region b)
    if len(a.id) == 1 and len(a.links) == 1:
        b = None #stupid way to get b
        for x in a.links:
            b = x
        #delete the connecting links from a to b
        del b.links[a]
        #delete a from list of currently existing regions
        current_nuclei.remove(a)
        #add a to regions in b
        print("Merged nuclei" , a.id , "and" , b.id , "due to SINGLEBODY.")
        b.id = b.id + a.id



# --------------------
#| PRINT FINAL BODIES |
# --------------------
print("-------------")
print("FINAL BODIES:")
print("-------------")
i = 1
for a in current_nuclei:
    if a.id != [background]:
        print("Body", i, ":" , a.id)
        i = i + 1
    