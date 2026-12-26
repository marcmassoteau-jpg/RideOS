from PIL import Image,ImageDraw,ImageFont
img=Image.new('RGB',(720,1200),'#19232a')
d=ImageDraw.Draw(img)
white='#eef4ea'
mint='#bdfa62'
grey='#aebbc4'
def text(x,y,t,size,c=white):
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf',size)
    d.text((x,y),t,font=f,fill=c,anchor='mm')
text(123,60,'09:42',44)
for i in range(4):d.rectangle((474+i*16,73-i*10,482+i*16,83),mint)
d.rounded_rectangle((581,40,667,82),8,outline=white,width=5)
d.rectangle((591,50,634,72),mint)
d.rectangle((669,52,675,69),white)
text(360,253,'34.8',256)
text(360,402,'K M / H',40,mint)
for y in [465,727,990]:d.line((32,y,688,y),fill='#596567',width=3)
d.line((360,510,360,945),fill='#596567',width=3)
for x,y,label,val in [(180,540,'DIST  KM','86.2'),(540,540,'TIME','2:38'),(180,800,'POWER  W','247'),(540,800,'BPM','148')]:
    text(x,y,label,32,grey)
    text(x,y+100,val,100)
d.line([(45,1137),(143,1102),(188,1114),(245,1073),(308,1098),(351,1062),(398,1095),(473,1041),(509,1067),(580,1029),(678,1064)],fill=mint,width=10,joint='curve')
img.save('dial.png')
