"""MicroPython on Seeed XIAO RP2040. One set of measurements per run ID."""
from machine import Pin, SoftI2C
from time import sleep_ms, ticks_ms, ticks_diff

ADDRESS = 0x48
CONFIG = bytes((0x85, 0x83))  # A0 - A1, +/- 2.048 V, single shot, 128 SPS
PAIRS = 12
SAMPLES = 4
HEADER = 'run,pair,t_ms,off_counts,on_counts,delta_counts,delta_mV,clip'


def convert(bus):
    bus.writeto_mem(ADDRESS, 1, CONFIG)
    start = ticks_ms()
    while True:
        sleep_ms(2)
        if ticks_diff(ticks_ms(), start) > 50:
            raise OSError('ADS1115 timeout')
        if bus.readfrom_mem(ADDRESS, 1, 2)[0] & 0x80:
            break
    high, low = bus.readfrom_mem(ADDRESS, 0, 2)
    count = (high << 8) | low
    return count - 65536 if count & 32768 else count


def phase(bus, lamp, state):
    lamp.value(state)
    sleep_ms(20)
    values = [convert(bus) for _ in range(SAMPLES)]
    return sum(values) / SAMPLES, any(abs(x) >= 32760 for x in values)


def capture(bus, lamp, name, emit=print):
    try:
        allowed = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-'
        if not name or any(ch not in allowed for ch in name):
            raise ValueError('Use letters, numbers, underscores or dashes for the run ID')
        start = ticks_ms()
        for i in range(1, PAIRS + 1):
            off, a = phase(bus, lamp, 0)
            on, b = phase(bus, lamp, 1)
            lamp.value(0)
            delta = on - off
            emit('%s,%d,%d,%.2f,%.2f,%.2f,%.6f,%d' % (
                name, i, ticks_diff(ticks_ms(), start), off, on, delta,
                delta * 0.0625, int(a or b)))
    finally:
        lamp.value(0)


def main():
    lamp = Pin(28, Pin.OUT, value=0)
    bus = SoftI2C(sda=Pin(6), scl=Pin(7), freq=100000)
    if ADDRESS not in bus.scan():
        raise OSError('No ADC at 0x48. Check 3V3, GND, SDA, SCL and ADDR')
    print(HEADER)
    while True:
        name = input().strip()
        if name:
            try:
                capture(bus, lamp, name)
            except (ValueError, OSError) as error:
                print('# Run rejected:', error)


if __name__ == '__main__':
    main()
