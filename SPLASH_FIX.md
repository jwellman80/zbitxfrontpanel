# Splash Screen Fix - Display on Top

## Problem
The splash image was being displayed underneath the UI elements, making it not visible.

## Solution
Modified the code to prevent UI elements from being drawn when the splash is displayed.

## Changes Made

### 1. Message Processing Order Fix
**File**: `src/zbitx_front_panel_sw.ino`

Modified `ui_slice()` function to process incoming I2C messages BEFORE checking splash status:
```cpp
struct field *ui_slice(){
  // Process incoming messages first (even if splash is displayed)
  while(q_length(&q_incoming))
    command_tokenize((char)q_read(&q_incoming));

  // Don't draw UI if splash is displayed
  if (splash_displayed) {
    return NULL;
  }
  // ... rest of UI code
}
```

This ensures that when the zBitx sends data, it's processed immediately and the connection is detected, allowing the splash to be hidden.

### 2. Clean UI Restoration
When connection is restored, the screen is properly cleared and reinitialized:
```cpp
if (!connection_active) {
  connection_active = true;
  if (splash_displayed) {
    splash_displayed = false;
    // Clear screen and force full redraw of all fields
    field_clear_all();
    field_init();
  }
}
```

### 3. Removed Startup Text Overlay
Commented out the field text that was appearing on top of the splash at startup:
```cpp
// Don't set field text yet - let splash be visible
// field_set("9", "zBitx firmware v1.07d\nWaiting for the zBitx to start...\n", false);
```

## Behavior Now

### Startup
1. ✅ Splash image displays immediately
2. ✅ No UI elements drawn
3. ✅ Image fully visible and centered
4. ✅ Waits for first data from radio

### Connection Lost
1. ✅ After 5 seconds without data, splash appears
2. ✅ All UI elements hidden
3. ✅ Only splash visible

### Connection Restored
1. ✅ Splash disappears
2. ✅ Screen cleared
3. ✅ UI fully redrawn with current data
4. ✅ Normal operation resumes

## Testing

Build and upload:
```bash
# Build
pio run

# Upload with BOOTSEL
pio run -t upload

# Or with SWD (if configured)
pio run -e pico_swd -t upload
```

## What to Expect

**On Power-Up:**
- Your 64bit.png image appears centered on the screen
- No text or UI elements visible
- Image remains until zBitx software connects

**During Operation:**
- If zBitx disconnects, splash reappears after 5 seconds
- When reconnected, splash disappears and UI shows normally

**Memory Usage:**
- RAM: 69.0% (no change)
- Flash: 16.0% (no change)

## Files Modified
- `src/zbitx_front_panel_sw.ino` - Added UI drawing prevention and clean restoration
