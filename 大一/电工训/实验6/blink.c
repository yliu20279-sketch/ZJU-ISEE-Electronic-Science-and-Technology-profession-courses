void setup() {
    pinMode(13, OUTPUT);
}

void loop() {
    digitalWrite(13, HIGH);  // 点亮LED
    delay(1000);
    digitalWrite(13, LOW);   // 熄灭LED
    delay(1000);
}