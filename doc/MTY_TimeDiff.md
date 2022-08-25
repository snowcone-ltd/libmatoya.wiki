Get the difference between two [`MTY_Time`](Time#basic-typedefs) stamps in milliseconds.  

```C  
double MTY_TimeDiff(
    MTY_Time begin,
    MTY_Time end
);
```  
## Parameters  
**`begin` ([`MTY_Time`](Time#basic-typedefs))**  

The beginning time stamp.  
###  
**`end` ([`MTY_Time`](Time#basic-typedefs))**  

The ending time stamp.  
###  
## Return value  
**`double`**  

This value can be negative if `begin > end`.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Time](Time)  

