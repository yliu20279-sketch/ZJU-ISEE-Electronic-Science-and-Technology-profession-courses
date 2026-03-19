#include <Servo.h>
#include <EEPROM.h>

//int ledpin = 13;
int ENA = 3;
int ENB = 5;
int Left_motor_back = 14;
int Left_motor_go = 15;
int Right_motor_back = 17;
int Right_motor_go = 16;
int inputPin = 9;  // 定义超音波信号接收脚位
int outputPin = 8; // 定义超音波信号发射脚位

const int SensorLeft_Gnd = 6;     	//左循迹红外传感器
const int SensorRight_Gnd = 2;   	//右循迹红外传感器
int SR_Gnd;
int SL_Gnd;

const int SensorLeft_Bar = 13;     //左红外传感器
const int SensorRight_Bar = 12;    //右红外传感器
int SL_Bar;    //左红外传感器状态
int SR_Bar;    //右红外传感器状态

int Cruising_Flag = 0;
int Pre_Cruising_Flag = 0 ;

int Left_Speed_Hold = 150; //定义左侧速度变量
int Right_Speed_Hold = 150; //定义右侧速度变量

int Left_Speed[11] = {90, 106, 122, 138, 154, 170, 186, 203, 218, 234, 255}; //左侧速度档位
int Right_Speed[11] = {90, 106, 122, 138, 154, 170, 186, 203, 218, 234, 255}; //右侧速度档位

void MOTOR_GO_FORWARD() {
  digitalWrite(Right_motor_go, HIGH);    // 右电机前进
  digitalWrite(Right_motor_back, LOW);
  analogWrite(ENB, Right_Speed_Hold);
  digitalWrite(Left_motor_go, HIGH);     // 左电机前进
  digitalWrite(Left_motor_back, LOW);
  analogWrite(ENA, Left_Speed_Hold);
}

void MOTOR_GO_STOP() {
  digitalWrite(Right_motor_go, LOW);
  digitalWrite(Right_motor_back, LOW);
  digitalWrite(Left_motor_go, LOW);
  digitalWrite(Left_motor_back, LOW);
}

void MOTOR_GO_LEFT() {
  digitalWrite(Right_motor_go, HIGH);	  //右电机前进
  digitalWrite(Right_motor_back, LOW);
  analogWrite(ENB, 250);
  digitalWrite(Left_motor_go, LOW);
  digitalWrite(Left_motor_back, HIGH);
  analogWrite(ENA, 250);
}

void MOTOR_GO_RIGHT() {
  digitalWrite(Right_motor_go, LOW);
  digitalWrite(Right_motor_back, HIGH);
  analogWrite(ENB, 250);
  digitalWrite(Left_motor_go, HIGH);       //左电机前进
  digitalWrite(Left_motor_back, LOW);
  analogWrite(ENA, 250);
}

void MOTOR_GO_BACK() {
  digitalWrite(Right_motor_go, LOW);       //右轮后退
  digitalWrite(Right_motor_back, HIGH);
  analogWrite(ENB, Right_Speed_Hold);
  digitalWrite(Left_motor_go, LOW);        //左轮后退
  digitalWrite(Left_motor_back, HIGH);
  analogWrite(ENA, Left_Speed_Hold);
}
//#define MOTOR_GO_FORWARD  {digitalWrite(INPUT1,LOW);digitalWrite(INPUT2,HIGH);digitalWrite(INPUT3,LOW);digitalWrite(INPUT4,HIGH);}
//#define MOTOR_GO_BACK	  {digitalWrite(INPUT1,HIGH);digitalWrite(INPUT2,LOW);digitalWrite(INPUT3,HIGH);digitalWrite(INPUT4,LOW);}
//#define MOTOR_GO_LEFT	  {digitalWrite(INPUT1,HIGH);digitalWrite(INPUT2,LOW);digitalWrite(INPUT3,LOW);digitalWrite(INPUT4,HIGH);}
//#define MOTOR_GO_RIGHT	  {digitalWrite(INPUT1,LOW);digitalWrite(INPUT2,HIGH);digitalWrite(INPUT3,HIGH);digitalWrite(INPUT4,LOW);}
//#define MOTOR_GO_STOP	  {digitalWrite(INPUT1,LOW);digitalWrite(INPUT2,LOW);digitalWrite(INPUT3,LOW);digitalWrite(INPUT4,LOW);}

