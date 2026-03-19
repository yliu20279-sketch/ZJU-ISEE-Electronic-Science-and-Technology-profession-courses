const int row1 = 2;       // UNO Pin2 接点阵 9 脚（行 1）  
const int row2 = 3;       // UNO Pin3 接点阵 14 脚（行 2）  
const int row3 = 4;       // UNO Pin4 接点阵 8 脚（行 3）  
const int row4 = 5;       // UNO Pin5 接点阵 12 脚（行 4）  
const int row5 = 17;      // UNO Pin17 接点阵 1 脚（行 5）（A3）  
const int row6 = 16;      // UNO Pin16 接点阵 7 脚（行 6）（A2）  
const int row7 = 15;      // UNO Pin15 接点阵 2 脚（行 7）（A1）  
const int row8 = 14;      // UNO Pin14 接点阵 5 脚（行 8）（A0）  

const int col1 = 6;       // UNO Pin6 接点阵 13 脚（列 1）  
const int col2 = 7;       // UNO Pin7 接点阵 3 脚（列 2）  
const int col3 = 8;       // UNO Pin8 接点阵 4 脚（列 3）  
const int col4 = 9;       // UNO Pin9 接点阵 10 脚（列 4）  
const int col5 = 10;      // UNO Pin10 接点阵 6 脚（列 5）  
const int col6 = 11;      // UNO Pin11 接点阵 11 脚（列 6）  
const int col7 = 12;      // UNO Pin12 接点阵 15 脚（列 7）  
const int col8 = 13;      // UNO Pin13 接点阵 16 脚（列 8）  

void setup()  
{  
    int i = 0;  
    for (i = 2; i < 18; i++)  
        pinMode(i, OUTPUT);  //设置为输出  
    for (i = 2; i < 18; i++)  
        digitalWrite(i, LOW);   //拉低、全灭  
}  

void loop()  
{  
    int i;  
    //the first LED turns on  
    digitalWrite(row1, HIGH);  
    digitalWrite(row2, LOW);  
    digitalWrite(row3, LOW);  
    digitalWrite(row4, LOW);  
    digitalWrite(row5, LOW);  
    digitalWrite(row6, LOW);  
    digitalWrite(row7, LOW);  
    digitalWrite(row8, LOW);  
    digitalWrite(col1, LOW);  
    digitalWrite(col2, HIGH);  
    digitalWrite(col3, HIGH);  
    digitalWrite(col4, HIGH);  
    digitalWrite(col5, HIGH);  
    digitalWrite(col6, HIGH);  
    digitalWrite(col7, HIGH);  
    digitalWrite(col8, HIGH);  
    delay(1000);  
    //turn off all  
    for (i = 2; i < 18; i++)  
        digitalWrite(i, LOW);  
    delay(1000);  
}  