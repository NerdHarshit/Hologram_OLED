#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SH110X.h>
#include "AnaFrames.h"

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64

#define SDA_PIN 8   // your working pins
#define SCL_PIN 9

Adafruit_SH1106G display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, -1);


const unsigned char* frames[] = {
 frame0,
frame1,frame2,frame3,frame4,frame5,frame6,frame7,frame8,frame9,frame10,
frame11,frame12,frame13,frame14,frame15,frame16,frame17,frame18,frame19,frame20,
frame21,frame22,frame23,frame24,frame25,frame26,frame27,frame28,frame29,frame30,
frame31,frame32,frame33,frame34,frame35,frame36,frame37,frame38,frame39,frame40,
frame41,frame42,frame43,frame44,frame45,frame46,frame47,frame48,frame49,frame50,
frame51,frame52,frame53,frame54,frame55,frame56,frame57,frame58,frame59,frame60,
frame61,frame62,frame63,frame64,frame65,frame66,frame67,frame68,frame69,frame70,
frame71,frame72,frame73,frame74,frame75,frame76,frame77,frame78,frame79,frame80,
frame81,frame82,frame83,frame84,frame85
};
int frameCount = sizeof(frames) / sizeof(frames[0]);

void setup() {
  Wire.begin(SDA_PIN, SCL_PIN);
  display.begin(0x3C, true);
  display.clearDisplay();
}

void loop() {
  for (int i = 0; i < frameCount; i++) {
    display.clearDisplay();
    display.drawBitmap(0, 0, frames[i], 128, 64, SH110X_WHITE);
    display.display();
    delay(100);
  }
}
