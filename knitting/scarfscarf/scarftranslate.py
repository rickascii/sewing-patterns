with open("SCARF.csv") as file:
    data = file.read()[:-1]

bits = []
for i in data.split("\n"):
    line = []
    for b in i.split(","):
        if b=='1':
            line.append("@")
        else:
            line.append(".")
    bits.append(line)


rot = []
for i in range(len(bits[0])):
    rot.append([" "] * len(bits))

for i in range(len(bits)):
    for j in range(len(bits[i])):
        rot[j][i] = bits[i][j]

rot = rot[::-1]
#print("\n".join(''.join(l) for l in bits))
#print("\n".join(''.join(l) for l in rot))



def print_in_size(bitmap, width=1, height=1):
    string = ""
    for hpixel in range(len(bitmap)):
        for hsubpixel in range(height):
            for color in bitmap[hpixel]:
                string += color*width
            string += '\n'
    return string


#I want a W:H of 7:11

pattern = list(i[::-1] for i in bits) + [['.']*(len(bits[0]))]*2 + bits


pattern = list(["|"] + l + ["|"] for l in pattern)
print(print_in_size(pattern))



print("\n" + "="*len(pattern[0]) + "\n")
sts = print_in_size(pattern).replace("\n", '')

stps = 1 #stitches per second
wrap = 10 #seconds to turn pattern around
time = len(sts)/len(pattern[0]) / stps + len(pattern)*wrap

print(print_in_size(pattern))
print(len(pattern) * time/60)
print("%s stitches, %s inches" % (len(pattern[0]), len(pattern[0])/11))
