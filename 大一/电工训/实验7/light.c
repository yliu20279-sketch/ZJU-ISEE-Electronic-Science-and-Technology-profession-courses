



int potpin=0; //定义模拟口 0 接光敏电阻  
int ledpin=11; //定义数字口 11 调节 LED 亮度  
int val=0; //定义变量 val  

void setup()  
{  
pinMode(ledpin,OUTPUT); //定义数字接口 11 为输出  
Serial.begin(9600); //设置波特率为 9600  
}  

void loop()  
{  
val=analogRead(potpin); //读取模拟值并赋值给 val  
Serial.println(val); //显示 val 变量数值  
analogWrite(ledpin, val/4); // 打开 LED 并设置亮度  
delay(10); //延时 0.01 秒  
} 