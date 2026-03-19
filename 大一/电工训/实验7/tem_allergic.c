



int potpin = 0; //设置模拟端口 A0  
int ledpin = 11; //设置数字端口 11，后面用作 PWM 输出  
int val = 0; //声明变量 val  

void setup()  
{  
pinMode(ledpin, OUTPUT); //设置数字 11 为输出模式  
Serial.begin(9600); //设定波特率为 9600  
}  

void loop()  
{  
val = analogRead(potpin); //读取 A0 的模拟电压值，并赋值到 val  
val = 245 - val / 2;  
if (val < 0)  
val = 0;  
Serial.println(val);  
analogWrite(ledpin, val); //PWM 输出驱动 LED  
delay(100); //延时 100ms  
} 