Servo servo1;// 创建舵机#1号
Servo servo2;// 创建舵机#2号

byte angle1 = 70;
byte angle2 = 60;

int buffer[3];  //串口接收数据缓存
int rec_flag;
int serial_data;
int Uartcount;

unsigned long Pretime;
unsigned long Nowtime;
unsigned long Costtime;

void FollowLine()   {
  SR_Gnd = digitalRead(SensorRight_Gnd);     //有反射信号：在白色区、LOW
  SL_Gnd = digitalRead(SensorLeft_Gnd);      //没有反射信号：黑线上、HIGH
  if (SL_Gnd == LOW && SR_Gnd == LOW)
    MOTOR_GO_FORWARD();
  else if (SL_Gnd == HIGH & SR_Gnd == LOW)   // 左循迹检测到黑线，车子向右偏离轨道，向左转
    MOTOR_GO_LEFT();
  else if (SR_Gnd == HIGH & SL_Gnd == LOW)   // 右循迹检测到黑线，车子向左偏离轨道，向右转
    MOTOR_GO_RIGHT();
  else                               // 都检测到黑线, 停止
    MOTOR_GO_STOP();
}

void Avoiding()  {
  SR_Bar = digitalRead(SensorRight_Bar);    //有反射信号：有障碍物、LOW
  SL_Bar = digitalRead(SensorLeft_Bar);     //无反射信号：无障碍物、HIGH
  if (SL_Bar == HIGH && SR_Bar == HIGH)     //无障碍物、前进
    MOTOR_GO_FORWARD();
  else if (SL_Bar == HIGH & SR_Bar == LOW)  //右边探测到有障碍物，有信号返回，向左转
    MOTOR_GO_LEFT();
  else if (SR_Bar == HIGH & SL_Bar == LOW)  //左边探测到有障碍物，有信号返回，向右转
    MOTOR_GO_RIGHT();
  else                              // 都有障碍物, 后退
  { MOTOR_GO_BACK();
    delay(450);
    MOTOR_GO_RIGHT();              //右旋转，调整方向
    delay(450);
  }
}

void FollowThing()  {
  SR_Bar = digitalRead(SensorRight_Bar);    //有反射信号：有障碍物、LOW
  SL_Bar = digitalRead(SensorLeft_Bar);     //无反射信号：无障碍物、HIGH
  if (SL_Bar == LOW && SR_Bar == LOW)     //有障碍物、前进
    MOTOR_GO_FORWARD();
  else if (SL_Bar == HIGH & SR_Bar == LOW)  //右边探测到有障碍物，有信号返回，向右转
    MOTOR_GO_RIGHT();
  else if (SR_Bar == HIGH & SL_Bar == LOW)  //左边探测到有障碍物，有信号返回，向左转
    MOTOR_GO_LEFT();
  else                              // 没有障碍物, 停止
    MOTOR_GO_STOP();
}

