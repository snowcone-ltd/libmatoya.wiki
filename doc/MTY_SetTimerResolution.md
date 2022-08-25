Set the sleep precision of all waitable objects.  

See `timeBeginPeriod` on Windows.  

```C  
void MTY_SetTimerResolution(
    uint32_t res
);
```  
## Parameters  
**`res` (`uint32_t`)**  

The desired precision in milliseconds. This can not be less than 1.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp;  
## See also  
[Module: Time](Time)  

