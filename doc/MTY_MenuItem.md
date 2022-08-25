Menu item on a tray's menu.  

```C  
typedef struct {
    MTY_MenuItemCheckedFunc checked;
    const char *            label;
    uint32_t                trayID;
} MTY_MenuItem;
```  
## Members  
**`checked` ([`MTY_MenuItemCheckedFunc`](MTY_MenuItemCheckedFunc))**  

Function called when the menu is opened to determine if the menu item should be checked.  
###  
**`label` (`const char *`)**  

The menu item's label.  
###  
**`trayID` (`uint32_t`)**  

The `trayID` sent with an [`MTY_Event`](MTY_Event) when the menu item is selected.  
###  
## See also  
[Module: App](App)  

