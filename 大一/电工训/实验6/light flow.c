int BASE = 2;
int NUM = 6;

void setup() {
    for (int i = BASE; i < BASE + NUM; i++) {
        pinMode(i, OUTPUT);
    }
}

void loop() {
    // 顺序熄灭
    for (int i = BASE; i < BASE + NUM; i++) {
        digitalWrite(i, LOW);
        delay(200);
    }
    // 顺序点亮
    for (int i = BASE; i < BASE + NUM; i++) {
        digitalWrite(i, HIGH);
        delay(200);
    }
}