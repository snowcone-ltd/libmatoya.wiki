Enable or disable pen events.  

The app defaults to having the pen disabled, which means pen events will show up as [`MTY_EVENT_MOTION`](MTY_EventType) and [`MTY_EVENT_BUTTON`](MTY_EventType) events.  

```C  
void MTY_AppEnablePen(
    MTY_App * ctx,
    bool      enable
);
```  
## Parameters  
**`ctx` (`MTY_App *`)**  

The `MTY_App`.  
###  
**`enable` (`bool`)**  

Set `true` to enable the pen, `false` to disable it.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

