Get the type of controller.  

```C  
MTY_CType MTY_AppGetControllerType(
    MTY_App * ctx,
    uint32_t  id
);
```  
## Parameters  
**`ctx` (`MTY_App *`)**  

The `MTY_App`.  
###  
**`id` (`uint32_t`)**  

A controller `id` found via [`MTY_EVENT_CONTROLLER`](MTY_EventType) or [`MTY_EVENT_CONNECT`](MTY_EventType).  
###  
## Return value  
**[`MTY_CType`](MTY_CType)**  

The type of controller on success, [`MTY_CTYPE_DEFAULT`](MTY_CType) if the controller does not exist or the controller type is not available.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

