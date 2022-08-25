Temporarily enable or disable the currently set globally scoped hotkeys.  

The app defaults to having global hotkeys enabled.  

```C  
void MTY_AppEnableGlobalHotkeys(
    MTY_App * ctx,
    bool      enable
);
```  
## Parameters  
**`ctx` (`MTY_App *`)**  

The `MTY_App`.  
###  
**`enable` (`bool`)**  

Set `true` to enable global hotkeys, `false` to disable.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

