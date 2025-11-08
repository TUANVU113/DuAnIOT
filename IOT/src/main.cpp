#include <Arduino.h>

#define LDR_PIN A0    // Chân cảm biến ánh sáng (DO digital)
#define LED_PIN 13    // Chân LED

bool manualMode = false; // Chế độ thủ công (true) hoặc tự động (false)
bool ledState = false;   // Trạng thái LED

void setup() {
  pinMode(LDR_PIN, INPUT);
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
  Serial.begin(9600); // Kết nối Serial với Python
}

void loop() {
  // Đọc giá trị cảm biến (digital, HIGH = sáng, LOW = tối)
  int ldrValue = digitalRead(LDR_PIN);

  // Gửi dữ liệu cảm biến qua Serial
  Serial.print("LDR:");
  Serial.print(ldrValue);
  Serial.print(",LED:");
  Serial.println(ledState ? "ON" : "OFF");

  // Nhận lệnh từ Python
  if (Serial.available() > 0) {
    char command = Serial.read();
    Serial.print("Received: "); Serial.println(command);  // Debug: In lệnh nhận
    if (command == 'M') { // Chuyển sang chế độ thủ công
      manualMode = true;
    } else if (command == 'A') { // Chuyển sang chế độ tự động
      manualMode = false;
    } else if (command == '1') { // Bật LED
      ledState = true;
      digitalWrite(LED_PIN, HIGH);
    } else if (command == '0') { // Tắt LED
      ledState = false;
      digitalWrite(LED_PIN, LOW);
    }
  }

  // Chế độ tự động: điều khiển LED dựa trên cảm biến
 if (!manualMode) {
    if (ldrValue == LOW) { // Trời sáng (LOW) -> tắt LED
      ledState = false;
      digitalWrite(LED_PIN, LOW);
    } else { // Trời tối (HIGH) -> bật LED
      ledState = true;
      digitalWrite(LED_PIN, HIGH);
    }
  }


  delay(200); // Đọc mỗi 200ms
}