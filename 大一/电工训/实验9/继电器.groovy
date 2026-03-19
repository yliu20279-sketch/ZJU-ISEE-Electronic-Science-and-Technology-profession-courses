



const int buttonPin = 2; // 按钮  
const int relayPin = 13; // 继电器线圈  
int relayState = 0; // 继电器状态  

void switchRelay() {  
    if (relayState == 0)  
        relayState = 1;  
    else  
        relayState = 0;  
    digitalWrite(relayPin, relayState);  
    Serial.print("Relay status:");  
    Serial.println(relayState);  
}  

void setup() {  
    Serial.begin(9600);  
    pinMode(buttonPin, INPUT);  
    pinMode(relayPin, OUTPUT);  
}  

void loop() {  
    int buttonState;  
    buttonState = digitalRead(buttonPin);  
    if (buttonState == HIGH) {  
        switchRelay(); // 切换继电器状态  
        delay(500);  
    }  
} 