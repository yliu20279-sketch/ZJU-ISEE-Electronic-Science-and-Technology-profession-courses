



int switchpin = 5; //声明数字口5  
int ledpin = 8; //声明数字口8  
int val = 0; //定义变量  

void setup()  
{  
pinMode(ledpin, OUTPUT); //数字 IO8 输出模式  
Serial.begin(9600); //设置串口波特率为 9600  
}  

void loop()  
{  
val = analogRead(switchpin);  
if (val > 512) //模拟电压值 512 正好电压是 2.5V  
digitalWrite(ledpin, HIGH); //大于 2.5V，拉高  
else //小于等于  
digitalWrite(ledpin, LOW); //拉低  
Serial.println(val);  
} 