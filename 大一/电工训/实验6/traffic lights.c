void loop() {
    digitalWrite(redled, HIGH);   // 红灯亮5秒
    delay(5000);
    digitalWrite(redled, LOW);
    
    digitalWrite(greenled, HIGH); // 绿灯亮5秒
    delay(5000);
    digitalWrite(greenled, LOW);
    
    digitalWrite(yellowled, HIGH);// 黄灯亮1秒
    delay(1000);
    digitalWrite(yellowled, LOW);
}