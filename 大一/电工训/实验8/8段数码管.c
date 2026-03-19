// 设置控制各段的数字 IO 脚
int a = 7; // 数字 IO 口 7 连接数码管 a 段
int b = 6; // 数字 IO 口 6 连接数码管 b 段
int c = 5; // 数字 IO 口 5 连接数码管 c 段
int d = 11; // 数字 IO 口 11 连接数码管 d 段
int e = 10; // 数字 IO 口 10 连接数码管 e 段
int f = 8; // 数字 IO 口 8 连接数码管 f 段
int g = 9; // 数字 IO 口 9 连接数码管 g 段
int dp = 4; // 数字 IO 口 4 连接数码管小数点段
void digital_1 (void) // 显示数字 1
{
unsigned char j;
digitalWrite (c, HIGH); // 点亮 c 段
digitalWrite (b, HIGH); // 点亮 b 段
for (j = 7; j <= 11; j++)
digitalWrite (j, LOW); //7~11 口相应段拉低：a,f,g,d,e
digitalWrite (dp, LOW); // 小数点不点亮
}
void digital_2 (void) // 显示数字 2
{
unsigned char j;
digitalWrite(b, HIGH);
digitalWrite(a, HIGH);
for (j = 9; j <= 11; j++)
digitalWrite(j, HIGH);
digitalWrite(dp, LOW);
digitalWrite(c, LOW);
digitalWrite(f, LOW);
}
void digital_3 (void) // 显示数字 3
{
unsigned char j;
digitalWrite(g, HIGH);
digitalWrite(d, HIGH);
for (j = 5; j <= 7; j++)
digitalWrite(j, HIGH);
digitalWrite(dp, LOW);
digitalWrite(f, LOW);
digitalWrite(e, LOW);
}
void digital_4 (void) // 显示数字 4
{
digitalWrite(c, HIGH);
digitalWrite(b, HIGH);
digitalWrite(f, HIGH);
digitalWrite(g, HIGH);
digitalWrite(dp, LOW);
digitalWrite(a, LOW);
digitalWrite(e, LOW);
digitalWrite(d, LOW);
}
void digital_5 (void) // 显示数字 5
{
unsigned char j;
for (j = 7; j <= 9; j++)
digitalWrite(j, HIGH);
digitalWrite(c, HIGH);
digitalWrite(d, HIGH);
digitalWrite(dp, LOW);
digitalWrite(b, LOW);
digitalWrite(e, LOW);
}
void digital_6 (void) // 显示数字 6
{
unsigned char j;
for (j = 7; j <= 11; j++)
digitalWrite(j, HIGH);
digitalWrite(c, HIGH);
digitalWrite(dp, LOW);
digitalWrite(b, LOW);
}
void digital_7 (void) // 显示数字 7
{
unsigned char j;
for (j = 5; j <= 7; j++)
digitalWrite(j, HIGH);
digitalWrite(dp, LOW);
for (j = 8; j <= 11; j++)
digitalWrite(j, LOW);
}
void digital_8 (void) // 显示数字 8
{
unsigned char j;
for (j = 5; j <= 11; j++)
digitalWrite(j, HIGH);
digitalWrite(dp, LOW);
}
void digital_9 (void) // 显示数字 9
{
digitalWrite(a, HIGH);
digitalWrite(b, HIGH);
digitalWrite(c, HIGH);
digitalWrite(d, HIGH);
digitalWrite(e, LOW);
digitalWrite(f, HIGH);
digitalWrite(g, HIGH);
digitalWrite(dp, HIGH);
}
void setup()
{
int i; // 变量声明
for (i = 4; i <= 11; i++)
pinMode (i, OUTPUT); // 设置 4 - 11 为输出口
}
void loop()
{
while (1)
{
digital_1 (); // 显示数字 1
delay (1000); // 延时 1s
digital_2 (); // 显示数字 2
delay (1000); // 延时 1s
digital_3 (); // 显示数字 3
delay (1000); // 延时 1s
digital_4 (); // 显示数字 4
delay (1000); // 延时 1s
digital_5 (); // 显示数字 5
delay (1000); // 延时 1s
digital_6 (); // 显示数字 6
delay (1000); // 延时 1s
digital_7 (); // 显示数字 7
delay (1000); // 延时 1s
digital_8 (); // 显示数字 8
delay (1000); // 延时 1s
digital_9 (); // 显示数字 9
delay (1000); // 延时 1s
}
}