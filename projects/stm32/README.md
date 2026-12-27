# Joystick-controlled LED brightness

On an STM32F407VG Discovery board, I used SPI1 to read a joystick and TIM4 channel 1 to control the green LED. Watching the five-byte packet change in the debugger helped me check the input before working on brightness.

| Signal | Pin |
|---|---|
| Chip select | PA4 |
| SPI clock | PA5 |
| MISO / MOSI | PA6 / PA7 |
| Green LED | PD12 |

The low byte of Y is at index 2. Only two bits of byte 3 belong to Y. Mapping the full ten-bit range would leave the LED short of both endpoints with my calibration. I clamped readings to 213–833 and scaled that span to 100 timer counts. A 1 MHz timer tick and 100 counts per period give a 10 kHz PWM signal.

## Run the host example

This standalone C example illustrates the mapping without requiring board hardware or the course project. Run `cc -std=c11 -Wall -Wextra -Werror mapping.c -o mapping && ./mapping`. It checks the midpoint, endpoint saturation, unused bits and monotonicity across all 1,024 possible readings. It does not test SPI timing or physical LED output.

A separate motor-speed exercise had unstable encoder readings. I have excluded those readings from the validated results.
