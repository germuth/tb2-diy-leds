# TB2 DIY LED Firmware (`gledopto-c016-tb2`)

This firmware is a small patch ([tb2_firmware.patch](tb2_firmware.patch)) on top of the open-source [Boardsesh](https://github.com/boardsesh/boardsesh) ESP32 board controller (`main` @ `12f768cc6f2c`), licensed under **Apache-2.0** (see [LICENSE-APACHE-2.0](LICENSE-APACHE-2.0)).

## What the Patch Adds
1. **True 12V WS2811 Power Limiter (`LedPowerModel`):** Caps total supply current at `2.5A` (configurable on `/tb2`) using real 12V pixel constants (`18 mA`/channel, `1.2 mA` idle/pixel, `100 mA` controller) instead of FastLED's hardcoded 5V WS2812 model, which would under-estimate 12V draw by ~2.5–3× and trip a `3A` brick on boot.
2. **Active-LOW `GPIO12` Relay Control + 10-Minute Idle Auto-Off:** Matches the Gledopto `GL-C-016WL-D`'s factory relay wiring (`LOW` = 12V ON, `HIGH` = 0V OFF). Automatically cuts `12V` to all pixels after 10 minutes dark (`<1W` standby). *(If your hardware revision uses an active-HIGH relay, remove `-D LED_POWER_ENABLE_ACTIVE_LOW=1` in `platformio.ini`.)*
3. **BLE at Boot (Works Without Wi-Fi):** Advertises immediately as `Tension Board#000001@3` using the standard Nordic UART LED protocol so the official Tension Board 2 iOS/Android app connects right away. Also forwards empty "clear board" frames cleanly.
4. **Runtime Color Order + `/tb2` Settings & Bench-Test Web UI:** Switch between all 6 byte orders (`RGB`, `GRB`, `BRG`, etc.), test LED `0/1/2` and single LEDs, tune power limits, and configure a webhook URL — all from `http://<controller-ip>/tb2` with zero reflashing.
5. **Local HTTP API + BLE Webhooks:**
   - `GET/POST /api/leds` — light holds over Wi-Fi from [TB2 Board Lab](https://github.com/germuth/tb2-board-lab) or your own scripts.
   - Non-blocking FreeRTOS webhook task POSTs every official-app BLE climb and clear event to your local server (`/api/ble/climb`).
6. **Built-In Wi-Fi OTA Updates:** After the initial USB-C flash, future firmware updates can be uploaded over Wi-Fi via `POST http://<controller-ip>/api/firmware/upload` (`gledopto-c016-tb2-10x8-ota.bin`).

---

## Option 1: Flash the Pre-Built Binary in Chrome (No Coding / No PlatformIO)
1. Download **`gledopto-c016-tb2-10x8-merged.bin`** from the **Releases** page (or the latest GitHub Actions workflow artifact).
2. Plug the `GL-C-016WL-D` into your computer via a **data-capable USB-C cable** *(leave `12V` power unplugged!)*.
   - **macOS note:** Many `GL-C-016WL-D` units use the WCH CH340K chip (`VID 0x1A86, PID 0x7522`), which Apple's built-in driver ignores. Install WCH's official macOS DriverKit app from [WCHSoftGroup/ch34xser_macos](https://github.com/WCHSoftGroup/ch34xser_macos) so `/dev/cu.wchusbserial*` appears. (Linux supports `0x7522` natively; Windows auto-installs or uses WCH's CH341SER driver.)
3. Open **[Espressif Web ESPTool](https://espressif.github.io/esptool-js/)** in Google Chrome / Edge:
   - Click **Connect** and pick the controller's serial port (`115200` or `230400` baud).
   - Set Flash Address to **`0x0`**, select **`gledopto-c016-tb2-10x8-merged.bin`**, and click **Program**.
   - Unplug USB-C when finished!

*(Optional safety backup before flashing: with `esptool`, you can save the factory WLED image first: `esptool --port <PORT> --baud 230400 read-flash 0x0 0x400000 stock_wled_backup.bin`.)*

---

## Option 2: Build & Flash From Source (Required for Other Board Sizes)
Install [PlatformIO Core](https://platformio.org/install/cli), then:

```bash
git clone https://github.com/boardsesh/boardsesh.git
cd boardsesh
git checkout 12f768cc6f2c
git apply /path/to/tb2_firmware.patch
```

### Customizing for Another Board Size (`12×8`, `10×12`, `12×12`)
Edit `embedded/projects/board-controller/platformio.ini` under `[env:gledopto-c016-tb2]`:
- **`10×8` (default):** `-D NUM_LEDS=305`, `-D TB2_POWER_LIMIT_MA=2500`
- **`12×8`:** `-D NUM_LEDS=368`, `-D TB2_POWER_LIMIT_MA=2500` *(or `4000` with a `5A` brick)*
- **`10×12`:** `-D NUM_LEDS=479`, `-D TB2_POWER_LIMIT_MA=4000` *(use a `12V 5A` brick)*
- **`12×12`:** `-D NUM_LEDS=578`, `-D TB2_POWER_LIMIT_MA=4000` *(use a `12V 5A` brick, AND raise `#define MAX_LEDS 600` in `embedded/libs/led-controller/src/led_controller.h`)*

Then compile and upload over USB-C (`12V` unplugged):
```bash
cd embedded
pio run -d projects/board-controller -e gledopto-c016-tb2 -t upload
```
