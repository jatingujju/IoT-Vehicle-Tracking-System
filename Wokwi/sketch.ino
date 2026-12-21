// Wokwi-only ESP32 demo. The GPS feed and lock are simulated.
// LED pins indicate lock and alarm only. No vehicle interfaces.
#include <Arduino.h>
const int LOCK_LED=25, ALARM_LED=26;
bool armed=true, moving=false;
int meters=0;
unsigned long lastTick=0;
void report(){
  bool outside=meters>200;
  bool alarm=(moving && armed)||outside;
  digitalWrite(LOCK_LED,armed?HIGH:LOW);
  digitalWrite(ALARM_LED,alarm?HIGH:LOW);
  double lat=12.9716+meters*180.0/(6371000.0*PI);
  Serial.printf("{\"lat\":%.6f,\"lon\":77.594600,\"speed\":%d,\"locked\":%s,\"distance_m\":%d,\"outside\":%s,\"alarm\":%s}\n",
     lat,moving?54:0,armed?"true":"false",meters,outside?"true":"false",alarm?"true":"false");
}
void setup(){
  Serial.begin(115200);
  pinMode(LOCK_LED,OUTPUT);pinMode(ALARM_LED,OUTPUT);
  Serial.println("Virtual GPS | T theft, S stop, U unlock, D drive, L lock, R reset");
  report();
}
void loop(){
  if(Serial.available()){
    char c=Serial.read();
    if(c=='R'){meters=0;moving=false;armed=true;}
    else if(c=='S')moving=false;
    else if((c=='L'||c=='U')&&!moving)armed=(c=='L');
    else if(((c=='T'&&armed)||(c=='D'&&!armed))&&!moving&&meters<300){
      moving=true;lastTick=millis();
    }else if(c!='\r'&&c!='\n')Serial.println("Command blocked. Stop first or reset.");
    report();
  }
  if(millis()-lastTick>=1000){
    lastTick=millis();
    if(moving){meters+=15;if(meters>=300)moving=false;}
    report();
  }
  delay(10);
}
