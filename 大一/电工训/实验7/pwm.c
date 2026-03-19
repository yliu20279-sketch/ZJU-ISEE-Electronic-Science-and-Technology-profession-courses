



int potpin = 0; //定义模拟接口 0  
int ledpin = 11; //定义数字接口 11（PWM 输出）  
int val = 0; // 暂存来自传感器的变量数值  

void setup()  
{  
  pinMode(ledpin, OUTPUT); //定义数字接口 11 为输出  
  Serial.begin(9600); //设置波特率为 9600  
  //注意：模拟接口自动设置为输入  
}  

void loop()  
{  
  val = analogRead(potpin); // 读取传感器的模拟值并赋值给 val  
  Serial.println(val); //显示 val 变量  
  analogWrite(ledpin, val / 4); // 打开 LED 并设置亮度（PWM 输出最大值 255）  
  delay(10); //延时 10ms  
} 