// Bench surrogate. Active low with pullups, unlike Feather D1 and D2.
const int pins[]={4,5,6};
bool raw[3]={1,1,1},stable[3]={1,1,1},lost=false;
unsigned long changed[3]={};
int page=0,events=0;
void setup(){
 Serial.begin(115200);
 for(int p:pins) pinMode(p,INPUT_PULLUP);
}
void loop(){
 unsigned long now=millis();
 for(int i=0;i<3;i++){
  bool v=digitalRead(pins[i]);
  if(raw[i]!=v){raw[i]=v;changed[i]=now;}
  if(stable[i]!=v && now-changed[i]>=25){
   stable[i]=v;
   if(!v){
    if(i==2) lost=!lost;
    else page=(page+(i==0?2:1))%3;
    Serial.printf("SIM event=%d page=%d cadence=%s\n",++events,page+1,lost?"--":"75");
   }
  }
 }
 delay(1);
}
