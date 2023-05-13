Grab the keyboard, capturing certain keys usually handled by the OS.  

The app defaults being ungrabbed. This function will attempt to route all special OS hotkeys to the app instead, i.e. ATL+TAB on Windows. On macOS, [`MTY_APP_FLAG_HID_KEYBOARD`](MTY_AppFlag) must be set during [`MTY_AppCreate`](MTY_AppCreate) for this function to succeed.  

```C  
bool MTY_AppGrabKeyboard(
    MTY_App * ctx,
    bool      grab
);
```  
## Parameters  
**`ctx` (`MTY_App *`)**  

The `MTY_App`.  
###  
**`grab` (`bool`)**  

Set `true` to grab, `false` to ungrab.  
###  
## Return value  
**`bool`**  

The resulting keyboard grab state of the app.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

