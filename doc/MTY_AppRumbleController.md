Set the rumble state on a controller.  

Rumble on controllers is generally stateful and must be set to 0 to stop rumbling. Some controllers will automatically stop rumbling if it has not been refreshed after a short period of time.  

```C  
void MTY_AppRumbleController(
    MTY_App * ctx,
    uint32_t  id,
    uint16_t  low,
    uint16_t  high
);
```  
## Parameters  
**`ctx` (`MTY_App *`)**  

The `MTY_App`.  
###  
**`id` (`uint32_t`)**  

A controller `id` found via [`MTY_EVENT_CONTROLLER`](MTY_EventType) or [`MTY_EVENT_CONNECT`](MTY_EventType).  
###  
**`low` (`uint16_t`)**  

Strength of low frequency motor between 0 and `UINT16_MAX`.  
###  
**`high` (`uint16_t`)**  

Strength of the high frequency motor between 0 and `UINT16_MAX`.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

