# Programming the Pico Without BOOTSEL

## Available Methods

### 1. Picoprobe (Cheapest - Uses Another Pico)
Use a second Raspberry Pi Pico as a debug probe.

#### Hardware Setup
Connect the debugger Pico to target Pico:

```
Debugger Pico    →    Target Pico
-----------------------------------------
GP2 (SWCLK)      →    SWCLK (Pin 24/GP16 area - see pinout)
GP3 (SWDIO)      →    SWDIO (Pin 25/GP17 area - see pinout)
GND              →    GND
```

Actual SWD pins on target Pico:
- **SWCLK**: Debug Pin (usually accessible on pin header or debug pads)
- **SWDIO**: Debug Pin (usually accessible on pin header or debug pads)
- Check your Pico pinout - SWD pins are typically near the USB connector

#### Software Setup
1. Flash picoprobe firmware to the debugger Pico:
```bash
# Download picoprobe firmware
wget https://github.com/raspberrypi/picoprobe/releases/latest/download/picoprobe.uf2
# Flash to debugger Pico using BOOTSEL mode (one-time only)
```

2. Update platformio.ini:
```ini
[env:pico_swd]
platform = https://github.com/maxgerhardt/platform-raspberrypi.git
board = pico
framework = arduino
board_build.core = earlephilhower

build_flags =
    -DUSE_DMA
    -DUSER_SETUP_LOADED=1
    -include src/TFT_setup.h

lib_deps =
    bodmer/TFT_eSPI@^2.5.43
    wire

; Debug and upload via picoprobe
upload_protocol = picoprobe
debug_tool = picoprobe

monitor_speed = 115200
```

3. Upload without BOOTSEL:
```bash
pio run -t upload
```

### 2. Raspberry Pi Debug Probe (Official - $12)
The official Raspberry Pi Debug Probe is a CMSIS-DAP compatible debugger.

#### Hardware Setup
```
Debug Probe          →    Target Pico
-----------------------------------------
SWCLK (Orange)       →    SWCLK
SWDIO (Yellow)       →    SWDIO
GND (Black)          →    GND
```

#### Configuration
```ini
[env:pico_debug_probe]
platform = https://github.com/maxgerhardt/platform-raspberrypi.git
board = pico
framework = arduino
board_build.core = earlephilhower

build_flags =
    -DUSE_DMA
    -DUSER_SETUP_LOADED=1
    -include src/TFT_setup.h

lib_deps =
    bodmer/TFT_eSPI@^2.5.43
    wire

upload_protocol = cmsis-dap
debug_tool = cmsis-dap

monitor_speed = 115200
```

### 3. CMSIS-DAP Compatible Debuggers
Any CMSIS-DAP debugger (DAPLink, etc.) will work.

Use the same configuration as Debug Probe above.

### 4. J-Link (Professional)
If you have a Segger J-Link:

```ini
[env:pico_jlink]
platform = https://github.com/maxgerhardt/platform-raspberrypi.git
board = pico
framework = arduino
board_build.core = earlephilhower

build_flags =
    -DUSE_DMA
    -DUSER_SETUP_LOADED=1
    -include src/TFT_setup.h

lib_deps =
    bodmer/TFT_eSPI@^2.5.43
    wire

upload_protocol = jlink
debug_tool = jlink

monitor_speed = 115200
```

## Complete platformio.ini with Multiple Environments

You can have multiple environments and choose which one to use:

```ini
[env:pico]
; Default environment - uses BOOTSEL (original)
platform = https://github.com/maxgerhardt/platform-raspberrypi.git
board = pico
framework = arduino
board_build.core = earlephilhower
upload_protocol = mbed

build_flags =
    -DUSE_DMA
    -DUSER_SETUP_LOADED=1
    -include src/TFT_setup.h

lib_deps =
    bodmer/TFT_eSPI@^2.5.43
    wire

monitor_speed = 115200

[env:pico_swd]
; SWD programming with picoprobe
platform = https://github.com/maxgerhardt/platform-raspberrypi.git
board = pico
framework = arduino
board_build.core = earlephilhower

build_flags =
    -DUSE_DMA
    -DUSER_SETUP_LOADED=1
    -include src/TFT_setup.h

lib_deps =
    bodmer/TFT_eSPI@^2.5.43
    wire

upload_protocol = picoprobe
debug_tool = picoprobe
monitor_speed = 115200
```

Then build and upload using:
```bash
# Use BOOTSEL method
pio run -e pico -t upload

# Use SWD with picoprobe
pio run -e pico_swd -t upload
```

## SWD Pin Locations on Pico

The Pico has dedicated SWD debug pins:
- **SWCLK**: Located near the USB connector (check board silkscreen or documentation)
- **SWDIO**: Located near the USB connector (check board silkscreen or documentation)
- **GND**: Any ground pin

Some Pico boards have debug headers pre-soldered, others may require:
- Soldering to debug pads
- Using pogo pins
- Using a debug connector if available

## Benefits of SWD Programming

1. **No BOOTSEL needed** - Direct upload via SWD
2. **Debugging support** - Set breakpoints, step through code
3. **Faster development** - No need to physically access the board
4. **Serial monitor works** - Can upload and monitor in one command

## Commands

```bash
# Build
pio run -e pico_swd

# Upload via SWD
pio run -e pico_swd -t upload

# Debug
pio debug -e pico_swd

# Upload and monitor
pio run -e pico_swd -t upload && pio device monitor
```

## Troubleshooting

### "Can't find device"
- Check wiring (SWCLK, SWDIO, GND)
- Ensure debugger firmware is properly installed
- Try different USB port
- Check that target Pico has power

### "Upload failed"
- Verify SWD pins are correctly connected
- Check that debugger is recognized: `pio device list`
- Try resetting the target Pico
- Ensure no other process is using the debugger

### OpenOCD errors
Install OpenOCD:
```bash
# Ubuntu/Debian
sudo apt-get install openocd

# macOS
brew install openocd
```

## Recommended Setup

**Best for development**: Picoprobe (uses spare Pico, costs ~$4)
- One-time setup with BOOTSEL for the debugger
- All future uploads via SWD
- Full debugging capabilities
- No need to access target board physically
