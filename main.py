while True:
    pins.digital_write_pin(DigitalPin.P0, 1)
    # LED ON
    basic.pause(1000)
    # 1 s
    pins.digital_write_pin(DigitalPin.P0, 0)
    # LED OFF
    basic.pause(1000)