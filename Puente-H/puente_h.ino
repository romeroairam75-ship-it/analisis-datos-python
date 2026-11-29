// PUENTE H - INVERSOR DE GIRO
// CONTROL AUTOMATICO CON PWM
// ARDUINO UNO

int velocidad = 0;

const int motorPWM = 11;
const int giroDerecha = 8;
const int giroIzquierda = 9;

void setup() {

  pinMode(motorPWM, OUTPUT);
  pinMode(giroDerecha, OUTPUT);
  pinMode(giroIzquierda, OUTPUT);

  detenerMotor();
}

void loop() {

  // GIRO HACIA LA DERECHA
  digitalWrite(giroDerecha, HIGH);
  digitalWrite(giroIzquierda, LOW);

  acelerar();

  desacelerar();

  detenerMotor();
  delay(1000);

  // GIRO HACIA LA IZQUIERDA
  digitalWrite(giroDerecha, LOW);
  digitalWrite(giroIzquierda, HIGH);

  acelerar();

  desacelerar();

  detenerMotor();
  delay(1000);
}

// AUMENTAR VELOCIDAD
void acelerar() {

  for (velocidad = 0; velocidad <= 255; velocidad++) {

    analogWrite(motorPWM, velocidad);
    delay(200);

  }
}

// DISMINUIR VELOCIDAD
void desacelerar() {

  for (velocidad = 255; velocidad >= 0; velocidad--) {

    analogWrite(motorPWM, velocidad);
    delay(200);

  }
}

// DETENER MOTOR
void detenerMotor() {

  analogWrite(motorPWM, 0);

  digitalWrite(giroDerecha, LOW);
  digitalWrite(giroIzquierda, LOW);

}
