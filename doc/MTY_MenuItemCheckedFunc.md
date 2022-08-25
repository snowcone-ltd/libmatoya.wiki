Function called to test if a tray menu item should be checked.  

```C  
typedef bool (*MTY_MenuItemCheckedFunc)(
    void * opaque
);
```  
## Parameters  
**`opaque` (`void *`)**  

Pointer set via [`MTY_AppCreate`](MTY_AppCreate).  
###  
## Return value  
**`bool`**  

Return `true` to show the menu item as checked, `false` to show it as unchecked.  
## See also  
[Module: App](App)  

