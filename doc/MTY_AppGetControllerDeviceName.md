Get the device name of a controller.  

```C  
const char *MTY_AppGetControllerDeviceName(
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
**`const char *`**  

The device name of the controller on success, `NULL` if the controller does not exist or the controller's device name is not available.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

