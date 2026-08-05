import time
import RPi.GPIO as GPIO
GPIO.setmode(GPIO.BOARD)
GPIO.setup(7, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

button_pressed = False
while True:
	if GPIO.input(7) == GPIO.HIGH and not button_pressed:
		print("Someone pressed the alert button!")
		button_pressed = True
		if button_pressed:
                    import requests

                    Bot_token = "8903675118:AAHX6D85qNQEI-5K3f-JPnYjtV4QNrVyvx8"
                    chat_id = "7799188313"
                    text = "you did it, you pressed the button!"

                    url = f"https://api.telegram.org/bot{Bot_token}/sendMessage?chat_id={chat_id}&text={text}"

                    payload = {
                        "chat_id": chat_id,
                        "text": text
                    }

                    requests.post(url, json=payload)
	elif GPIO.input(7) == GPIO.LOW:
		button_pressed = False
	time.sleep(0.1)

