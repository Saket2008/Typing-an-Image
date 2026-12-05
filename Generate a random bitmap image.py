import random as r

w = int(input("Enter image width in pixels: "))
h = int(input("Enter image height in pixels: "))

hw = str(hex(w))[2:].upper()
hh = str(hex(h))[2:].upper()

shw = "0"*(8-len(hw)) + hw
shh= "0"*(8-len(hh)) + hh

shw = shw[6:]+" "+shw[4:6]+" "+shw[2:4]+" "+shw[0:2]
shh = shh[6:]+" "+shh[4:6]+" "+shh[2:4]+" "+shh[0:2]

dat1="""
42 4D
00 00 00 00
00 00
00 00
36 00 00 00

28 00 00 00
"""

dat2="""
01 00
18 00
00 00 00 00
10 00 00 00
00 00 00 00
00 00 00 00
00 00 00 00
00 00 00 00

"""
header = dat1+shw+"\n"+shh+dat2
#print(header)

f=open("handmade bitmap.bmp", "wb")
f.write(bytes.fromhex(header))


n=w*h*6

def randhex(num):
    list1=[]
    for i in range(num):
        if i%100==0:
            print("\rGenerating: "+str(round((i)*100/(num),2))+"%     ",end="")
        k=r.randint(0,15)
        s=str(hex(k))[2].upper()
        list1.append(s)
    print("\nGenerated list!")
    return list1

hexlist = randhex(n)
l1=[]
l2=[]
for i in range(h):
    l2=[]
    for j in range(w):
        if j%100==0:
            print("\rRendering: "+str(round((w*i+j)*100/(w*h-1),2))+"%     ",end="")
        pix = hexlist[6*w*i+6*j]+hexlist[6*w*i+6*j+1]+" "+hexlist[6*w*i+6*j+2]+hexlist[6*w*i+6*j+3]+" "+hexlist[6*w*i+6*j+4]+hexlist[6*w*i+6*j+5]+" "
        f.write(bytes.fromhex(pix))
        l2.append(pix)
    m=(4-(w*3)%4)%4
    f.write(bytes.fromhex("00 "*m+"\n"))
    l2.append("00 "*m) #padding
    l1.append(l2)
    
print("\nBitmap image created!")
f.close()

f=open("Bitmap data.txt","w")
f.write(header)
for i in range(0,len(l1)):
    for j in l1[i]:
        f.write(j)
    f.write("\n")
    print("\rWriting: "+str(round(i*100/(len(l1)-1),2))+"%      ",end="")
print("\nData written!")
f.close()