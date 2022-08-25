Revert the precision set via [`MTY_SetTimerResolution`](MTY_SetTimerResolution).  

See `timeEndPeriod` on Windows.  

```C  
void MTY_RevertTimerResolution(
    uint32_t res
);
```  
## Parameters  
**`res` (`uint32_t`)**  

The value used for the most recent call to [`MTY_SetTimerResolution`](MTY_SetTimerResolution).  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp;  
## See also  
[Module: Time](Time)  

