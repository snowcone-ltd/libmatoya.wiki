Submit an HID output report to a controller.  

Be careful to make sure the report is compatible with the device!  

```C  
void MTY_AppSubmitHIDReport(
    MTY_App *    ctx,
    uint32_t     id,
    const void * report,
    size_t       size
);
```  
## Parameters  
**`ctx` (`MTY_App *`)**  

The `MTY_App`.  
###  
**`id` (`uint32_t`)**  

A controller `id` found via [`MTY_EVENT_CONTROLLER`](MTY_EventType) or [`MTY_EVENT_CONNECT`](MTY_EventType).  
###  
**`report` (`const void *`)**  

The HID output report.  
###  
**`size` (`size_t`)**  

The size of `report`.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

