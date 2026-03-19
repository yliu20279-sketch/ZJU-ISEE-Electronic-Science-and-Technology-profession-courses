int ledpin = 11;
int inpin = 7;
int val;

void setup() {
    pinMode(ledpin, OUTPUT);
    pinMode(inpin, INPUT);
}

void loop() {
    val = digitalRead(inpin);
    if (val == LOW) {          // 按键按下时点亮LED
        digitalWrite(ledpin, HIGH);
    } else {
        digitalWrite(ledpin, LOW);
    }
}