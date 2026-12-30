#include "DHT.h"
#include <Wire.h>
#include <hd44780.h>
#include <hd44780ioClass/hd44780_I2Cexp.h>

// Create LCD object
hd44780_I2Cexp lcd;

#define DHTPIN 2
#define DHTTYPE DHT11

/* -------------------- Pin Definitions -------------------- */
#define FLAME_PIN       8     // Flame sensor digital output
#define BUZZER_PIN      4     // Active buzzer
#define LED_PIN         13    // Onboard LED
#define RESET_BUTTON    6     // Reset push button

/* -------------------- Alarm State -------------------- */
bool alarmLatched = false;


DHT dht(DHTPIN, DHTTYPE);

void setup() {
  
  pinMode(FLAME_PIN, INPUT);
  pinMode(BUZZER_PIN, OUTPUT);
  pinMode(LED_PIN, OUTPUT);
  pinMode(RESET_BUTTON, INPUT);  // Extrenal pull-up

  Serial.begin(9600);

  dht.begin();

  delay(2000);

  lcd.begin(16, 2);
  lcd.backlight();

}

void loop() 
{

  float h = dht.readHumidity();
  float t = dht.readTemperature();

  // Check sensor readings
  if (isnan(h) || isnan(t)) 
  {

    lcd.clear();
    lcd.print("Sensor Error");

  }
  else 
  {

    // Send both readings to Python
    Serial.print(t);
    Serial.print(",");
    Serial.print(h); 
    Serial.print(",");
    Serial.println(5);


    // Display temperature on LCD
    lcd.clear();

    lcd.setCursor(0, 0);
    lcd.print("Temp: ");
    lcd.print(t);
    lcd.print(" *C");

    // Display humidity on LCD
    lcd.setCursor(0, 1);
    lcd.print("Humdty: ");
    lcd.print(h);
    lcd.print(" %");
  }  
    
  int flameState = digitalRead(FLAME_PIN);
  int resetState = digitalRead(RESET_BUTTON);

  // Flame detected (most modules output LOW)
  if (flameState == LOW)
  {
    alarmLatched = true;
  }

  // Reset button pressed
  if (resetState == LOW)
  {
    alarmLatched = false;
  }

  
  if (alarmLatched)
  {
    lcd.clear();
    lcd.setCursor(0, 0);
    lcd.print("FLAME DETECTED");
    lcd.setCursor(0, 1);
    lcd.print("RESET REQUIRED");

    digitalWrite(BUZZER_PIN, HIGH);
    digitalWrite(LED_PIN, HIGH);

    Serial.print(t);
    Serial.print(",");
    Serial.print(h); 
    Serial.print(",");
    Serial.println(1);

  }
  else
  {
    
    digitalWrite(BUZZER_PIN, LOW);
    digitalWrite(LED_PIN, LOW);

    Serial.print(t);
    Serial.print(",");
    Serial.print(h); 
    Serial.print(",");
    Serial.println(0);

  }
  
  delay(3000);

}