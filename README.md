# DIY Tension Board 2 LEDs (~$200 vs. ~$2,000 Official Kit)

A simple, plug-and-play guide to add behind-the-hold RGB LEDs to a home **Tension Board 2** climbing wall for **~$200** instead of ~$2,000+.

- **No house wiring, no soldering, no glue:** Everything plugs together with snap connectors and runs off a regular low-voltage wall adapter (like a router power brick).
- **Works natively with the official Tension Board 2 app (iOS & Android):** Connects over Bluetooth just like an official kit — with or without Wi-Fi.
- **Works optionally with [TB2 Board Lab](https://github.com/germuth/tb2-board-lab):** A free local web app for multi-angle consensus grades, beta videos, desktop/phone wall lighting, fun test patterns, and automatic climb tracking.
- **Need plans for the wall itself?** See our companion **[Freestanding 10×8 TB2 Home Wall Build Guide](https://github.com/germuth/tb2-home-wall)** (~$700 frame & plywood + interactive ceiling height calculator).
- **Trivially expandable to any TB2 size (`10×8`, `12×8`, `10×12`, `12×12`) — Spray or Mirror:** Every board uses the same grid and wiring pattern; you just adjust the number of LEDs.
- **Safe to leave plugged in 24/7:** Automatically cuts power to all LEDs 10 minutes after you clear the wall.
- **Note on the clear hold caps:** To keep the build around ~$200, you'll want access to a **3D printer** (yours, a friend's, a local library/makerspace, or an online 3D-printing service like Craftcloud / PCBWay / JLCPCB where you upload our files and they mail them to you) — we printed ours for **~$5–$10 in plastic**, or you can buy the official caps from Tension Climbing for **an extra $300+**.

> **New to electronics or DIY hardware?** Don't be intimidated — if you ever get confused or hit a snag, point an AI assistant / coding agent at this repo and ask it to walk you through it step by step. That's basically how this whole setup was designed and built, and it worked great!

![TB2 10x8 DIY LED Wiring Diagram](docs/tb2_led_wiring.svg)

---

## The 5-Step Overview

1. **Order 4 parts** (and 3D-print or buy the clear front light caps).
2. **Load the firmware onto the controller** over USB-C (takes ~1 minute in Google Chrome — no coding required).
3. **Connect the controller to Wi-Fi & test the lights on the floor** before touching your wall.
4. **Tap the clear caps into the front of your holds, and push the LEDs in from the back** in a simple up-and-down snake.
5. **Open the official Tension Board 2 app**, connect over Bluetooth to **`Tension Board`**, and climb!

---

## Parts List (~$200 Total for a 10×8 Wall)

These exact specs are for a **`10×8` wall (`305` total holes — covers both Spray and Mirror)**. Have a larger wall? Check [Other Board Sizes](#adapting-to-other-board-sizes-spray--mirror) before ordering!

| # | Part | What to Buy | Est. Cost |
| :-: | :--- | :--- | :---: |
| **1** | **Custom LED Pixel Strings** | Order from **Ray Wu** (`ray@rita-light.com` / AliExpress Store `#701799`) — popular on Reddit (`r/homewalls`, holiday lighting forums) for custom LED setups and much cheaper than any domestic option, though custom orders typically take **~2–3 weeks** to arrive. Ask for **DDP shipping** (duties/tariffs prepaid). Exact spec in the email template below. | **`~$140–$170`** |
| **2** | **ESP32 LED Controller** | **GLEDOPTO `GL-C-016WL-D`** (search Amazon `B0F5B5WYV6` or `B0DT9QM25R`). Has a USB-C port, DC barrel jack, lever-clamp wire connectors, and a built-in power-saving relay. | **`~$21`** |
| **3** | **`12V 3A` Wall Power Adapter** | Any **UL-listed `12V 3A` (`36W`)** DC wall brick with a standard **`5.5 × 2.1 mm` center-positive** barrel plug (e.g., Mean Well `GST36U12-P1J` or a UL-listed Amazon equivalent). | **`~$15–$20`** |
| **4** | **Clear Light Caps & Extension Pipes** | **3D-print in Clear PETG** (we printed ours for **~$5–$10 in plastic**, or order via an online 3D-printing service — see [3D-Printed Light Caps](#3d-printed-light-caps--extension-pipes) below). **Or buy the official caps & pipes from Tension Climbing for an extra $300+.** | **`~$5–$10`** *(3D-printed)* |
| | **Tools** | **Required:** a **data-capable** USB-C cable. **Optional / helpful:** a multimeter (great for troubleshooting), painter's tape, black electrical tape (for any loose holes or taping off the unused end plug), and a rubber mallet (if any caps feel snug — most pushed right in by hand). | *On hand* |

### Copy-Paste Email to Order Custom LEDs From Ray Wu
Ordering custom string lengths from Ray means **zero soldering** and puts all the plugs neatly along the bottom of your wall:

> **To:** `ray@rita-light.com`  
> **Subject:** DDP quote: custom 12V WS2811 12mm pixels (87/87/87/44 strings)
>
> Hi Ray,
>
> Could I please get a **DDP** quote (shipping + duties included) to ZIP **[YOUR ZIP CODE]** for:
> - **DC12V WS2811 12mm diffused bullet pixels**, RGB order, 18AWG wire, **30cm of exposed wire between pixels**
> - **3 strings of 87 + 1 string of 44**, with 3-pin JST-SM connectors so they plug together in series, plus **10 loose spare pixels**
> - **One 2m 3-pin JST-SM input pigtail** (bare ends) for String 1
> - **One 2m V+/GND power-injection wire pair** at the output end of String 3 only. No other extra power wires, and please cap/seal the output end of String 4.
>
> Thanks!  
> [Your Name]

> **Tip before you order (check the framing behind your wall!):**  
> Depending on how your wall is framed, studs or horizontal blocking may cross between holes. Feeding 30+ LEDs on one long string through a small drilled framing hole is doable, **but not fun**. If you know where your framing crosses, consider asking Ray for **shorter string segments** (so you just pass a small plug through the framing hole and snap it together instead of threading dozens of bulbs through) or **longer wire spacing** at the crossing points!

---

## 3D-Printed Light Caps & Extension Pipes

Tension Board 2 holds have an open round hole in the center of each hold. The clear **Light Caps** press-fit into the front of every hold to block chalk and diffuse the LED light (and 5 extra-deep holds also take a short clear **Extension Pipe** from behind).

![3D-printed clear PETG light caps with flexible slotted fins](docs/photo_3d_printed_caps.jpg)

- **Don't own a 3D printer?** No problem! You have three easy options:
  1. Ask a friend with a printer or check your local public library / makerspace (we printed ours for **~$5–$10 in plastic** — ~190 g of filament, prints in a few hours).
  2. Upload the `.stl` files in [`light_caps/`](light_caps/) to an **online 3D-printing service** (such as **Craftcloud**, **PCBWay**, **JLCPCB**, or **Xometry**), pick **Clear / Translucent PETG**, and have them mailed to your door.
  3. Buy the official cap & pipe hardware bag directly from **Tension Climbing** for **an extra $300+**.
- **Material:** Use **Clear / Translucent PETG** (flexible and tough — avoid standard PLA, which tends to crack when tapped in). Full slicer settings are in [`light_caps/README_PRINT_INSTRUCTIONS.txt`](light_caps/README_PRINT_INSTRUCTIONS.txt).
- **Real-world fit tip (Large `10 mm` vs. Small `5 mm` caps):**
  - On our `10×8` Spray wall, the **`10 mm` Large caps** gripped great — we ended up using `10 mm` Large caps in about half of the "Small" holds too! The `5 mm` Small caps are short enough that their spring fins barely have room to flex and grip in slightly wider holds.
  - **What we recommend:** Print a **quick 5-cap test batch first** (a couple Large `10 mm`, a couple Small `5 mm`, and a couple `+0.25 mm` Loose-hold Small rescue caps) and test them on your own holds before printing all 267! For the full batch, print **extra `10 mm` Large caps** (e.g., ~220–240 Large + ~60–80 Small, or use the included `rescue_loose_hold_small_5mm_+0.25mm.stl` for any loose shallow holds) and only reach for a `5 mm` cap when a `10 mm` cap bottoms out before sitting flush.
- **Which cap goes where:** Open **[`docs/tb2_10x8_spray_cap_map.svg`](docs/tb2_10x8_spray_cap_map.svg)** on your phone while standing in front of the wall (blue `L` = Large `10 mm`, orange `S` = Small `5 mm`, red ring = deep hold needing an extension pipe from behind, grey dot = bare wood hole with **no cap**).

---

## Step-by-Step Guide

### Step 1: Seat the Front Light Caps
*Great to knock out while waiting for Ray's box to ship!*

1. Using **[`docs/tb2_10x8_spray_cap_map.svg`](docs/tb2_10x8_spray_cap_map.svg)** as a guide, press each clear cap into the **front** of the hold (flat smooth face facing **OUT**, slotted fins going **IN**). Most push right in by hand; use a rubber mallet or small block of wood if any hold feels snug.
2. Skip the `38` bare open holes (no cap).
3. **Hold onto the `5` extension pipes for Step 4** — they slide in from the **back** of the wall right before you push in those 5 LEDs.

---

### Step 2: Load Firmware Onto the Controller *(Keep `12V` Power Unplugged!)*
Plug the `GL-C-016WL-D` into your computer using **USB-C only** (nothing else connected).

- **Easiest way (`10×8` wall — no coding needed):**
  1. Download **`gledopto-c016-tb2-10x8-merged.bin`** from the **Releases** page.
  2. Open **[Espressif Web ESPTool](https://espressif.github.io/esptool-js/)** in Google Chrome.
  3. Click **Connect**, pick the controller's USB port, set Flash Address to **`0x0`**, select the `.bin` file, and click **Program**.
- **Building from source (or changing board size):** See [`firmware/README.md`](firmware/README.md).
- *(macOS tip: if Chrome doesn't list a serial port, install the free WCH Mac USB driver from [WCHSoftGroup/ch34xser_macos](https://github.com/WCHSoftGroup/ch34xser_macos) and allow it in System Settings.)*

Once flashed, unplug USB-C, plug in your **`12V 3A` wall adapter**, join the **`Boardsesh-Setup`** Wi-Fi network on your phone, open **`http://192.168.4.1`**, and connect the controller to your home **2.4 GHz** Wi-Fi.

---

### Step 3: Floor Test *(Before Putting Any LED in the Wall!)*
Always **unplug the `12V` wall adapter** before clamping or moving wires.

1. *(Optional, if you have a multimeter)* Plug in the `12V` adapter with no LEDs attached yet and check **`V+`** (red) and **`GND`** (black) on the **4-clamp output side** (`V+ | GPIO16 | GPIO2 | GND`) — it should read **`~12V`**. Then **unplug** the adapter.
2. **Test String 1 first:**
   - Connect the `2 m` input pigtail to the controller's **4-clamp output side** *(**NOT** the `V+ / V-` clamps next to the barrel jack!)*:
     - **`V+`** ← Red (`+12V`)
     - **`GPIO16`** ← Green (`DATA`)
     - **`GPIO2`** ← *(leave empty)*
     - **`GND`** ← Blue (`GND`)
   - Plug the other end of the `2 m` pigtail into String 1 (double-check through the clear base of the first bulb that Red lines up with **`12V`**, Green with **`DI`**, and Blue with **`GND`**).
   - Plug in the `12V` adapter, open **`http://<controller-ip>/tb2`** in your browser, and click **`LED 0 / 1 / 2 = Red / Green / Blue`**. If the colors are swapped, just pick the right **Color order** in the dropdown and click **Save**.
3. **Chain all 4 strings + connect the power booster:**
   - **Unplug power.** Snap the strings together in order: **String 1 (`87`) → String 2 (`87`) → String 3 (`87`, with the extra `2 m` 2-wire tail) → String 4 (`44`)**.
   - String 3's extra `2 m` 2-wire tail is a **power booster** so the far end of the wall stays bright. Double-check which of its two wires goes to `+12V` vs. `GND` by tracing them into the labeled `12V` / `GND` pads inside the adjacent bulb (or using a multimeter's beep/continuity mode if you have one).
   - Clamp String 3's `+12V` wire into the **same output `V+` clamp** as String 1 (2 wires in `V+`), and String 3's `GND` wire into the **same output `GND` clamp** (2 wires in `GND`). Give every wire a gentle tug to make sure it's tight.
4. **Power on & test everything on the floor:**
   - Open the **official Tension Board 2 app** on your phone, tap the Bluetooth icon, connect to **`Tension Board`**, and light up a climb! Confirm **all 305 bulbs** work (Start = Green, Hand = Blue, Finish = Red, Foot = Magenta) before moving to the wall.

---

### Step 4: Install Behind the Wall
1. **Unplug `12V` power.**
2. **Mark `LED 0` from the front:** Poke a piece of painter's tape through the **bottom-left hole (`Col -5, Row 1`)** from the climbing side.
3. **Flip left/right in your head behind the wall!** Standing behind the wall, **`LED 0` is BOTTOM-RIGHT** and you work **RIGHT-TO-LEFT**:
   - Go **UP** the first column (`15` holes), **DOWN** the staggered column next to it (`14` holes), and repeat.
4. **Mount the controller** near bottom-center behind the wall so both the String 1 lead and String 3 power-boost tail reach it easily.
5. **Push in LEDs one string at a time** (plug power in after each string to check your work!):
   - **Behind holds:** Push each LED in from behind until seated. If any hole feels loose, wrap one turn of black electrical tape around the LED body.
   - **Bare open holes (no hold):** Seat the LED slightly recessed (`~2–3 mm` shy of the front face) with a wrap of tape so it doesn't poke out where you climb.
   - **5 deep holds:** Slide one of the `5` clear extension pipes in **from behind** first, then push the LED in behind it. On `10×8` Spray those are: `46L` (`-4,9` = LED 37), `64S` (`-3,12` = LED 69), `64S` (`-2,8` = LED 94), `64S` (`2.5,13.5` = LED 219), and `46R` (`4,8` = LED 268).
   - **Tape off the unused end plug** on String 4 (`LED 304`) with black electrical tape, and route wires clear of any sharp hold-screw tips poking out the back of the plywood.

---

### Step 5: Climb! (Official Tension App + Optional TB2 Board Lab)
- **Official Tension Board 2 App:** Connect over Bluetooth to **`Tension Board`** and tap the lightbulb icon on any climb. When you're done climbing, toggle the climb off (just disconnecting Bluetooth leaves the last climb lit; clearing the board starts the 10-minute auto-shutoff timer).
- **Optional — [TB2 Board Lab](https://github.com/germuth/tb2-board-lab):** If you want desktop/iPhone Safari wall lighting, multi-angle consensus grades, fun test patterns (*Diagonal Rainbow*, *All 305 Holds*, *Snake Chase*), and automatic climb sync when using the Tension app, start Board Lab with `--host 0.0.0.0`, enter `http://<controller-ip>` in **Settings → Wall LED Controller**, and click **Save & Test**!

---

## Adapting to Other Board Sizes (Spray & Mirror)

Expanding this build to a **`12×8`, `10×12`, or `12×12`** wall is trivial:
- Every Tension Board 2 size uses the **exact same hole spacing and vertical snake order** (start bottom-left from the front, go UP a main column, DOWN the staggered offset column next to it, repeat left-to-right).
- Because every hole in the grid gets an LED (even unused holes), **one wiring setup works for both Spray and Mirror** — if you ever reset your wall, the LEDs stay right where they are.

Just adjust your Ray Wu string lengths, power supply size, and the LED count in the firmware:

| Board Size | Total LEDs | Suggested String Splits (Plugs Land at Bottom) | Power Supply | Firmware Change (`platformio.ini`) |
| :--- | :---: | :--- | :--- | :--- |
| **`10×8`** *(this guide)* | **`305`** | `87 / 87 / 87 / 44` | `12V 3A` (power at LED 0 & 260) | Default (`NUM_LEDS=305`) |
| **`12×8`** | **`368`** | `105 / 105 / 105 / 53` | `12V 3A` or `5A` (power at LED 0 & 315) | `NUM_LEDS=368` |
| **`10×12`** | **`479`** | `87 / 87 / 87 / 87 / 87 / 44` | `12V 5A` (power at LED 0, ~174, ~348) | `NUM_LEDS=479`, `TB2_POWER_LIMIT_MA=4000` |
| **`12×12`** | **`578`** | `105 / 105 / 105 / 105 / 105 / 53` | `12V 5A` (power at LED 0, ~210, ~420) | `NUM_LEDS=578`, `TB2_POWER_LIMIT_MA=4000`, set `MAX_LEDS 600` in `led_controller.h` |

---

## Troubleshooting

- **LEDs flash once for a split second when plugged in, then stay dark (and multimeter reads `~0–3.5V` instead of `12V`):** Some `GL-C-016WL-D` batches wire the power-saving relay on `GPIO12` as **active-LOW** (what this repo's firmware uses by default) and other batches wire it **active-HIGH** (or `GPIO18` on `GL-C-015WL-D`). Wait for the idle timeout — if your multimeter jumps to `12V` when `rail_on` turns `false` on `/tb2`, flip `LED_POWER_ENABLE_ACTIVE_LOW` in `platformio.ini` and update over Wi-Fi OTA!
- **Colors are wrong (e.g., green and red swapped):** Open `http://<controller-ip>/tb2`, click **`LED 0 / 1 / 2 = Red / Green / Blue`**, and change the **Color order** dropdown until they match, then hit **Save**.
- **Controller restarts on super bright full-wall patterns:** On `http://<controller-ip>/tb2`, lower **Budget, mA** from `2500` to `2000`. Normal climbs stay at 100% brightness.
- **No USB port shows up on Mac:** Install [WCHSoftGroup/ch34xser_macos](https://github.com/WCHSoftGroup/ch34xser_macos), allow it in System Settings, and replug USB-C.

---

## Under the Hood: Technical Details & Why Things Were Designed This Way

<details>
<summary><strong>Click to expand electrical specs, power math, firmware design, and framing details</strong></summary>

### Hole Grid & Physical Geometry
- Tension Board 2 holes are spaced on a **`200 mm` (`7.875"`)** pitch (the app's `8"` coordinate grid is rounded).
- On a `10×8` wall: `11` main columns (`-5..+5`, `15` rows = `165` holes) + `10` offset columns (`-4.5..+4.5`, `14` rows = `140` holes) = **`305` total holes** (`267` under Spray holds + `38` bare holes).
- Each hold has a **`13/32"` (`10.32 mm`)** center light bore sitting over a **`1/2"` (`12.7 mm`)** hole in `3/4"` plywood.
- `30 cm` (`12"`) of exposed `18 AWG` wire between pixels gives `~10 cm` of slack per `20 cm` hole pitch.

### Why Dual-End Power Injection Matters
- Feeding `12V` at **both** `LED 0` (String 1 start) and `LED 260` (String 3 end) keeps voltage drop tiny: a typical 16–25 hold boulder draws **`~0.6–0.9A`** (`~0.3–0.6V` max drop), and even a full-wall frame capped at `2.5A` drops only `~1.0–1.3V` (versus `~6.5V` sag without the second feed).
- Both feeds **must** share the controller's **switched output `V+` and `GND`** clamps (not the unswitched input `V+/V−` next to the barrel jack), otherwise the 10-minute idle relay can't de-energize the pixels.

### Why Custom 12V Power Limiting & Active-LOW `GPIO12` Relay
- **12V Power Limiter:** FastLED's built-in `setMaxPowerInVoltsAndMilliamps()` hardcodes 5V WS2812 constants and underestimates 12V WS2811 pixels by ~2.5–3×, which can trip a `3A` power supply during boot animations. Our patch replaces it with a real 12V current model (`18 mA`/channel, `1.2 mA` quiescent/pixel, `100 mA` controller, `2500 mA` budget). Normal boulders run at full `255/255` brightness; full-wall frames scale smoothly under `2.5A`.
- **Active-LOW Relay (`GPIO12`):** Inspected from factory `GL-C-016WL-D` WLED config (`"relay":{"pin":12,"rev":true}`). Driving `GPIO12` LOW energizes the output rail (`12.3V`); driving it HIGH after 10 minutes dark (`TB2_RAIL_IDLE_S=600`) drops standby power from `~6–8W` (`~0.45A` across 305 idle WS2811 chips) down to **`<1W`**.
- **Built-in Wi-Fi OTA:** After the initial USB-C flash, future firmware `.bin` updates can be pushed over Wi-Fi via `POST http://<controller-ip>/api/firmware/upload` without touching USB-C behind the wall.

### Framing Clearance Tip
- If you do drill pass-through holes in `2×6` horizontal blocking, drilling **`~1.5"` back from the plywood face** (between the plywood-to-blocking screws visible from the front) uses much less wire slack than drilling the center of the `2×6` while still leaving plenty of edge wood.

</details>

---

## Safety, Credits & License

- **Electrical safety:** Low-voltage `12V` DC DIY guide provided as-is. Always unplug power while wiring, verify polarity with a multimeter before powering on, and use a UL-listed `12V` power supply.
- **Credits:** Firmware patches the open-source [Boardsesh](https://github.com/boardsesh/boardsesh) controller (Apache-2.0). Companion projects: [TB2 Home Wall Build Guide](https://github.com/germuth/tb2-home-wall) & [TB2 Board Lab](https://github.com/germuth/tb2-board-lab) (MIT).
- **Disclaimer:** *Tension Board 2* is a trademark of Tension Climbing. This is an independent community DIY project and is not affiliated with or endorsed by Tension Climbing or Aurora Climbing.
- **License:** Guide, diagrams, scripts, and 3D models are [MIT Licensed](LICENSE); firmware patch in `firmware/` is [Apache-2.0 Licensed](firmware/LICENSE-APACHE-2.0).
