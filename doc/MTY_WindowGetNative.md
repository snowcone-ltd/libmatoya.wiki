Get the OS's native window.  

This function will return an `HWND` on Windows, an `NSWindow *` on macOS, and an `ANativeWindow *` on Android.  

```C  
void *MTY_WindowGetNative(
    MTY_App *  app,
    MTY_Window window
);
```  
## Parameters  
**`app` (`MTY_App *`)**  

The `MTY_App`.  
###  
**`window` ([`MTY_Window`](App#basic-typedefs))**  

An [`MTY_Window`](App#basic-typedefs).  
###  
## Return value  
**`void *`**  

OS's native window.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

