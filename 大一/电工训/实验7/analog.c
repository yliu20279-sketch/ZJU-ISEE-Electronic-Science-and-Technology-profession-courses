
int potpin = 0; //指定模拟端口 A0  
int ledpin = 13; //指定 LED 端口 13  
int val = 0; //声明临时变量  

void setup()  
{  
  pinMode(ledpin, OUTPUT); //设置端口 13 为输出模式  
  Serial.begin(9600); //设置串口波特率为 9600  
}  

void loop()  
{  
  digitalWrite(ledpin, HIGH); //拉高端口 13，LED 点亮  
  delay(50); //延时 0.05 秒  
  digitalWrite(ledpin, LOW); //拉低端口 13，关闭 LED  
  delay(50); //延时 0.05 秒  
  val = analogRead(potpin); //读取 A0 口的电压值并赋值到 val  
  Serial.println(val); //串口发送 val 值  
} 