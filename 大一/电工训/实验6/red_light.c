int ledPin = 10;    // 定义数字10接口控制LED

void setup() {  
    pinMode(ledPin, OUTPUT);    // 设置数字10为输出模式
    pinMode(13, OUTPUT);        // 设置数字13为输出模式（关闭板载LED）
    digitalWrite(13, LOW);      // 初始化时关闭数字13的LED
}  

void loop() {  
    digitalWrite(ledPin, HIGH);    // 点亮数字10的LED  
    delay(1000);                   // 延时1秒  
    digitalWrite(ledPin, LOW);     // 熄灭数字10的LED  
    delay(1000);                   // 延时1秒  
}