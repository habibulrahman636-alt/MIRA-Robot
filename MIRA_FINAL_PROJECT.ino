#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <Servo.h>

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_RESET -1
#define SERVO_PIN 9
#define TRIG_PIN 7
#define ECHO_PIN 8

Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, OLED_RESET);
Servo headServo;

bool pythonConnected = false;
unsigned long lastPythonSignal = 0;
unsigned long lastDistanceCheck = 0;
String currentMood = "";

void setup() {
  Serial.begin(9600);
  
  display.begin(SSD1306_SWITCHCAPVCC, 0x3C);
  display.clearDisplay();
  display.display();

  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);

  headServo.attach(SERVO_PIN);
  headServo.write(90);

  showCool();
}

float getDistance() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);
  long duration = pulseIn(ECHO_PIN, HIGH, 30000);
  return duration * 0.034 / 2;
}

void loop() {
  // Cek apakah Python masih aktif (timeout 3 detik)
  if (millis() - lastPythonSignal > 3000) {
    pythonConnected = false;
  }

  if (Serial.available() > 0) {
    char cmd = Serial.read();
    lastPythonSignal = millis();
    pythonConnected = true;

    if (cmd == 'H') { showHappy(); headServo.write(110); }
    else if (cmd == 'C') { showCool(); headServo.write(90); }
    else if (cmd == 'S') { showSad(); headServo.write(70); }
    else if (cmd == 'X') { showSurprised(); headServo.write(90); }
    else if (cmd == 'P') { lastPythonSignal = millis(); } // Ping
  }

  // Backup mode — sensor ultrasonik aktif kalau Python tidak connect
  if (!pythonConnected && millis() - lastDistanceCheck > 500) {
    lastDistanceCheck = millis();
    float distance = getDistance();

    if (distance > 0 && distance < 15) {
      if (currentMood != "happy") { showHappy(); headServo.write(110); currentMood = "happy"; }
    }
    else if (distance >= 15 && distance < 40) {
      if (currentMood != "cool") { showCool(); headServo.write(90); currentMood = "cool"; }
    }
    else {
      if (currentMood != "sad") { showSad(); headServo.write(70); currentMood = "sad"; }
    }
  }
}

void showHappy() {
  display.clearDisplay();
  display.fillRoundRect(22, 18, 28, 28, 10, WHITE);
  display.fillRoundRect(78, 18, 28, 28, 10, WHITE);
  display.drawLine(48, 50, 56, 56, WHITE);
  display.drawLine(56, 56, 72, 56, WHITE);
  display.drawLine(72, 56, 80, 50, WHITE);
  display.drawLine(49, 51, 57, 57, WHITE);
  display.drawLine(57, 57, 71, 57, WHITE);
  display.drawLine(71, 57, 79, 51, WHITE);
  display.display();
}

void showCool() {
  display.clearDisplay();
  display.fillRoundRect(18, 28, 32, 8, 4, WHITE);
  display.drawLine(18, 24, 50, 32, WHITE);
  display.fillRoundRect(78, 28, 32, 8, 4, WHITE);
  display.drawLine(78, 32, 110, 24, WHITE);
  display.fillTriangle(15, 20, 22, 18, 18, 26, WHITE);
  display.drawLine(50, 50, 70, 50, WHITE);
  display.drawLine(70, 50, 78, 47, WHITE);
  display.display();
}

void showSad() {
  display.clearDisplay();
  display.fillRoundRect(20, 26, 30, 22, 8, WHITE);
  display.fillTriangle(20, 26, 50, 26, 20, 38, BLACK);
  display.fillRoundRect(78, 26, 30, 22, 8, WHITE);
  display.fillTriangle(78, 26, 108, 26, 108, 38, BLACK);
  display.fillCircle(30, 54, 4, WHITE);
  display.fillCircle(34, 60, 2, WHITE);
  display.fillCircle(98, 54, 4, WHITE);
  display.drawLine(55, 58, 62, 52, WHITE);
  display.drawLine(62, 52, 66, 52, WHITE);
  display.drawLine(66, 52, 73, 58, WHITE);
  display.display();
}

void showSurprised() {
  display.clearDisplay();
  display.fillCircle(36, 28, 16, WHITE);
  display.fillCircle(36, 28, 7, BLACK);
  display.fillCircle(92, 28, 16, WHITE);
  display.fillCircle(92, 28, 7, BLACK);
  display.fillCircle(64, 52, 6, WHITE);
  display.fillCircle(64, 52, 3, BLACK);
  display.display();
}
