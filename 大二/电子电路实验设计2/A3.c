#include <LiquidCrystal.h>
//LiquidCrystal display with:
//rs on pin 12
//enable on pin 11
//d4-7 on pins 5-2
LiquidCrystal lcd(12,11,5,4,3,2);

int ledPin = A1;
int relayPin = A2;
int aPin = 8;
int bPin = 7;
int buttonPin = 6;
int analogPin = A0;

float setTemp = 20.0;
float measureTemp;
char mode = 'C';   //can be changed to F
boolean override = false;
float hysteresis = 0.7;



void setup() {
  analogReference(INTERNAL); // 必须添加这行，启用内部稳定的1.1V基准
  lcd.begin(16,2);
  pinMode(ledPin,OUTPUT);
  pinMode(relayPin,OUTPUT);
  pinMode(aPin,INPUT);
  pinMode(bPin,INPUT);
  pinMode(buttonPin,INPUT);
  lcd.clear();
}

void loop() {
  static int count = 0;
  measureTemp = readTemp();
  if(!digitalRead(buttonPin))
  {
    override = !override;
    updateDisplay();
    delay(500);//debounce
  }
  int change = getEncoderTurn();
  setTemp = setTemp + change * 0.1;

  if(count == 1000)
  {
    updateDisplay();
    updateOutputs();
    count = 0;
  }
  count++;
}

int getEncoderTurn()
{
  // return -1, 0, or +1
  static int oldA=HIGH;
  static int oldB=HIGH;
  int result = 0;
  int newA=digitalRead(aPin);
  int newB=digitalRead(bPin);
  if (newA != oldA || newB != oldB)
  {
    // something has changed
    if(oldA == HIGH && newA==LOW)
    {
      result = -(oldB*2-1);
    }
  }
  oldA = newA;
  oldB = newB;
  return result;
}

float readTemp()
{
  // 静态变量，在多次循环中保持历史数值
  static float filteredTemp = 0.0;
  static boolean firstRun = true;

  long a = analogRead(analogPin);
  // 继续使用你修改正确的 1.1V 基准公式
  float rawTemp = 110.0 * a / 1023.0; 

  // 首次运行初始化
  if (firstRun) 
  {
    filteredTemp = rawTemp;
    firstRun = false;
  } 
  else 
  {
    // EMA 滤波核心：98% 信任历史稳定数据，仅让 2% 的瞬间跳变生效
    // 这能直接抹平继电器吸合那 1 毫秒内的尖峰数据
    filteredTemp = (filteredTemp * 0.98) + (rawTemp * 0.02);
  }
  
  return filteredTemp;
}

void updateOutputs()
{
  if(override||measureTemp<setTemp-hysteresis)
  {
    digitalWrite(ledPin,HIGH);
    digitalWrite(relayPin,HIGH);
  }
  else if(!override&&measureTemp>setTemp+hysteresis)
  {
    digitalWrite(ledPin,LOW);
    digitalWrite(relayPin,LOW);
  }
}

void updateDisplay()
{
  lcd.setCursor(0,0);
  lcd.print("Actual:");
  lcd.print(adjustUnits(measureTemp));
  lcd.print("o");
  lcd.print(mode);
  lcd.print(" ");

  lcd.setCursor(0,1);
  if(override)
  {
    lcd.print("OVERRIDE ON");
  }
  else
  {
    lcd.print("Set:");
    lcd.print(adjustUnits(setTemp));
    lcd.print("o");
    lcd.print(mode);
    lcd.print(" ");
  }
}

float adjustUnits(float temp)
{
  if(mode == 'C')
  {
    return temp;
  }
  else
  {
    return(temp*9)/5+32;
  }
}