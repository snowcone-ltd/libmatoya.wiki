Suspend the current thread with high precision.  

This function uses a spinlock at the end of the sleep to get closer to the requested `timeout`. Depending on the value of `spin`, it can consume much more of the CPU than [`MTY_Sleep`](MTY_Sleep).  

```C  
void MTY_PreciseSleep(
    double timeout,
    double spin
);
```  
## Parameters  
**`timeout` (`double`)**  

The total number of milliseconds to sleep.  
###  
**`spin` (`double`)**  

When less than `spin` milliseconds remain in the sleep, fall into a spinlock.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: Time](Time)  

