Set a system tray icon for the app.  

```C  
void MTY_AppSetTray(
    MTY_App *            ctx,
    const char *         tooltip,
    const MTY_MenuItem * items,
    uint32_t             len
);
```  
## Parameters  
**`ctx` (`MTY_App *`)**  

The `MTY_App`.  
###  
**`tooltip` (`const char *`)**  

Text that appears when the tray icon is hovered.  
###  
**`items` ([`const MTY_MenuItem *`](MTY_MenuItem))**  

Menu items that appear when the tray icon is activated.  
###  
**`len` (`uint32_t`)**  

Number of elements of `items`.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

