int redled = 10;    // 红灯引脚10
int yellowled = 9;  // 黄灯引脚9
int greenled = 8;   // 绿灯引脚8
int redpin = 7;     // 红灯按键引脚7
int yellowpin = 6;  // 黄灯按键引脚6
int greenpin = 5;   // 绿灯按键引脚5

void setup() {
    pinMode(redled, OUTPUT);
    pinMode(yellowled, OUTPUT);
    pinMode(greenled, OUTPUT);
    pinMode(redpin, INPUT_PULLUP);  // 启用内部上拉电阻
    pinMode(yellowpin, INPUT_PULLUP);
    pinMode(greenpin, INPUT_PULLUP);
}

void loop() {
    int red = digitalRead(redpin);
    digitalWrite(redled, (red == LOW) ? HIGH : LOW);  // 按下时点亮
    
    int yellow = digitalRead(yellowpin);
    digitalWrite(yellowled, (yellow == LOW) ? HIGH : LOW);
    
    int green = digitalRead(greenpin);
    digitalWrite(greenled, (green == LOW) ? HIGH : LOW);
}