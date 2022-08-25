Move the cursor to a specified location within a window.  

```C  
void MTY_WindowWarpCursor(
    MTY_App *  app,
    MTY_Window window,
    uint32_t   x,
    uint32_t   y
);
```  
## Parameters  
**`app` (`MTY_App *`)**  

The `MTY_App`.  
###  
**`window` ([`MTY_Window`](App#basic-typedefs))**  

An [`MTY_Window`](App#basic-typedefs).  
###  
**`x` (`uint32_t`)**  

Horizontal position to move the cursor in the window's client area.  
###  
**`y` (`uint32_t`)**  

Vertical position to move the cursor in the window's client area.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

