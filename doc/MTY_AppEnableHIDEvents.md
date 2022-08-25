Enable or disable HID input reports from certain controllers.  

If enabled, all controllers except XInput controllers will generate input report events.  

```C  
void MTY_AppEnableHIDEvents(
    MTY_App * ctx,
    bool      enable
);
```  
## Parameters  
**`ctx` (`MTY_App *`)**  

The `MTY_App`.  
###  
**`enable` (`bool`)**  

Set `true` to enable HID input reports, `false` to disable them.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

