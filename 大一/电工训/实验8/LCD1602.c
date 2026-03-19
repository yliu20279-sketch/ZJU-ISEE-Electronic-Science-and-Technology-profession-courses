#include <LiquidCrystal.h>                // 声明 1602 液晶的函数库
// 声明 1602 液晶的引脚所连接的 Arduino 数字端口，8 线或 4 线数据模式，任选其一
LiquidCrystal lcd(12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2);    // 8 数据口模式连线声明
// LiquidCrystal lcd(12, 11, 10, 5, 4, 3, 2);           // 4 数据口模式连线声明
int i;

void setup()
{
    lcd.begin(16, 2);                                // 初始化 1602 液晶工作模式，为 2 行 16 列字符
    while (1)
    {
        lcd.home();                                 // 把光标移回左上角，即从头开始输出
        lcd.print("Hello World");                   // 显示
        lcd.setCursor(0, 1);                         // 把光标定位在第 1 行，第 0 列
        lcd.print("Welcome to BST - Arduino");       // 显示
        delay(500);
        for (i = 0; i < 3; i++)
        {
            lcd.noDisplay();
            delay(500);
            lcd.display();
            delay(500);
        }
        for (i = 0; i < 24; i++)
        {
            lcd.scrollDisplayLeft();
            delay(500);
        }
        lcd.clear();
        lcd.setCursor(0, 0);                         // 把光标移回左上角，即从头开始输出
        lcd.print("Hi,");                            // 显示
        lcd.setCursor(0, 1);                         // 把光标定位在第 1 行，第 0 列
        lcd.print("Arduino is fun");                 // 显示
        delay(2000);
    }
}

void loop()
{                                               // 初始化已完成显示，主循环无动作
}