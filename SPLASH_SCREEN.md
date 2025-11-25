# Splash Screen Implementation

## Overview
The splash screen functionality has been successfully implemented to display the `image.png` (converted to 280x280) centered on the display when there is no connection to the zBitx radio software.

## What Was Implemented

### 1. Image Conversion
- Created `convert_image.py` script to convert PNG images to RGB565 format
- Converted `image.png` (460x460) to a 280x280 scaled version
- Generated `src/splash_image.h` containing the image data as a C array
- Image data: 78,400 pixels (156,800 bytes in flash)

### 2. Display Function
Added `display_splash_image()` function in `screen_gx.cpp` that:
- Clears the screen
- Calculates centered position (display is 480x320)
- Displays the image using TFT_eSPI's `pushImage()` function

### 3. Connection Monitoring
Implemented automatic connection detection:
- Tracks when data is received from the radio via I2C
- 5-second timeout: if no data received for 5 seconds, connection is considered lost
- Automatically displays splash image when connection is lost
- Removes splash image when connection is restored

### 4. Startup Behavior
- Splash image is displayed immediately on startup
- Remains visible until first data is received from the radio
- Shows "Waiting for the zBitx to start..." message in field 9

## Usage

### Building
```bash
pio run
```

### Converting Custom Images
To use your own splash image:
```bash
python3 convert_image.py your_image.png
```
This will create `src/splash_image.h` with your custom image (scaled to 280x280).

### Uploading Firmware
1. Hold BOOTSEL button on Pico
2. Connect USB cable
3. Release BOOTSEL button
4. Copy `.pio/build/pico/firmware.uf2` to the Pico drive

## Technical Details

### Memory Usage
- **RAM**: 69.0% (180,920 / 262,144 bytes)
- **Flash**: 16.0% (334,720 / 2,093,056 bytes)
- Image data is stored in PROGMEM (flash memory)

### Image Format
- Original: 460x460 PNG
- Converted: 280x280 RGB565
- Format: uint16_t array in PROGMEM
- Each pixel: 2 bytes (RGB565 format)

### Connection Timeout
Defined in `zbitx_front_panel_sw.ino`:
```cpp
#define CONNECTION_TIMEOUT 5000  // 5 seconds without data = no connection
```
Adjust this value if needed for your setup.

## Files Modified
- `src/screen_gx.cpp` - Added splash display function
- `src/zbitx.h` - Added function declaration
- `src/zbitx_front_panel_sw.ino` - Added connection monitoring and startup display
- `src/splash_image.h` - Generated image data (new file)
- `convert_image.py` - Image conversion script (new file)

## Behavior

1. **Startup**: Splash image displayed immediately
2. **Connection Established**: Splash removed, normal UI shown
3. **Connection Lost**: After 5 seconds without data, splash reappears
4. **Connection Restored**: Splash removed, UI updates resume

## Notes
- The splash image is displayed whenever there's no active data communication
- Touch and encoder inputs still work when splash is displayed
- The connection monitor runs continuously in the main loop
- No performance impact on normal operation
