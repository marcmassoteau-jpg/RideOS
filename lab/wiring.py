import json
p=[dict(type="board-esp32-s3-devkitc-1",id="esp",top=0,left=0,attrs={})]
c=[["esp:TX","$serialMonitor:RX","",[]],["esp:RX","$serialMonitor:TX","",[]]]
for i,color in enumerate(['green','blue','red']):
 b='b'+str(i)
 p.append(dict(type='wokwi-pushbutton',id=b,top=i*80,left=250,attrs=dict(color=color,key=str(i+1))))
 c.extend([[b+':1.l','esp:'+str(i+4),color,[]],[b+':2.l','esp:GND.1','black',[]]])
json.dump(dict(version=1,author='RideOS',editor='wokwi',parts=p,connections=c),open('wokwi/diagram.json','w'),indent=2)
