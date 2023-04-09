Controller types.  

[`MTY_CTYPE_DEFAULT`](MTY_CType) means raw HID on Windows and macOS, Android's `InputEvent` system, `evdev` on Linux, and the browser's Gamepad API.  

| Name | Value | Details |  
| ---- | ----- | ------- |  
| `MTY_CTYPE_DEFAULT` | `0` | The platform's default controller driver.  
| `MTY_CTYPE_XINPUT` | `1` | XInput controller (Xbox compatible).  
| `MTY_CTYPE_SWITCH` | `2` | Nintendo Switch controller.  
| `MTY_CTYPE_PS4` | `3` | Playstation 4 DualShock controller.  
| `MTY_CTYPE_PS5` | `4` | Playstation 5 DualSense controller.  
| `MTY_CTYPE_STADIA` | `5` | Google Stadia controller.  
| `MTY_CTYPE_XBOX` | `6` | Xbox Bluetooth controller.  
| `MTY_CTYPE_XBOXW` | `7` | Xbox wired controller.  
## See also  
[Module: App](App)  

