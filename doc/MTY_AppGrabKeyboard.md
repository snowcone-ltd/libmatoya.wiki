Grab the keyboard, capturing certain keys usually handled by the OS.  

The app defaults being ungrabbed. This function will attempt to route all special OS hotkeys to the app instead, i.e. ATL+TAB on Windows.  

```C  
void MTY_AppGrabKeyboard(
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
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

