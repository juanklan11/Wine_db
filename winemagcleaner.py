import heapq

class varietal:
    def __init__(self):
        self.variety = ""
        self.notes = []
        self.freqs = [0]*200
        self.match = []

    def setVariety(self, x):
        self.variety = x

    def appendNote(self, note):
        self.notes.append(note)
        
def removeVals(the_list, val):
   return [value for value in the_list if value != val]

f1 = "winemag_clean.csv"
data = open(f1,'r')
arg = data.readlines()
arr = []
for i in arg:
    arr.append(i.split(","))
master = []
varietals = []

#Populate object list
for i in arr[1:]:
    if i[0] not in varietals:
        varietals.append(i[0])
for i in varietals:
    v = varietal()
    v.setVariety(i)
    master.append(v)

#Computation
for j in master:
    for i in arr:
        if j.variety==i[0]:
            for x in range(1,5):
                note = i[x].strip().lower()
                if note and note not in j.notes:
                    j.appendNote(note)
                    index = j.notes.index(note)
                    j.freqs[index] +=1
                elif note and note in j.notes:
                    index = j.notes.index(note)
                    j.freqs[index] +=1
    j.freqs = removeVals(j.freqs, 0)
    
#Take input
i_args = ['apple','lemon zest']
compatible = []
compatibilities = []
for j in master:
    for i in i_args:
        # ensure each varietal is added only once (case-insensitive)
        if i.lower() in j.notes and j not in compatible:
            compatible.append(j)
for j in compatible:
    for q in j.notes:
        for i in i_args:
            if q == i.lower() and q not in j.match:
                j.match.append(j.freqs[j.notes.index(q)]/sum(j.freqs))
    compatibilities.append(sum(j.match))
#print(compatible[20].variety, compatible[20].match)
print("Best matching varietals are:")
# rank varietals by their compatibility score and show top five
ranked = sorted(((sum(j.match), j.variety) for j in compatible), reverse=True)
top_five = ranked[:5]
total = sum(score for score, _ in top_five) or 1
for score, variety in top_five:
    print(variety, f"{score/total*100}%")


        
    
        

                    
                    
                    
                
    




        
