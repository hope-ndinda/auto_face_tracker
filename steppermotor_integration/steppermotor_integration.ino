#include <Stepper.h>

const int stepsPerRevolution = 2048; // for 28BYJ-48
Stepper myStepper(stepsPerRevolution, 8, 10, 9, 11);

void setup() {
  Serial.begin(9600);
  myStepper.setSpeed(15); // adjust speed (RPM)
  Serial.println("Stepper ready");
}

void loop() {
  if (Serial.available() > 0) {
    char command = Serial.read();

    if (command == 'L') {
      myStepper.step(-100);  // Rotate left
    } 
    else if (command == 'R') {
      myStepper.step(100);   // Rotate right
    }
  }
}
