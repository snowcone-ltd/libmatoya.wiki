Create an [`MTY_Window`](App#basic-typedefs), the primary interactive view of an application.  

An [`MTY_Window`](App#basic-typedefs) is a child of the `MTY_App` object, so everywhere a window is referenced the `MTY_App` comes along with it. All functions taking an [`MTY_Window`](App#basic-typedefs) as an argument are designed to handle invalid windows, which are integers.

 A window can be created without a graphics context and once can be set later via [`MTY_WindowSetGFX`](MTY_WindowSetGFX). On Apple platforms the graphics context must be set on the main thread.

 Direct3D 9 has quirks if the context is created on the main thread and is then used on a secondary thread, so in this case you should create the window on the main thread without a graphics context and call [`MTY_WindowSetGFX`](MTY_WindowSetGFX) on the thread that is doing the rendering.  

```C  
MTY_Window MTY_WindowCreate(
    MTY_App *              app,
    const MTY_WindowDesc * desc
);
```  
## Parameters  
**`app` (`MTY_App *`)**  

The `MTY_App`.  
###  
**`desc` ([`const MTY_WindowDesc *`](MTY_WindowDesc))**  

The window's creation properties.  
###  
## Return value  
**[`MTY_Window`](App#basic-typedefs)**  

On success, a value between 0 and [`MTY_WINDOW_MAX`](App#literals) is returned.

 On failure, -1 is returned. Call [`MTY_GetLog`](MTY_GetLog) for details.

 The returned [`MTY_Window`](App#basic-typedefs) may be destroyed with [`MTY_WindowDestroy`](MTY_WindowDestroy), or destroyed during [`MTY_AppDestroy`](MTY_AppDestroy) which destroys all windows.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