void ask_Distance()   {
  delay(200);
  digitalWrite(outputPin, LOW);
  delayMicroseconds(2);
  digitalWrite(outputPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(outputPin, LOW);
  float Ldistance = pulseIn(inputPin, HIGH);
  Ldistance = Ldistance / 5.8 / 10;
  //  Serial.print("L distance:");
  //  Serial.println(Ldistance);
  if (Ldistance < 35)  {
    MOTOR_GO_STOP();
  }
  else  {
    MOTOR_GO_FORWARD();
  }
}

void  Delayed() {
  int i;
  for (i = 0; i < 20; i++)  {
    //    digitalWrite(ledpin, LOW);
    delay(1000);
    //    digitalWrite(ledpin, HIGH);
    delay(1000);
  }
}

void setup() {
  //  pinMode(ledpin, OUTPUT);
  pinMode(ENA, OUTPUT);
  pinMode(ENB, OUTPUT);
  pinMode(Left_motor_back, OUTPUT);
  pinMode(Left_motor_go, OUTPUT);
  pinMode(Right_motor_back, OUTPUT);
  pinMode(Right_motor_go, OUTPUT);
  pinMode(SensorLeft_Gnd, INPUT);
  pinMode(SensorRight_Gnd, INPUT);
  pinMode(SensorLeft_Bar, INPUT); //定义左红外传感器为输入
  pinMode(SensorRight_Bar, INPUT); //定义右红外传感器为输入
  pinMode(inputPin, INPUT);
  pinMode(outputPin, OUTPUT);
  Delayed();
  //  digitalWrite(ledpin, LOW);

  Serial.begin(9600);
  //  digitalWrite(ENA, HIGH);
  //  digitalWrite(ENB, HIGH);
  analogWrite(ENA, Left_Speed_Hold);
  analogWrite(ENB, Right_Speed_Hold);

  servo1.attach(10);//定义舵机7控制口
  servo2.attach(11);//定义舵机8控制口
  Init_Steer();
}

void Cruising_Mod() {
  if (Pre_Cruising_Flag != Cruising_Flag)  {
    if (Pre_Cruising_Flag != 0)    {
      MOTOR_GO_STOP();
    }
    Pre_Cruising_Flag =  Cruising_Flag;
  }
  switch (Cruising_Flag)  {
    case 0x02: FollowLine(); return; //巡线模式
    case 0x03: Avoiding(); return; //避障模式
    //    case 0x04: ask_Distance(); return; //超声波避障模式
    case 0x04: FollowThing(); return; //超声波避障模式
    default: return;
  }
}

void Init_Steer() {
  servo1.write(angle1);
  servo2.write(angle2);
  angle1 = EEPROM.read(0x01);
  angle2 = EEPROM.read(0x02);
  if (angle1 == 255 && angle2 == 255)  {
    EEPROM.write(0x01, 70);
    EEPROM.write(0x02, 60);
    return;
  }
  servo1.write(angle1);
  servo2.write(angle2);
}

void loop() {
  while (1)  {
    Get_uartdata();
    UartTimeoutCheck();
    Cruising_Mod();
  }
}

void Communication_Decode() {
  if (buffer[0] == 0x00)  {
    switch (buffer[1])      {
      case 0x01: MOTOR_GO_FORWARD(); return;
      case 0x02: MOTOR_GO_BACK();    return;
      case 0x03: MOTOR_GO_LEFT();    return;
      case 0x04: MOTOR_GO_RIGHT();   return;
      case 0x00: MOTOR_GO_STOP();    return;
      default: return;
    }
  }
  else if (buffer[0] == 0x01)   {
    if (buffer[2] > 160)return;
    switch (buffer[1])    {
      case 0x07: angle1 = buffer[2]; servo1.write(angle1); return;
      case 0x08: angle2 = buffer[2]; servo2.write(angle2); return;
      default: return;
    }
  }
  else if (buffer[0] == 0x02) {  //调速
    int i, j;
    if (buffer[2] > 10)return;
    if (buffer[1] == 0x01) {  //左侧调档
      i = buffer[2];
      Left_Speed_Hold = Left_Speed[i] ;
      analogWrite(ENA, Left_Speed_Hold);
    }
    if (buffer[1] == 0x02) {  //右侧调档
      j = buffer[2];
      Right_Speed_Hold = Right_Speed[j] ;
      analogWrite(ENB, Right_Speed_Hold);
    } else return;
  }
  else if (buffer[0] == 0x33)  {//读取舵机角度并赋值
    Init_Steer(); return;
  }
  else if (buffer[0] == 0x32) {//保存命令
    EEPROM.write(0x01, angle1);
    EEPROM.write(0x02, angle2);
    return;
  }
  else if (buffer[0] == 0x13) {//模式切换开关
    switch (buffer[1])    {
      case 0x02: Cruising_Flag = 0x02; return;//巡线
      case 0x03: Cruising_Flag = 0x03; return;//避障
      case 0x04: Cruising_Flag = 0x04; return;//雷达避障
      case 0x00: Cruising_Flag = 0x00; return;//正常模式
      default: Cruising_Flag = 0x00; return; //正常模式
    }
  }
}

void Get_uartdata(void) {
  static int i;
  if (Serial.available() > 0)  {//判断串口缓冲器是否有数据装入
    serial_data = Serial.read();//读取串口
    if (rec_flag == 0)    {
      if (serial_data == 0xff)      {
        rec_flag = 1;
        i = 0;
        Costtime = 0;
      }
    }
    else    {
      if (serial_data == 0xff)      {
        rec_flag = 0;
        if (i == 3)        {
          Communication_Decode();
        }
        i = 0;
      }
      else      {
        buffer[i] = serial_data;
        i++;
      }
    }
  }
}

void UartTimeoutCheck(void) {
  if (rec_flag == 1)  {
    Costtime++;
    if (Costtime == 100000)    {
      rec_flag = 0;
    }
  }
}
